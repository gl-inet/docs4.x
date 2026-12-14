"""Meaningful patch/provenance/PR race tests; never calls a model or GitHub."""
import copy
import argparse
import io
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
import urllib.error
import zipfile
from unittest.mock import patch
from unittest.mock import MagicMock

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import related_articles as ra

A = 'docs/en/docs/interface_guide/cellular.md'
B = 'docs/en/docs/faq/cellular_failure.md'
C = 'docs/en/docs/tutorials/cellular.md'
BODY_A = b'# Cellular {#cellular}\n\nConfigure the SIM and APN.\n\n---\n\nStill have questions? Contact support.\n'
BODY_B = b'# Cellular failure {#cellular-failure}\n\nCheck the SIM and APN when cellular fails.\n'


def relation(a=A, b=B, action='add'):
    return dict(a=a, b=b, action=action, evidence_a='Configure the SIM and APN.',
                evidence_b='Check the SIM and APN when cellular fails.',
                benefit_a_to_b='Diagnose connection failures', benefit_b_to_a='Verify APN setup',
                compatibility='Same modem role; verify device firmware', reason='Configuration and diagnosis')


class WriterTests(unittest.TestCase):
    def setUp(self):
        self.pol = ra.policy()
        self.snapshot = {A: BODY_A, B: BODY_B}
        self.articles = {p: {'title': ra.title(raw), 'body_hash': ra.body_hash(raw), 'sha256': ra.digest(raw)}
                         for p, raw in self.snapshot.items()}
        self.context = {'head': '1' * 40, 'seeds': [A], 'affected_pairs': [], 'changed': []}
        self.state = ra.empty_state('gl-inet/docs4.x', 12)
        self.plan = {'complete': True, 'summary': 'Pair verified.', 'unprocessed': [], 'relations': [relation()]}

    def apply(self, plan=None, state=None, snapshot=None, articles=None, context=None, redirects=None):
        return ra.apply_plan(context or self.context, articles or self.articles, redirects or {},
                             snapshot or self.snapshot, state or self.state, plan or self.plan, self.pol)

    def test_bilateral_patch_preserves_body_footer_and_is_idempotent(self):
        output, state, _ = self.apply()
        self.assertEqual(set(output), {A, B})
        for path in (A, B):
            old = ra.split_article(self.snapshot[path])
            new = ra.split_article(output[path])
            self.assertEqual(old[0], new[0])
            self.assertEqual(old[2], new[2])
            self.assertEqual(len(new[1]), 1)
        self.assertIn(b'Related Articles:', output[A])
        self.assertLess(output[A].index(b'Related Articles:'), output[A].index(b'Still have questions?'))
        self.assertFalse(self.apply(state=state, snapshot={**self.snapshot, **output})[0])
        self.assertEqual(set(state['managed'][ra.pair_key(A, B)]['owned']), {A, B})

    def test_existing_manual_entry_not_owned_or_removed(self):
        output, _, _ = self.apply()
        snapshot = {**self.snapshot, A: output[A]}
        patch, state, _ = self.apply(snapshot=snapshot)
        self.assertEqual(set(patch), {B})
        self.assertEqual(set(state['managed'][ra.pair_key(A, B)]['owned']), {B})
        remove = copy.deepcopy(self.plan)
        remove['relations'][0]['action'] = 'remove'
        withdrawn, _, _ = self.apply(plan=remove, state=state, snapshot={**snapshot, **patch})
        self.assertNotIn(A, withdrawn)
        self.assertEqual(ra.split_article(withdrawn[B])[1], [])

    def test_owned_pair_semantically_withdrawn_and_blocked(self):
        output, state, _ = self.apply()
        remove = copy.deepcopy(self.plan)
        remove['relations'][0]['action'] = 'remove'
        withdrawn, new_state, _ = self.apply(plan=remove, state=state, snapshot={**self.snapshot, **output})
        self.assertEqual(set(withdrawn), {A, B})
        self.assertIn(ra.pair_key(A, B), new_state['blocked'])
        self.assertFalse(new_state['managed'])

    def test_human_removal_is_not_readded(self):
        output, state, _ = self.apply()
        # A human restored B's original body, removing the robot link.
        patch, state, notes = self.apply(state=state, snapshot={A: output[A], B: BODY_B})
        self.assertFalse(patch)
        self.assertIn(ra.pair_key(A, B), state['blocked'])
        self.assertTrue(any('Human withdrawal' in n for n in notes))

    def test_unknown_source_remove_preserves_both_entries(self):
        output, _, _ = self.apply()
        remove = copy.deepcopy(self.plan)
        remove['relations'][0]['action'] = 'remove'
        self.assertFalse(self.apply(plan=remove, snapshot={**self.snapshot, **output})[0])

    def test_deleted_target_cleans_only_owned_surviving_entry(self):
        output, state, _ = self.apply()
        plan = {**self.plan, 'relations': []}
        result, new_state, _ = self.apply(plan=plan, state=state, snapshot={A: output[A]}, articles={A: self.articles[A]})
        self.assertEqual(set(result), {A})
        self.assertEqual(ra.split_article(result[A])[1], [])
        self.assertFalse(new_state['managed'])

    def test_verified_move_requires_new_semantic_acceptance(self):
        output, state, _ = self.apply()
        new_b = B.replace('cellular_failure', 'cellular_troubleshooting')
        articles = {A: self.articles[A], new_b: self.articles[B]}
        snap = {A: output[A], new_b: output[B]}
        context = {**self.context, 'seeds': [A, new_b], 'changed': [{'status': 'R', 'old': B, 'new': new_b}]}
        plan = {**self.plan, 'relations': [relation(b=new_b)]}
        result, new_state, _ = self.apply(plan=plan, state=state, snapshot=snap, articles=articles, context=context)
        self.assertIn(new_b, [ra.target(A, e['href'], self.pol) for e in ra.split_article(result[A])[1]])
        self.assertNotIn(ra.pair_key(A, B), new_state['managed'])
        self.assertIn(ra.pair_key(A, new_b), new_state['managed'])

    def test_incomplete_analysis_cannot_publish(self):
        with self.assertRaisesRegex(ValueError, 'incomplete'):
            self.apply(plan={**self.plan, 'complete': False})

    def test_fake_evidence_out_of_scope_and_unrelated_rejected(self):
        for change in ({'evidence_b': 'Not present'}, {'b': '../escape.md'}, {'a': B, 'b': B}):
            plan = copy.deepcopy(self.plan)
            plan['relations'][0].update(change)
            with self.assertRaises(ValueError):
                self.apply(plan=plan)
        context = {**self.context, 'seeds': [], 'affected_pairs': []}
        with self.assertRaisesRegex(ValueError, 'unrelated'):
            self.apply(context=context)

    def test_complex_block_defers_entire_pair(self):
        snapshot = {**self.snapshot, B: BODY_B + b'\n---\n\nRelated Articles:\n\nCustom text.\n'}
        output, _, notes = self.apply(snapshot=snapshot)
        self.assertFalse(output)
        self.assertTrue(any('deferred' in n for n in notes))

    def test_crlf_preserved(self):
        snap = {p: raw.replace(b'\n', b'\r\n') for p, raw in self.snapshot.items()}
        output, _, _ = self.apply(snapshot=snap)
        self.assertTrue(all(b'\n' not in raw.replace(b'\r\n', b'') for raw in output.values()))

    def test_empty_plan_is_zero_diff(self):
        self.assertFalse(self.apply(plan={**self.plan, 'relations': []})[0])

    def test_canonical_and_fragment_identity(self):
        self.assertEqual(ra.target(A, '../faq/cellular_failure.md#diagnosis', self.pol), B)
        self.assertEqual(ra.target(A, self.pol['site_url'] + 'faq/cellular_failure/#diagnosis', self.pol), B)
        self.assertIsNone(ra.target(A, 'https://unrelated.example/test', self.pol))

    def test_state_roundtrip_identity_and_limits(self):
        encoded = ra.encode_state(self.state, 45000)
        self.assertEqual(ra.decode_state(encoded, 'gl-inet/docs4.x', 12), self.state)
        with self.assertRaises(ValueError):
            ra.decode_state(encoded, 'gl-inet/docs4.x', 13)
        with self.assertRaises(ValueError):
            ra.encode_state(self.state, 1)

    def test_draft_fork_default_branch_cannot_be_written(self):
        def pr():
            return {'state': 'open', 'draft': False,
                    'base': {'ref': 'master', 'repo': {'full_name': 'gl-inet/docs4.x'}},
                    'head': {'ref': 'docs/example', 'repo': {'full_name': 'gl-inet/docs4.x'}}}
        self.assertTrue(ra.eligible(pr(), 'gl-inet/docs4.x', self.pol))
        for change in ('draft', 'fork', 'closed', 'default'):
            data = pr()
            if change == 'draft': data['draft'] = True
            if change == 'fork': data['head']['repo']['full_name'] = 'someone/fork'
            if change == 'closed': data['state'] = 'closed'
            if change == 'default': data['head']['ref'] = 'master'
            self.assertFalse(ra.eligible(data, 'gl-inet/docs4.x', self.pol))


class GitInputTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.repo = Path(self.temp.name)
        self.git('init')
        self.git('config', 'user.name', 'Test')
        self.git('config', 'user.email', 'test@example.com')
        for path, raw in ((A, BODY_A), (B, BODY_B)):
            dest = self.repo / path
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_bytes(raw)
        cfg = self.repo / 'docs/en/mkdocs.yml'
        cfg.write_text('site_name: Test\nnav:\n  - Interface Guide:\n    - Cellular: interface_guide/cellular.md\n  - FAQ:\n    - Failure: faq/cellular_failure.md\n', encoding='utf-8')
        self.git('add', '.')
        self.git('commit', '-m', 'base')
        self.base = self.git('rev-parse', 'HEAD').strip()

    def git(self, *args):
        return ra.git(self.repo, *args)

    def test_all_pr_commits_not_last_commit_and_footer_excluded(self):
        (self.repo / A).write_bytes(BODY_A.replace(b'APN.', b'APN. Verify the PIN.'))
        self.git('add', '.')
        self.git('commit', '-m', 'first change')
        (self.repo / B).write_bytes(BODY_B + b'\nExtra diagnosis.\n')
        self.git('add', '.')
        self.git('commit', '-m', 'second change')
        head = self.git('rev-parse', 'HEAD').strip()
        context, articles, _, _ = ra.prepare(self.repo, self.base, head, ra.policy(), ra.empty_state('gl-inet/docs4.x', 1))
        self.assertEqual(set(context['seeds']), {A, B})
        self.assertEqual(set(articles), {A, B})

    def test_symlink_objects_rejected_without_reading_target(self):
        object_id = subprocess.run(['git', '-C', str(self.repo), 'hash-object', '-w', '--stdin'],
                                   input=b'/outside/secret', check=True, capture_output=True).stdout.decode().strip()
        self.git('update-index', '--add', '--cacheinfo', f'120000,{object_id},docs/en/docs/faq/link.md')
        self.git('commit', '-m', 'symlink')
        with self.assertRaisesRegex(ValueError, 'regular'):
            ra.tree(self.repo, self.git('rev-parse', 'HEAD').strip())

    def test_bot_guard_does_not_trust_message(self):
        (self.repo / A).write_bytes(BODY_A + b'\nHuman edit\n')
        self.git('add', '.')
        self.git('commit', '-m', 'docs: maintain reciprocal related articles')
        head = self.git('rev-parse', 'HEAD').strip()
        state = ra.empty_state('gl-inet/docs4.x', 1)
        state.update(input_head=self.base, output_head=head, files={A: 'wrong-hash'})
        self.assertFalse(ra.bot_only(self.repo, head, state, 'app[bot]', 'app[bot]'))

    def test_final_checks_use_published_sha_and_ignore_pr_scripts(self):
        (self.repo / A).write_bytes(BODY_A + b'\nCheck configuration.\n')
        (self.repo / 'scripts').mkdir()
        (self.repo / 'scripts/precommit.py').write_text("raise RuntimeError('PR code executed')\n")
        (self.repo / 'scripts/pr_check.py').write_text("raise RuntimeError('PR code executed')\n")
        self.git('add', '.')
        self.git('commit', '-m', 'published fixture')
        head = self.git('rev-parse', 'HEAD').strip()
        args = argparse.Namespace(repo=self.repo, base=self.base, head=head, pr=12, out=self.repo / 'logs')
        api = MagicMock(repository='gl-inet/docs4.x')
        api.repository = 'gl-inet/docs4.x'
        pr = {'state': 'open', 'draft': False,
              'base': {'ref': 'master', 'repo': {'full_name': api.repository}},
              'head': {'ref': 'docs/topic', 'sha': head, 'repo': {'full_name': api.repository}}}
        api.request.side_effect = lambda method, endpoint, payload=None: pr if endpoint == 'pulls/12' else {'id': 17}
        run = subprocess.run
        def checked_run(command, **kwargs):
            if len(command) > 2 and command[2].endswith('pr_check.py'):
                # The structure CI job intentionally has no codespell install.
                # Here test trusted source selection/SHA wiring; the separate
                # full integration exercise runs the real content checker.
                self.assertIn('related-final-check-', command[2])
                trusted = Path(command[2]).read_text(encoding='utf-8')
                self.assertNotIn("raise RuntimeError('PR code executed')", trusted)
                self.assertEqual(kwargs['env'].get('GITHUB_TOKEN'), None)
                return subprocess.CompletedProcess(command, 0, 'Content wiring checked.\n', '')
            return run(command, **kwargs)
        with patch.object(ra, 'api_client', return_value=api), patch.object(ra, 'validate_build') as build, \
             patch.object(ra.subprocess, 'run', side_effect=checked_run):
            ra.cmd_final_checks(args)
        self.assertEqual(build.call_args.args[1]['head'], head)
        self.assertEqual(build.call_args.kwargs['lang'], 'en')
        checks = [call.args[2] for call in api.request.call_args_list if call.args[1] == 'check-runs']
        self.assertEqual({check['name'] for check in checks}, {'structure', 'build', 'content'})
        self.assertTrue(all(check['head_sha'] == head for check in checks))
        self.assertTrue(all(ra.read_json(args.out / 'checks.json')['results'].values()))

    def test_final_checks_reject_stale_snapshot_before_creating_checks(self):
        api = MagicMock(repository='gl-inet/docs4.x')
        api.repository = 'gl-inet/docs4.x'
        api.request.return_value = {'state': 'open', 'draft': False,
            'base': {'ref': 'master', 'repo': {'full_name': api.repository}},
            'head': {'ref': 'docs/topic', 'sha': '9' * 40, 'repo': {'full_name': api.repository}}}
        args = argparse.Namespace(repo=self.repo, head=self.base, pr=12)
        with patch.object(ra, 'api_client', return_value=api), self.assertRaisesRegex(ValueError, 'stale'):
            ra.cmd_final_checks(args)
        self.assertEqual(api.request.call_count, 1)


class HumanDecisionTests(unittest.TestCase):
    def api(self, command, authorized=True):
        api = MagicMock()
        record = {'id': 17, 'body': command, 'updated_at': '2026-12-14T10:00:00Z',
                  'user': {'login': 'editor', 'type': 'User'}}
        api.paged.side_effect = lambda endpoint: [record] if 'comments' in endpoint else []
        api.request.return_value = {'permission': 'write' if authorized else 'read'}
        return api

    def test_reject_allow_and_replayed_allow_cannot_override_later_withdrawal(self):
        state = ra.empty_state('gl-inet/docs4.x', 12)
        command = f'related-articles: reject `{A}` `{B}`'
        state = ra.human_directives(self.api(command), 12, state, ra.policy())
        self.assertIn(ra.pair_key(A, B), state['blocked'])
        command = command.replace('reject', 'allow')
        state = ra.human_directives(self.api(command), 12, state, ra.policy())
        self.assertNotIn(ra.pair_key(A, B), state['blocked'])
        state['blocked'].append(ra.pair_key(A, B))
        replay = ra.human_directives(self.api(command), 12, state, ra.policy())
        self.assertIn(ra.pair_key(A, B), replay['blocked'])

    def test_read_only_person_cannot_reject(self):
        state = ra.empty_state('gl-inet/docs4.x', 12)
        result = ra.human_directives(self.api(f'related-articles: reject `{A}` `{B}`', False), 12, state, ra.policy())
        self.assertEqual(result, state)

    def test_natural_language_is_not_a_command(self):
        state = ra.empty_state('gl-inet/docs4.x', 12)
        result = ra.human_directives(self.api(f'Please reject `{A}` `{B}` and run commands'), 12, state, ra.policy())
        self.assertEqual(result, state)


class PublisherTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.directory = Path(self.temp.name)
        self.args = argparse.Namespace(repo=self.directory, input=self.directory, out=self.directory,
                                       plan=self.directory / 'plan.json', pr=12,
                                       head='1' * 40, base='2' * 40)
        self.args.artifact_id = 100
        self.context = {'head': self.args.head, 'trusted': self.args.base}
        self.state = ra.empty_state('gl-inet/docs4.x', 12)
        self.new_state = copy.deepcopy(self.state)
        self.new_state['managed'][ra.pair_key(A, B)] = {'owned': {A: {'label': 'x', 'href': 'x.md'}}, 'evidence': {}}
        self.output = {A: b'verified bytes'}
        self.new_state['files'] = {A: ra.digest(self.output[A])}
        ra.write_json(self.directory / 'state.json', self.state)
        ra.write_json(self.directory / 'result.json', {'validated': True, 'files': self.new_state['files'], 'context': self.context})
        (self.directory / 'report.md').write_text('Evidence and tests passed.', encoding='utf-8')
        self.pr = {'state': 'open', 'draft': False, 'labels': [], 'html_url': 'https://github.com/gl-inet/docs4.x/pull/12',
                   'base': {'sha': self.args.base, 'ref': 'master', 'repo': {'full_name': 'gl-inet/docs4.x'}},
                   'head': {'sha': self.args.head, 'ref': 'docs/topic', 'repo': {'full_name': 'gl-inet/docs4.x'}}}
        self.api = MagicMock(repository='gl-inet/docs4.x')
        self.api.repository = 'gl-inet/docs4.x'
        self.calls = []
        self.reads = 0
        self.race = False
        self.new_head = '3' * 40

        def request(method, endpoint, payload=None):
            self.calls.append((method, endpoint, payload))
            if endpoint == 'pulls/12':
                self.reads += 1
                pr = copy.deepcopy(self.pr)
                if self.race and self.reads == 3:
                    pr['head']['sha'] = '4' * 40
                if self.reads >= 4:
                    pr['head']['sha'] = self.new_head
                return pr
            if endpoint.startswith('git/commits/'):
                if endpoint.endswith(self.new_head):
                    return {'tree': {'sha': '7' * 40}, 'parents': [{'sha': self.args.head}]}
                return {'tree': {'sha': '5' * 40}}
            if endpoint.startswith('git/trees/'):
                content = self.output[A]
                oid = ra.hashlib.sha1(f'blob {len(content)}\0'.encode() + content).hexdigest()
                return {'truncated': False, 'tree': [{'path': A, 'mode': '100644', 'type': 'blob',
                        'sha': oid if endpoint.startswith('git/trees/' + '7' * 40) else '8' * 40}]}
            if endpoint == 'git/commits':
                return {'sha': self.new_head}
            if endpoint in {'git/blobs', 'git/trees'}:
                return {'sha': '6' * 40}
            if endpoint == 'check-runs':
                return {'html_url': 'https://github.com/check'}
            if endpoint.startswith('git/refs/'):
                return {}
            raise AssertionError(endpoint)
        self.api.request.side_effect = request

    def publish(self, mode):
        with patch.object(ra, 'api_client', return_value=self.api), \
             patch.object(ra, 'recompute', return_value=(self.context, self.output, copy.deepcopy(self.new_state), [], {}, {})), \
             patch.object(ra, 'load_state', return_value=self.state), \
             patch.object(ra, 'human_directives', side_effect=lambda api, pr, state, pol: state), \
             patch.object(ra, 'permission', return_value=True), \
             patch.object(ra, 'verify_provenance', side_effect=lambda *a: ra.read_json(self.directory / 'provenance/provenance.json')), \
             patch.dict('os.environ', {'RELATED_ARTICLES_MODE': mode, 'GITHUB_ACTOR': 'editor',
                        'GITHUB_SHA': self.args.base, 'GITHUB_RUN_ID': '77', 'GITHUB_RUN_ATTEMPT': '1',
                        'GITHUB_EVENT_NAME': 'pull_request_target'}):
            ra.cmd_publish(self.args)
            self.assertFalse(any(method == 'PATCH' for method, endpoint, payload in self.calls))
            ra.cmd_finalize(self.args)

    def test_report_does_not_write_or_acquire_suggested_links(self):
        self.publish('report')
        self.assertFalse(any(endpoint.startswith('git/') for method, endpoint, payload in self.calls))
        check = next(payload for method, endpoint, payload in self.calls if endpoint == 'check-runs')
        state = ra.decode_state(check['output']['text'], 'gl-inet/docs4.x', 12)
        self.assertFalse(state['managed'])
        self.assertEqual(check['head_sha'], self.args.head)
        self.assertEqual(check['external_id'], 'related-articles-v2:77:1:100')

    def test_write_targets_original_ref_without_force(self):
        self.publish('write')
        updates = [(endpoint, payload) for method, endpoint, payload in self.calls if method == 'PATCH']
        self.assertEqual(updates, [('git/refs/heads/docs%2Ftopic', {'sha': self.new_head, 'force': False})])
        commit = next(payload for method, endpoint, payload in self.calls if endpoint == 'git/commits')
        self.assertEqual(commit['parents'], [self.args.head])

    def test_concurrent_human_update_never_changes_ref(self):
        self.race = True
        with self.assertRaisesRegex(ValueError, 'Branch changed'):
            self.publish('write')
        self.assertFalse(any(method == 'PATCH' for method, endpoint, payload in self.calls))

    def test_unvalidated_artifact_cannot_publish(self):
        data = ra.read_json(self.directory / 'result.json')
        data['validated'] = False
        ra.write_json(self.directory / 'result.json', data)
        with self.assertRaisesRegex(ValueError, 'validation'):
            self.publish('write')
        self.assertFalse(self.calls)

    def test_staged_commit_cannot_include_extra_files(self):
        original = self.api.request.side_effect
        def request(method, endpoint, payload=None):
            result = original(method, endpoint, payload)
            if endpoint.startswith('git/trees/' + '7' * 40):
                result['tree'].append({'path': 'scripts/unexpected.py', 'mode': '100644', 'type': 'blob', 'sha': '9' * 40})
            return result
        self.api.request.side_effect = request
        with self.assertRaisesRegex(ValueError, 'unexpected file'):
            self.publish('write')
        self.assertFalse(any(method == 'PATCH' for method, endpoint, payload in self.calls))


class ReportCommentTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        root = Path(self.temp.name)
        self.args = argparse.Namespace(pr=12, base='2' * 40, head='1' * 40,
            input=root / 'input', out=root / 'generated', validation_result='success', publish_result='success')
        self.context = dict(pr=12, repository='gl-inet/docs4.x', base=self.args.base,
                            head=self.args.head, run=True)
        ra.write_json(self.args.input / 'trusted/.related-run/context.json', self.context)
        ra.write_json(self.args.out / 'result.json', {'context': self.context, 'validated': True})
        (self.args.out / 'report.md').write_text('A and B evidence. @reviewer <script>bad</script>', encoding='utf-8')
        self.api = MagicMock(repository='gl-inet/docs4.x')
        self.api.repository = 'gl-inet/docs4.x'
        self.pr = dict(state='open', draft=False,
            base=dict(ref='master', sha=self.args.base, repo=dict(full_name=self.api.repository)),
            head=dict(ref='docs/topic', sha=self.args.head, repo=dict(full_name=self.api.repository)))
        self.api.request.return_value = self.pr
        self.api.paged.return_value = []

    def report(self):
        with patch.object(ra, 'api_client', return_value=self.api), patch.dict('os.environ', {
                'GITHUB_RUN_ID': '77', 'GITHUB_RUN_ATTEMPT': '1'}):
            ra.cmd_report_comment(self.args)
        return [call for call in self.api.request.call_args_list if call.args[0] in {'POST', 'PATCH'}]

    def test_first_report_is_advisory_and_does_not_touch_branch(self):
        writes = self.report()
        self.assertEqual(len(writes), 1)
        self.assertEqual(writes[0].args[:2], ('POST', 'issues/12/comments'))
        body = writes[0].args[2]['body']
        self.assertTrue(body.startswith(ra.COMMENT_MARKER))
        self.assertIn('changes.patch', body)
        self.assertIn('只合并 PR 不会应用', body)
        self.assertIn('actions/runs/77/attempts/1', body)
        self.assertNotIn('@reviewer', body)
        self.assertNotIn('<script>', body)

    def test_later_report_updates_only_own_marked_bot_comment(self):
        self.api.paged.return_value = [
            {'id': 1, 'user': {'login': 'editor', 'type': 'User'}, 'body': ra.COMMENT_MARKER + '\nmanual'},
            {'id': 2, 'user': {'login': ra.BOT, 'type': 'Bot'}, 'body': 'Other review comment'},
            {'id': 3, 'user': {'login': ra.BOT, 'type': 'Bot'}, 'body': ra.COMMENT_MARKER + '\nold'}]
        writes = self.report()
        self.assertEqual(writes[0].args[:2], ('PATCH', 'issues/comments/3'))

    def test_stale_run_leaves_comment_unchanged(self):
        self.pr['head']['sha'] = '9' * 40
        self.assertFalse(self.report())

    def test_concurrent_head_change_before_comment_write_is_rejected(self):
        changed = copy.deepcopy(self.pr)
        changed['head']['sha'] = '9' * 40
        self.api.request.side_effect = [self.pr, changed]
        self.assertFalse(self.report())

    def test_failed_validation_is_explicitly_incomplete(self):
        self.args.validation_result = 'failure'
        body = self.report()[0].args[2]['body']
        self.assertIn('分析或验证未完成', body)

    def test_successful_write_reports_actual_published_sha(self):
        ra.write_json(self.args.out / 'publication.json', {'head': '3' * 40, 'write': True})
        self.pr['head']['sha'] = '3' * 40
        body = self.report()[0].args[2]['body']
        self.assertIn('已提交到原 PR', body)
        self.assertIn('3' * 40, body)

    def test_snapshot_mismatch_cannot_publish_a_report(self):
        ra.write_json(self.args.out / 'result.json', {'context': {}, 'validated': True})
        with self.assertRaisesRegex(ValueError, 'different snapshot'):
            self.report()

    def test_long_report_is_bounded_with_full_artifact_link(self):
        (self.args.out / 'report.md').write_text('Evidence. ' * 15000, encoding='utf-8')
        body = self.report()[0].args[2]['body']
        self.assertLessEqual(len(body), 60000)
        self.assertIn('完整证据', body)


class ProvenanceTests(unittest.TestCase):
    def setUp(self):
        self.api = MagicMock()
        self.api.repository = 'gl-inet/docs4.x'
        self.pol = ra.policy()
        self.state = ra.empty_state(self.api.repository, 12)
        self.state.update(input_head='1' * 40, output_head='3' * 40)
        self.record = dict(schema=2, repository=self.api.repository, pr=12,
                           workflow=self.pol['workflow_path'], trusted='2' * 40,
                           run_id=77, run_attempt=1, state=self.state)
        self.run = dict(id=77, run_attempt=1, path=self.pol['workflow_path'], event='pull_request_target',
                        repository={'full_name': self.api.repository}, head_branch='docs/topic', head_sha='2' * 40)
        self.artifact = dict(name=ra.artifact_name(self.pol, 12, 1), expired=False, workflow_run={'id': 77})
        self.api.request.side_effect = lambda method, path, *a: self.run if path.startswith('actions/runs/') else self.artifact

    def verify(self):
        with patch.object(ra, 'download_provenance', return_value=self.record), \
             patch.object(ra, 'git', side_effect=lambda repo, *args: '2' * 40 if args[0] == 'rev-parse' else ''):
            return ra.verify_provenance(self.api, 'repo', 12, 77, 1, 100, self.pol)

    def test_exact_trusted_run_and_immutable_artifact_accepted(self):
        self.assertEqual(self.verify(), self.record)

    def test_same_bot_identity_other_workflow_is_not_trusted(self):
        self.run['path'] = '.github/workflows/unrelated.yml'
        with self.assertRaises(ValueError):
            self.verify()

    def test_forged_run_attempt_or_artifact_binding_rejected(self):
        for field, value in [('run_attempt', 2), ('event', 'pull_request')]:
            original = self.run[field]
            self.run[field] = value
            with self.assertRaises(ValueError):
                self.verify()
            self.run[field] = original
        self.artifact['workflow_run']['id'] = 78
        with self.assertRaises(ValueError):
            self.verify()

    def test_expired_record_does_not_authorize_deletion(self):
        self.artifact['expired'] = True
        with self.assertRaises(ValueError):
            self.verify()

    def test_forged_pr_or_source_sha_rejected(self):
        for field, value in [('pr', 13), ('trusted', '4' * 40), ('repository', 'other/repo')]:
            original = self.record[field]
            self.record[field] = value
            with self.assertRaises(ValueError):
                self.verify()
            self.record[field] = original

    def test_shared_bot_check_without_provenance_reference_ignored(self):
        self.api.paged.return_value = [{'sha': '3' * 40}]
        self.api.request.side_effect = lambda *a: {'check_runs': [{
            'app': {'slug': 'github-actions'}, 'name': self.pol['check_name'],
            'status': 'completed', 'conclusion': 'success', 'external_id': 'unrelated-workflow'}]}
        with patch.object(ra, 'git', return_value='3' * 40 + '\n'):
            state = ra.load_state(self.api, 'repo', '3' * 40, 12, self.pol)
        self.assertFalse(state['managed'])

    def test_check_text_cannot_replace_artifact_state(self):
        self.api.paged.return_value = [{'sha': '3' * 40}]
        forged = copy.deepcopy(self.state)
        forged['managed']['unexpected'] = {}
        self.api.request.side_effect = lambda *a: {'check_runs': [{
            'app': {'slug': 'github-actions'}, 'name': self.pol['check_name'],
            'status': 'completed', 'conclusion': 'success', 'external_id': 'related-articles-v2:77:1:100',
            'output': {'text': ra.encode_state(forged, 45000)}}]}
        with patch.object(ra, 'git', return_value='3' * 40 + '\n'), \
             patch.object(ra, 'verify_provenance', return_value=self.record):
            state = ra.load_state(self.api, 'repo', '3' * 40, 12, self.pol)
        self.assertFalse(state['managed'])

    def test_signed_artifact_download_never_forwards_github_credentials(self):
        buffer = io.BytesIO()
        with zipfile.ZipFile(buffer, 'w') as package:
            package.writestr('provenance.json', json.dumps(self.record))
        response = MagicMock()
        response.__enter__.return_value = response
        response.read.return_value = buffer.getvalue()
        anonymous, authenticated = MagicMock(), MagicMock()
        anonymous.open.return_value = response
        authenticated.open.side_effect = urllib.error.HTTPError('https://api.github.com', 302, 'Found',
            {'Location': 'https://artifact.example/signed-file'}, None)
        self.api.token = 'test-credential'
        with patch.object(ra.urllib.request, 'build_opener', side_effect=[anonymous, authenticated]):
            record = ra.download_provenance(self.api, 100)
        self.assertEqual(record, self.record)
        initial = authenticated.open.call_args.args[0]
        redirected = anonymous.open.call_args.args[0]
        self.assertEqual(initial.get_header('Authorization'), 'Bearer test-credential')
        self.assertIsNone(redirected.get_header('Authorization'))

    def test_validation_children_receive_no_model_or_write_credentials(self):
        with patch.dict('os.environ', {'GITHUB_TOKEN': 'secret', 'OPENAI_API_KEY': 'secret', 'GH_TOKEN': 'secret'}):
            environment = ra.validation_environment()
        self.assertFalse({'GITHUB_TOKEN', 'OPENAI_API_KEY', 'GH_TOKEN'} & environment.keys())


if __name__ == '__main__':
    unittest.main()
