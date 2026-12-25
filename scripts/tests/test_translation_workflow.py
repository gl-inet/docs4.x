"""Offline contracts for translation execution, safety, and publication.

Prompt assertions protect instructions, not model compliance. A live pilot and
full workflow are still required to verify translation behavior and endpoint support.
"""
from pathlib import Path
import unittest

import yaml
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from doc_languages import ACTIVE_LANGS, ACTIVE_TRANSLATION_LANGS
import translation_guard

ROOT = Path(__file__).resolve().parents[2]


class TranslationWorkflowTests(unittest.TestCase):
    def workflow(self):
        return yaml.load(
            (ROOT / '.github/workflows/translation.yml').read_text(encoding='utf-8'),
            Loader=yaml.BaseLoader,
        )

    def test_translation_model_is_explicitly_pinned(self):
        steps = self.workflow()['jobs']['translate']['steps']
        action = next(s for s in steps if s.get('uses', '').startswith('openai/codex-action@'))
        self.assertEqual(action['with']['model'], 'gpt-6.1-sol')

    def test_translation_effort_and_workspace_boundary_are_explicit(self):
        job = self.workflow()['jobs']['translate']
        self.assertEqual(job['permissions'], {'contents': 'read'})
        action = next(s for s in job['steps'] if s.get('uses', '').startswith('openai/codex-action@'))
        self.assertEqual(action['with']['effort'], 'high')
        self.assertEqual(action['with']['permission-profile'], ':workspace')
        self.assertNotIn('sandbox', action['with'])
        self.assertNotIn('safety-strategy', action['with'])
        self.assertEqual(action['with']['codex-args'], '["--ephemeral"]')

    def test_prompt_keeps_git_writes_outside_the_model_step(self):
        prompt = (ROOT / '.github/codex/prompts/translation.md').read_text(encoding='utf-8')
        for rule in (
            'Do not write the Git index, objects, refs, or configuration',
            'Do not run `git add`, `git restore`, `git reset`',
            "overrides the skill's staging instruction",
            'restore only that unit\'s specific file',
            'write them only after that command succeeds',
            'Do not restore whole language trees',
            '`translation_delta.py diff` and `mark` do not require a writable Git index',
        ):
            with self.subTest(rule=rule):
                self.assertIn(rule, prompt)
        steps = self.workflow()['jobs']['translate']['steps']
        codex = next(i for i, s in enumerate(steps) if s.get('uses', '').startswith('openai/codex-action@'))
        capture = next(i for i, s in enumerate(steps) if s.get('id') == 'diff')
        self.assertLess(codex, capture)
        self.assertIn('git add -N .', steps[capture]['run'])

    def test_prompt_requires_semantic_edits_and_observed_changes(self):
        prompt = (ROOT / '.github/codex/prompts/translation.md').read_text(encoding='utf-8')
        for rule in (
            'Do not run `git merge-file` or a three-way text merge',
            'Never resolve conflicts by deleting conflict markers with a regex',
            'Locate sections using their shared heading IDs and the actual localized text',
            'verify the intended match count',
            'inspect `git diff -- <target-path>`',
            'the full content of new, untracked files',
            'Do not report an update unless the resulting content proves it',
        ):
            with self.subTest(rule=rule):
                self.assertIn(rule, prompt)

    def test_prompt_requires_complete_units_and_real_new_page_translations(self):
        prompt = (ROOT / '.github/codex/prompts/translation.md').read_text(encoding='utf-8')
        for rule in (
            'at most about 600 changed lines',
            'Run at most two subagents at a time',
            'Keep a per-unit checklist',
            'translate, inspect the actual diff',
            'python scripts/i18n_check.py <pages> --lang <lang>',
            'mark only that reviewed unit',
            'only the parent marks cache entries',
            'translate its full in-scope content for each target language',
            'An English copy may be temporary working material, never a finished translation',
            'translation work, not English `source_issues`',
            'Reserve `source_issues` for specific defects in English source material',
            'python scripts/translation_delta.py --fail-on-delta --json',
            'Set `validation.passed` to true only when all final checks and builds actually pass',
        ):
            with self.subTest(rule=rule):
                self.assertIn(rule, prompt)

    def test_prompt_distinguishes_pages_from_deletions_and_non_page_units(self):
        prompt = (ROOT / '.github/codex/prompts/translation.md').read_text(encoding='utf-8')
        for rule in (
            "mark only that reviewed unit's existing in-scope sources",
            'For surviving Markdown pages under `docs/<lang>/docs/`',
            'Do not pass deleted pages, `mkdocs.yml`, overrides, or assets to this page-only command',
            'verify removal of the old localized path',
            'updated inbound links and redirects',
            '`mark` applies its file checks where supported',
            'unrelated pending work does not block that slot',
            'Downloads and deleted sources are not `mark` inputs',
            'report an unsupported cleanup explicitly rather than editing the cache directly',
            'Every remaining diagnostic and cache delta must be resolved before final completion',
        ):
            with self.subTest(rule=rule):
                self.assertIn(rule, prompt)

    def test_all_translation_stages_use_the_prepared_revision(self):
        jobs = self.workflow()['jobs']
        self.assertEqual(jobs['prepare']['outputs']['source_sha'], '${{ steps.source.outputs.sha }}')
        source = next(s for s in jobs['prepare']['steps'] if s.get('id') == 'source')
        self.assertIn('echo "sha=$(git rev-parse HEAD)" >> "$GITHUB_OUTPUT"', source['run'])
        self.assertLess(source['run'].index('test -z'), source['run'].index('echo "sha='))
        for name in ('translate', 'validate', 'publish'):
            with self.subTest(job=name):
                self.assertIn('prepare', jobs[name]['needs'])
                checkout = next(s for s in jobs[name]['steps']
                                if s.get('uses', '').startswith('actions/checkout@'))
                self.assertEqual(checkout['with']['ref'], '${{ needs.prepare.outputs.source_sha }}')
                self.assertEqual(checkout['with']['fetch-depth'], '0')
        steps = jobs['translate']['steps']
        restore = next(i for i, s in enumerate(steps) if s.get('run') == 'git switch -C master')
        codex = next(i for i, s in enumerate(steps) if s.get('uses', '').startswith('openai/codex-action@'))
        self.assertLess(restore, codex)
        self.assertNotIn('origin/master', steps[restore]['run'])

    def test_publish_checks_master_before_applying_or_writing(self):
        publish = self.workflow()['jobs']['publish']
        step = next(s for s in publish['steps'] if s.get('id') == 'pull_request')
        self.assertEqual(step['env']['SOURCE_SHA'], '${{ needs.prepare.outputs.source_sha }}')
        command = step['run']
        fetch = command.index('git fetch origin master')
        compare = command.index('test "$(git rev-parse origin/master)" = "$SOURCE_SHA"')
        stop = command.index('exit 1;', compare)
        self.assertLess(fetch, compare)
        self.assertLess(compare, stop)
        for operation in ('git apply --index', 'git switch -c', 'core.hooksPath=/dev/null commit', 'git push', 'gh pr create'):
            self.assertLess(stop, command.index(operation))
        self.assertIn('Run the workflow again.', command)
        self.assertNotIn('gh pr merge', command)

    def test_original_guard_runs_before_validation_or_publication(self):
        jobs = self.workflow()['jobs']
        copy = 'cp scripts/translation_guard.py "$RUNNER_TEMP/translation_guard.py"'
        apply = 'git apply --index "$RUNNER_TEMP/translation/codex.patch"'
        report = '--report "$RUNNER_TEMP/translation/codex-output.json"'
        for name in ('validate', 'publish'):
            with self.subTest(job=name):
                steps = jobs[name]['steps']
                guard = next(s for s in steps if copy in s.get('run', ''))
                command = guard['run']
                self.assertLess(command.index(copy), command.index(apply))
                self.assertLess(command.index(apply), command.index(report))
                self.assertIn('-I "$RUNNER_TEMP/translation_guard.py"', command)
                downloads = {s['with']['name']: s['with']['path'] for s in steps
                             if s.get('uses', '').startswith('actions/download-artifact@')}
                for artifact in ('codex-patch', 'codex-report'):
                    self.assertEqual(downloads[artifact], '${{ runner.temp }}/translation')
                if name == 'validate':
                    install = next(s for s in steps if 'pip install' in s.get('run', ''))
                    self.assertLess(steps.index(guard), steps.index(install))
                else:
                    for operation in ('git switch -c', 'core.hooksPath=/dev/null commit',
                                      'git push', 'gh pr create'):
                        self.assertLess(command.index(report), command.index(operation))
                    self.assertNotIn('git commit -m', command)

    def test_publish_report_consumers_use_temporary_artifacts(self):
        steps = self.workflow()['jobs']['publish']['steps']
        for name in ('Create translation PR', 'Create issue for English source problems',
                     'Fail when Codex did not complete the sync'):
            command = next(s['run'] for s in steps if s.get('name') == name)
            for line in command.splitlines():
                if 'codex-output.json' in line:
                    self.assertIn('"$RUNNER_TEMP/translation/codex-output.json"', line)

    def test_schedule_languages_and_reporting_are_preserved(self):
        workflow = self.workflow()
        self.assertEqual(workflow['on']['schedule'],
                         [{'cron': '23 7 * * 1-5', 'timezone': 'Asia/Shanghai'}])
        self.assertIn('workflow_dispatch', workflow['on'])
        jobs = workflow['jobs']
        validate = '\n'.join(s.get('run', '') for s in jobs['validate']['steps'])
        languages = ' '.join(ACTIVE_TRANSLATION_LANGS)
        self.assertIn(f'for lang in {languages};', validate)
        cleanup = next(s['run'] for s in jobs['validate']['steps']
                       if s.get('name') == 'Remove generated sites')
        self.assertIn(f'for lang in {languages};', cleanup)
        self.assertEqual(ACTIVE_TRANSLATION_LANGS, translation_guard.LANGS)
        for check in ('--strict', 'i18n_check.py --base HEAD', 'anchors.py check', '--fail-on-delta --json'):
            self.assertIn(check, validate)
        reporter_checkout = jobs['report']['steps'][0]
        self.assertEqual(reporter_checkout['with']['ref'], '${{ github.sha }}')
        self.assertEqual(jobs['report']['needs'], ['prepare', 'translate', 'validate', 'publish'])
        self.assertEqual(jobs['translate']['outputs']['has_changes'], '${{ steps.diff.outputs.has_changes }}')

    def test_public_language_boundaries_match_registry(self):
        deploy = yaml.load((ROOT / '.github/workflows/deploy.yml').read_text(encoding='utf-8'),
                           Loader=yaml.BaseLoader)
        define = deploy['jobs']['prepare']['steps'][0]['run']
        import json
        self.assertIn('json=' + json.dumps(list(ACTIVE_LANGS), separators=(',', ':')), define)
        pr = yaml.load((ROOT / '.github/workflows/pr-check.yml').read_text(encoding='utf-8'),
                       Loader=yaml.BaseLoader)
        for path in ('.github/workflows/deploy.yml', '.github/workflows/translation.yml',
                     '.github/codex/prompts/translation.md', '.github/codex/prompts/pr-review.md'):
            self.assertIn(path, pr['on']['pull_request']['paths'])
        prompt = (ROOT / '.github/codex/prompts/translation.md').read_text(encoding='utf-8')
        self.assertIn('--lang ' + ' '.join(ACTIVE_TRANSLATION_LANGS), prompt)
        self.assertIn('Skip the Downloads page entirely for `nl`, `sv`, `uk`, and `ko`.', prompt)
        for name in ('translation', 'pr-review'):
            text = (ROOT / f'.github/codex/prompts/{name}.md').read_text(encoding='utf-8')
            self.assertIn('supersedes preparation-only or inactive-Korean', text)

    def test_prompt_keeps_translation_on_the_prepared_revision(self):
        prompt = (ROOT / '.github/codex/prompts/translation.md').read_text(encoding='utf-8')
        self.assertIn('prepared source SHA', prompt)
        self.assertIn('do not fetch, pull, switch to another revision', prompt)
        self.assertNotIn('latest `origin/master`', prompt)

    def test_source_issue_report_selects_repository_without_checkout(self):
        workflow = yaml.load(
            (ROOT / '.github/workflows/translation.yml').read_text(encoding='utf-8'),
            Loader=yaml.BaseLoader,
        )
        publish = workflow['jobs']['publish']
        checkout = next(s for s in publish['steps'] if s.get('uses', '').startswith('actions/checkout@'))
        # Blocked/no-patch results skip checkout but must still report source issues.
        self.assertIn("needs.validate.result == 'success'", checkout['if'])
        issue = next(s for s in publish['steps'] if s.get('name') == 'Create issue for English source problems')
        self.assertIn("steps.pull_request.outputs.created != 'true'", issue['if'])
        self.assertEqual(issue['env']['GH_TOKEN'], '${{ github.token }}')
        self.assertIn('(.source_issues // []) | length > 0', issue['run'])
        self.assertIn('gh issue create --repo "$GITHUB_REPOSITORY"', issue['run'])
        self.assertIn('--body-file "$RUNNER_TEMP/english-source-issues.md"', issue['run'])
        # Reporting must not convert a blocked model result to success.
        final = next(s for s in publish['steps'] if s.get('name') == 'Fail when Codex did not complete the sync')
        self.assertIn('"$status" = "blocked"', final['run'])
        self.assertIn('exit 1', final['run'])


if __name__ == '__main__':
    unittest.main()
