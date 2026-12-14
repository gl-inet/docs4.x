#!/usr/bin/env python3
"""Trusted PR planner/writer. PR blobs are data, never imported or executed.

Model analysis is read-only. Rendering and publishing independently rebuild the
same patch from immutable git objects and authenticated workflow artifacts.
"""
from __future__ import annotations

import argparse
import base64
import copy
import difflib
import hashlib
import io
from html.parser import HTMLParser
import json
import os
from pathlib import Path, PurePosixPath
import posixpath
import re
import subprocess
import sys
import tempfile
from urllib.parse import quote, unquote, urlsplit
import urllib.request
import urllib.error
import zipfile
import zlib

sys.path.insert(0, str(Path(__file__).resolve().parent))
from github_api import GitHub, NoRedirect

ROOT = Path(__file__).resolve().parents[1]
SHA = re.compile(r"[0-9a-f]{40}\Z")
BOT = 'github-actions[bot]'
PROVENANCE_ID = re.compile(r'related-articles-v2:(\d+):(\d+):(\d+)\Z')
COMMENT_MARKER = '<!-- router-related-articles-report -->'
STATE_MARKER = "<!-- related-articles-state:"
DIRECTIVE = re.compile(r'^related-articles: (reject|allow) `([^`\r\n]+)` `([^`\r\n]+)`[ \t]*$', re.M)
LABEL = re.compile(r"(?m)^(?:#{1,6} +)?(?:\*\*)?Related Articles:?(?:\*\*)?(?: +\{#[^}]+\})?[ \t]*\r?$")
LINK = re.compile(r"^- \[([^\]\r\n]+)\]\(([^)\s]+)\)[ \t]*$")
FOOTER = re.compile(r"(?mi)^---[ \t]*\r?\n\s*\r?\n(?=(?:Still have questions\?|Need (?:more )?help|Have questions\?|--8<--|\{% include))")


def digest(value):
    return hashlib.sha256(value).hexdigest()


def read_json(path, limit=2_000_000):
    raw = Path(path).read_bytes()
    if len(raw) > limit:
        raise ValueError("JSON input exceeds limit")
    def unique(pairs):
        result = {}
        for key, value in pairs:
            if key in result:
                raise ValueError("Duplicate JSON key")
            result[key] = value
        return result
    return json.loads(raw, object_pairs_hook=unique,
                      parse_constant=lambda x: (_ for _ in ()).throw(ValueError(x)))


def write_json(path, data):
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    Path(path).write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def validation_environment():
    return {key: value for key, value in os.environ.items() if key not in {
        'GITHUB_TOKEN', 'GH_TOKEN', 'OPENAI_API_KEY', 'CODEX_API_KEY',
        'ACTIONS_RUNTIME_TOKEN', 'ACTIONS_ID_TOKEN_REQUEST_TOKEN'}}


def policy():
    import yaml
    return yaml.safe_load((ROOT / '.github/codex/related-articles-policy.yml').read_text(encoding='utf-8'))


def safe_path(path):
    if (not isinstance(path, str) or len(path) > 500 or not path.startswith('docs/')
            or '\\' in path or any(ord(c) < 32 or ord(c) == 127 for c in path)
            or any(p in ('', '.', '..') for p in path.split('/'))):
        raise ValueError('Unsafe document path')
    return path


def git(repo, *args, binary=False):
    result = subprocess.run(['git', '-c', 'core.hooksPath=/dev/null', '-C', str(repo), *args],
                            check=True, capture_output=True)
    return result.stdout if binary else result.stdout.decode('utf-8')


def tree(repo, sha, prefix='docs/'):
    if not SHA.fullmatch(sha):
        raise ValueError('Full commit SHA required')
    result = {}
    for entry in git(repo, 'ls-tree', '-r', '-z', sha, '--', prefix).split('\0'):
        if not entry:
            continue
        meta, path = entry.split('\t', 1)
        safe_path(path)
        mode, kind, oid = meta.split()
        if mode != '100644' or kind != 'blob':
            raise ValueError('Documentation must be regular non-executable blobs')
        result[path] = oid
    return result


def blobs(repo, entries):
    if not entries:
        return {}
    import io
    result = subprocess.run(['git', '-C', str(repo), 'cat-file', '--batch'],
                            input=''.join(oid + '\n' for oid in entries.values()).encode(),
                            check=True, capture_output=True).stdout
    stream, output = io.BytesIO(result), {}
    for path, oid in entries.items():
        actual, kind, size = stream.readline().decode().split()
        if actual != oid or kind != 'blob':
            raise ValueError('Unexpected git object')
        output[path] = stream.read(int(size))
        if stream.read(1) != b'\n':
            raise ValueError('Truncated git object')
    return output


def changes(repo, base, head):
    if not SHA.fullmatch(base) or not SHA.fullmatch(head):
        raise ValueError('Full SHAs required')
    merge = git(repo, 'merge-base', base, head).strip()
    fields = iter(git(repo, 'diff', '--no-ext-diff', '--no-textconv', '--find-renames',
                      '--name-status', '-z', merge, head, '--', 'docs/').split('\0')[:-1])
    result = []
    for status in fields:
        first = safe_path(next(fields))
        second = safe_path(next(fields)) if status.startswith('R') else first
        result.append({'status': status[0], 'old': first if status[0] != 'A' else None,
                       'new': second if status[0] != 'D' else None})
    return merge, result


def split_article(raw):
    """Return exact prefix/suffix outside an unambiguous footer-owned region."""
    text = raw.decode('utf-8')
    matches = list(LABEL.finditer(text))
    if len(matches) > 1:
        raise ValueError('Multiple Related Articles blocks require manual review')
    footer = FOOTER.search(text)
    end = footer.start() if footer else len(text)
    if not matches:
        # Unknown trailing includes/footers must not be silently moved.
        if re.search(r'(?m)^(?:--8<--|\{% include)', text[:end]):
            raise ValueError('Unrecognized include placement')
        return text[:end], [], text[end:]
    label = matches[0]
    if label.start() >= end:
        raise ValueError('Related Articles after shared footer')
    before = text[:label.start()]
    separator = re.search(r'(?:\r?\n){2}---[ \t]*\r?\n(?:[ \t]*\r?\n)+\Z', before)
    if not separator:
        raise ValueError('Related Articles separator is missing or ambiguous')
    prefix = before[:separator.start()]
    # The generated region owns two newlines before its separator.
    entries = []
    for line in text[label.end():end].splitlines():
        if not line.strip():
            continue
        match = LINK.fullmatch(line)
        if not match:
            raise ValueError('Complex Related Articles contents require manual review')
        entries.append({'label': match[1], 'href': match[2]})
    return prefix, entries, text[end:]


def body_hash(raw):
    try:
        before, _, after = split_article(raw)
        return digest((before.rstrip() + '\n' + after).encode())
    except ValueError:
        return digest(raw)


def title(raw):
    match = re.search(r'^# +(.+?)\s*(?:\{#[^}]+\})?\s*$', raw.decode('utf-8'), re.M)
    if not match:
        raise ValueError('Article has no H1 title')
    text = match[1].strip()
    if any(c in text for c in '[]\r\n'):
        raise ValueError('Unsupported title for link label')
    return text


def config_data(raw):
    import yaml
    data = yaml.safe_load(raw.decode('utf-8'))
    if not isinstance(data, dict) or not isinstance(data.get('nav'), list):
        raise ValueError('Expected plain-data MkDocs navigation')
    return data


def catalog(snapshot, cfg, pol):
    root = pol['docs_root'] + '/'
    nav = set()
    def walk(node):
        if isinstance(node, str):
            if not urlsplit(node).scheme and node.endswith('.md'):
                path = safe_path(root + node)
                nav.add(path)
        elif isinstance(node, list):
            for child in node:
                walk(child)
        elif isinstance(node, dict):
            for child in node.values():
                walk(child)
        else:
            raise ValueError('Invalid navigation value')
    for section in cfg['nav']:
        if isinstance(section, dict):
            for name, value in section.items():
                if name in pol['sections']:
                    walk(value)
    redirects = {}
    for plugin in cfg.get('plugins', []):
        if isinstance(plugin, dict) and 'redirects' in plugin:
            redirects = plugin['redirects'].get('redirect_maps', {})
    result = {}
    for path in sorted(nav):
        relative = path[len(root):]
        if (relative.split('/')[0] not in pol['directories'] or PurePosixPath(path).name == 'index.md'
                or relative in redirects):
            continue
        if path not in snapshot:
            raise ValueError('Navigation points to missing article: ' + path)
        raw = snapshot[path]
        if len(raw) > pol['max_article_bytes']:
            raise ValueError('Article exceeds budget: ' + path)
        result[path] = {'title': title(raw), 'body_hash': body_hash(raw), 'sha256': digest(raw)}
    if len(result) > pol['max_articles'] or sum(len(snapshot[p]) for p in result) > pol['max_corpus_bytes']:
        raise ValueError('Corpus exceeds budget; coverage would be incomplete')
    return result, redirects


def target(path, href, pol):
    parsed = urlsplit(href)
    if parsed.scheme or parsed.netloc:
        base = pol['site_url']
        if not href.startswith(base):
            return None
        relative = unquote(urlsplit(href[len(base):]).path).rstrip('/')
        relative = relative if relative.endswith('.md') else relative + '.md'
        value = pol['docs_root'] + '/' + relative
    else:
        relative = unquote(parsed.path)
        if not relative:
            return path
        value = posixpath.normpath(posixpath.join(posixpath.dirname(path), relative))
    try:
        return safe_path(value)
    except ValueError:
        return None


def pair_key(a, b):
    if a == b:
        raise ValueError('Self link')
    return '\n'.join(sorted((safe_path(a), safe_path(b))))


def empty_state(repository, pr):
    return {'schema': 1, 'repository': repository, 'pr': pr, 'managed': {}, 'blocked': [],
            'input_head': '', 'output_head': '', 'files': {}, 'directives': {}}


def encode_state(state, limit):
    packed = base64.b64encode(zlib.compress(json.dumps(state, ensure_ascii=False).encode())).decode()
    if len(packed) > limit:
        raise ValueError('Provenance state exceeds limit; cannot safely publish')
    return STATE_MARKER + packed + ' -->'


def decode_state(text, repository, pr):
    if text.count(STATE_MARKER) != 1:
        raise ValueError('Missing or ambiguous provenance state')
    encoded = text.split(STATE_MARKER, 1)[1].split(' -->', 1)[0]
    dec = zlib.decompressobj()
    raw = dec.decompress(base64.b64decode(encoded, validate=True), 2_000_001)
    if len(raw) > 2_000_000 or not dec.eof or dec.unused_data:
        raise ValueError('Invalid compressed state')
    state = json.loads(raw)
    if (state['schema'] != 1 or state['repository'] != repository or state['pr'] != pr
            or not isinstance(state['managed'], dict) or not isinstance(state['blocked'], list)):
        raise ValueError('Wrong provenance identity')
    return state


def eligible(pr, repository, pol):
    return (pr['state'] == 'open' and not pr.get('draft')
            and pr['base']['repo']['full_name'] == repository
            and pr['head']['repo'] and pr['head']['repo']['full_name'] == repository
            and pr['base']['ref'] in pol['base_branches']
            and pr['head']['ref'] not in pol['base_branches'])


def permission(api, actor):
    if not re.fullmatch(r'[A-Za-z0-9_.\[\]-]+', actor):
        return False
    return api.request('GET', 'collaborators/' + quote(actor, safe='') + '/permission').get('permission') in {'write', 'maintain', 'admin'}


def human_directives(api, pr, state, pol):
    """Only explicit pair commands by currently authorized humans affect state.

    Replayed old allows must not override a later withdrawal. Remember exact
    comment revisions, including their text hash; never execute prose.
    """
    current = copy.deepcopy(state)
    processed = current.setdefault('directives', {})
    records = []
    for endpoint in (f'issues/{pr}/comments', f'pulls/{pr}/reviews'):
        for record in api.paged(endpoint):
            body = record.get('body') or ''
            if not DIRECTIVE.search(body) or record.get('user', {}).get('type') != 'User':
                continue
            records.append((record.get('updated_at') or record.get('submitted_at') or '', endpoint, record))
    permissions = {}
    for _, endpoint, record in sorted(records, key=lambda value: (value[0], value[1], value[2]['id'])):
        identity = endpoint + '/' + str(record['id'])
        fingerprint = digest((record.get('body') or '').encode())
        if processed.get(identity) == fingerprint:
            continue
        login = record['user']['login']
        if login not in permissions:
            permissions[login] = permission(api, login)
        if not permissions[login]:
            continue
        for match in DIRECTIVE.finditer(record['body']):
            action, a, b = match.groups()
            prefix = pol['docs_root'] + '/'
            if any(not p.startswith(prefix) or p[len(prefix):].split('/')[0] not in pol['directories'] or not p.endswith('.md') for p in (a, b)):
                raise ValueError('Human directive points outside allowed Router docs')
            key = pair_key(a, b)
            blocked = set(current['blocked'])
            if action == 'reject':
                blocked.add(key)
            else:
                blocked.discard(key)
            current['blocked'] = sorted(blocked)
        processed[identity] = fingerprint
    return current


def artifact_name(pol, pr, attempt):
    return f"{pol['provenance_prefix']}-pr-{pr}-attempt-{attempt}"


def download_provenance(api, artifact_id):
    """GitHub's artifact redirect is followed WITHOUT forwarding credentials."""
    url = f'https://api.github.com/repos/{api.repository}/actions/artifacts/{artifact_id}/zip'
    request = urllib.request.Request(url, headers={
        'Authorization': f'Bearer {api.token}', 'Accept': 'application/vnd.github+json',
        'User-Agent': 'docs4.x-related-articles'})
    opener = urllib.request.build_opener(NoRedirect())
    # NoRedirect intentionally rejects generic redirects. Here the only
    # authenticated URL is the fixed GitHub endpoint; read its signed redirect.
    class ArtifactRedirect(urllib.request.HTTPRedirectHandler):
        def redirect_request(self, req, fp, code, msg, headers, newurl):
            return None
    authenticated = urllib.request.build_opener(ArtifactRedirect())
    try:
        response = authenticated.open(request, timeout=30)
    except urllib.error.HTTPError as error:
        if error.code != 302:
            raise
        location = error.headers['Location']
        parsed = urlsplit(location)
        if parsed.scheme != 'https' or not parsed.hostname or parsed.username or parsed.password:
            raise ValueError('Invalid artifact redirect')
        response = opener.open(urllib.request.Request(location), timeout=30)
    with response:
        archive = response.read(4_000_001)
    if len(archive) > 4_000_000:
        raise ValueError('Provenance archive too large')
    with zipfile.ZipFile(io.BytesIO(archive)) as package:
        if package.namelist() != ['provenance.json'] or package.getinfo('provenance.json').file_size > 2_000_000:
            raise ValueError('Unexpected provenance artifact contents')
        return json.loads(package.read('provenance.json'))


def verify_provenance(api, repo, pr, run_id, attempt, artifact_id, pol):
    """A shared bot/check name is not an authority: bind to a real run artifact."""
    run = api.request('GET', f'actions/runs/{run_id}/attempts/{attempt}')
    artifact = api.request('GET', f'actions/artifacts/{artifact_id}')
    if (run['id'] != run_id or run['run_attempt'] != attempt
            or run['path'].split('@', 1)[0] != pol['workflow_path'] or run['event'] != 'pull_request_target'
            or run['repository']['full_name'] != api.repository
            or artifact['name'] != artifact_name(pol, pr, attempt) or artifact['expired']
            or artifact['workflow_run']['id'] != run_id):
        raise ValueError('Artifact is not from the trusted maintenance workflow')
    record = download_provenance(api, artifact_id)
    if (record.get('schema') != 2 or record.get('repository') != api.repository or record.get('pr') != pr
            or record.get('workflow') != pol['workflow_path'] or record.get('run_id') != run_id
            or record.get('run_attempt') != attempt or record.get('trusted') != run['head_sha']
            or not SHA.fullmatch(record.get('trusted', ''))):
        raise ValueError('Provenance identity or source SHA mismatch')
    # The source of that run must be in the currently trusted base history.
    # A PR-controlled workflow on a feature branch cannot impersonate it.
    trusted_head = git(ROOT, 'rev-parse', 'HEAD').strip()
    git(repo, 'merge-base', '--is-ancestor', record['trusted'], trusted_head)
    state = record['state']
    if (state.get('schema') != 1 or state.get('repository') != api.repository or state.get('pr') != pr
            or not SHA.fullmatch(state.get('input_head', '')) or not SHA.fullmatch(state.get('output_head', ''))):
        raise ValueError('Invalid provenance state')
    return record


def load_state(api, repo, head, pr, pol):
    """Only artifact-verified records on the current PR ancestry confer ownership."""
    ancestors = git(repo, 'rev-list', '--max-count=10000', head).splitlines()
    # Query checks for PR head commits, newest first, bounded without silently
    # discarding state. On exhaustion require a report/manual state recovery.
    commits = api.paged(f'pulls/{pr}/commits')
    candidates = [head] + [c['sha'] for c in reversed(commits) if c['sha'] != head]
    for sha in candidates:
        if sha not in ancestors:
            continue
        for page in range(1, 11):
            runs = api.request('GET', f'commits/{sha}/check-runs?check_name={quote(pol["check_name"])}&filter=all&per_page=100&page={page}')['check_runs']
            for run in runs:
                identity = PROVENANCE_ID.fullmatch(run.get('external_id') or '')
                if (run['app'].get('slug') != 'github-actions' or not identity or run['name'] != pol['check_name']
                        or run['status'] != 'completed' or run['conclusion'] not in ('success', 'neutral')):
                    continue
                try:
                    record = verify_provenance(api, repo, pr, *map(int, identity.groups()), pol)
                    state = decode_state(run.get('output', {}).get('text', ''), api.repository, pr)
                    if state != record['state']:
                        continue
                except (ValueError, subprocess.CalledProcessError, urllib.error.HTTPError) as error:
                    # Missing/expired/unverified records never authorize deletion.
                    print(f'Unusable provenance record: {type(error).__name__}')
                    continue
                if state['output_head'] != sha:
                    continue
                return state
            if len(runs) < 100:
                break
        else:
            raise ValueError('Check history exceeds safe pagination')
    return empty_state(api.repository, pr)


def prepare(repo, base, head, pol, state):
    merge, changed = changes(repo, base, head)
    entries = tree(repo, head)
    snapshot = blobs(repo, entries)
    cfg = config_data(snapshot[pol['config']])
    articles, redirects = catalog(snapshot, cfg, pol)
    old_snapshot = blobs(repo, tree(repo, merge))
    navigation_changed = old_snapshot.get(pol['config']) != snapshot[pol['config']]
    touched = {p for c in changed for p in (c['old'], c['new']) if p}
    seeds = set()
    for path in touched & articles.keys():
        if path not in old_snapshot or body_hash(old_snapshot[path]) != body_hash(snapshot[path]):
            seeds.add(path)
    if navigation_changed:
        seeds.update(articles)
    affected = set()
    for path in articles:
        try:
            _, links, _ = split_article(snapshot[path])
        except ValueError:
            if path in touched:
                seeds.add(path)
            continue
        for entry in links:
            other = target(path, entry['href'], pol)
            if other and other != path and (path in touched or other in touched):
                affected.add(pair_key(path, other))
                if other in articles:
                    seeds.update((path, other))
    for key in state['managed']:
        a, b = key.split('\n')
        if a in touched or b in touched:
            affected.add(key)
            seeds.update(p for p in (a, b) if p in articles)
    context = {'base': base, 'head': head, 'merge_base': merge, 'changed': changed,
               'seeds': sorted(seeds), 'affected_pairs': sorted(affected),
               'catalog_sha256': digest(json.dumps(articles, sort_keys=True).encode())}
    return context, articles, redirects, snapshot


def bot_only(repo, head, state, sender, bot):
    if not bot or sender != bot or state['output_head'] != head or state['input_head'] == head:
        return False
    parents = git(repo, 'rev-list', '--parents', '-n', '1', head).strip().split()
    if parents != [head, state['input_head']]:
        return False
    changed = git(repo, 'diff', '--name-only', '-z', state['input_head'], head).split('\0')[:-1]
    if set(changed) != set(state['files']):
        return False
    available = blobs(repo, tree(repo, head))
    return all(p in available and digest(available[p]) == state['files'][p] for p in changed)


def planned_entry(a, b, articles):
    return {'label': articles[b]['title'], 'href': quote(posixpath.relpath(b, posixpath.dirname(a)), safe='/.-_')}


def apply_plan(context, articles, redirects, snapshot, state, plan, pol):
    """Deterministic patch; manual entries are never acquired as owned entries."""
    fields = {'a', 'b', 'action', 'evidence_a', 'evidence_b', 'benefit_a_to_b', 'benefit_b_to_a', 'compatibility', 'reason'}
    if (set(plan) != {'complete', 'summary', 'unprocessed', 'relations'} or type(plan['complete']) is not bool
            or not isinstance(plan['summary'], str) or not isinstance(plan['unprocessed'], list)
            or not isinstance(plan['relations'], list) or len(plan['relations']) > pol['max_relations']):
        raise ValueError('Invalid plan')
    if not plan['complete'] or plan['unprocessed']:
        raise ValueError('Analysis incomplete; retain report but do not publish')
    current = copy.deepcopy(state)
    parts, notes, output = {}, [], {}
    for path in articles:
        try:
            parts[path] = list(split_article(snapshot[path]))
        except ValueError as error:
            notes.append(f'{path}: {error}')

    def exists(path, other):
        return [e for e in parts.get(path, ['', [], ''])[1] if target(path, e['href'], pol) == other]

    def owned(path, entry):
        return path in parts and entry in parts[path][1]

    # Human edits to an owned literal entry revoke ownership, including edits
    # to fragments/labels. Never recreate a withdrawn pair on the same run.
    for key, relation in list(current['managed'].items()):
        changed_owner = False
        for path, entry in relation['owned'].items():
            if path in articles and (path not in parts or not owned(path, entry)):
                changed_owner = True
        if changed_owner:
            current['blocked'] = sorted(set(current['blocked']) | {key})
            del current['managed'][key]
            notes.append('Human withdrawal/edit protected: ' + key.replace('\n', ' <-> '))

    # Verified in-repository move mapping only. Redirects are followed as data;
    # external targets and ambiguous chains cannot authorize an edit.
    moves = {c['old']: c['new'] for c in context['changed'] if c['status'] == 'R'}
    for old, new in redirects.items():
        old_path = pol['docs_root'] + '/' + old
        if not urlsplit(new).scheme:
            new_path = posixpath.normpath(pol['docs_root'] + '/' + new)
            if new_path in articles:
                moves[old_path] = new_path

    # Orphan clean-up touches only surviving endpoints' exact owned entries.
    for key, relation in list(current['managed'].items()):
        a, b = key.split('\n')
        if a in articles and b in articles:
            continue
        mapped = [moves.get(p, p) for p in (a, b)]
        if any(p not in articles for p in mapped):
            for path, entry in relation['owned'].items():
                if path in parts and entry in parts[path][1]:
                    parts[path][1].remove(entry)
            del current['managed'][key]
            notes.append('Removed owned link to deleted/out-of-scope article: ' + key.replace('\n', ' <-> '))
        # A move needs current semantic acceptance and is resolved below;
        # the old owned links are only removed if the new pair is accepted.

    seen = set()
    for relation in plan['relations']:
        if not isinstance(relation, dict) or set(relation) != fields:
            raise ValueError('Invalid relation fields')
        if any(not isinstance(v, str) or len(v) > 5000 or any(ord(c) < 32 and c not in '\n\r\t' for c in v) for v in relation.values()):
            raise ValueError('Invalid relation text')
        a, b = relation['a'], relation['b']
        key = pair_key(a, b)
        if key in seen or a not in articles or b not in articles or relation['action'] not in {'add', 'remove', 'defer'}:
            raise ValueError('Duplicate, out-of-scope or invalid relation')
        seen.add(key)
        if not ({a, b} & set(context['seeds']) or key in context['affected_pairs']):
            raise ValueError('Relation unrelated to PR changes')
        if relation['action'] == 'defer' or key in current['blocked']:
            notes.append('Deferred/protected: ' + key.replace('\n', ' <-> '))
            continue
        if a not in parts or b not in parts:
            notes.append('Ambiguous block; pair deferred: ' + key.replace('\n', ' <-> '))
            continue
        for path, evidence in ((a, relation['evidence_a']), (b, relation['evidence_b'])):
            if not evidence.strip() or evidence not in split_article(snapshot[path])[0]:
                raise ValueError('Evidence quote not present in current article')
        if any(not relation[f].strip() for f in ('benefit_a_to_b', 'benefit_b_to_a', 'compatibility', 'reason')):
            raise ValueError('Missing bilateral benefit or applicability')
        if relation['action'] == 'remove':
            if key not in current['managed']:
                notes.append('Manual/unknown link retained: ' + key.replace('\n', ' <-> '))
                continue
            managed = current['managed'].pop(key)
            for path, entry in managed['owned'].items():
                if owned(path, entry):
                    parts[path][1].remove(entry)
            current['blocked'] = sorted(set(current['blocked']) | {key})
            notes.append('Withdrawn owned relation: ' + relation['reason'])
            continue
        # Remove the old literal entries only for accepted, verified moves.
        for old_key, managed in list(current['managed'].items()):
            old_pair = old_key.split('\n')
            mapped = [moves.get(p, p) for p in old_pair]
            if old_key != key and len(set(mapped)) == 2 and pair_key(*mapped) == key:
                for path, entry in managed['owned'].items():
                    actual_path = moves.get(path, path)
                    if actual_path in parts and entry in parts[actual_path][1]:
                        parts[actual_path][1].remove(entry)
                del current['managed'][old_key]
        managed = current['managed'].setdefault(key, {'owned': {}, 'evidence': relation})
        managed['evidence'] = relation
        for path, other in ((a, b), (b, a)):
            if not exists(path, other):
                entry = planned_entry(path, other, articles)
                parts[path][1].append(entry)
                managed['owned'][path] = entry
        if not managed['owned']:
            del current['managed'][key]

    for path, (prefix, entries, suffix) in parts.items():
        _, old_entries, _ = split_article(snapshot[path])
        if entries == old_entries:
            continue
        newline = '\r\n' if b'\r\n' in snapshot[path] else '\n'
        before = prefix
        # Use exact outside bytes; only the inserted region owns its separator.
        region = ''
        if entries:
            region = newline * 2 + '---' + newline * 2 + 'Related Articles:' + newline * 2
            region += newline.join(f"- [{e['label']}]({e['href']})" for e in entries) + newline * 2
        text = before + region + suffix
        if not entries and suffix and not before.endswith(newline * 2):
            text = before + newline * 2 + suffix
        raw = text.encode('utf-8')
        check_prefix, check_entries, check_suffix = split_article(raw)
        if entries and (check_prefix != before or check_entries != entries or check_suffix != suffix):
            raise ValueError('Patch boundary invariant failed')
        output[path] = raw

    final = {**snapshot, **output}
    for relation in plan['relations']:
        if relation['action'] != 'add':
            continue
        a, b = relation['a'], relation['b']
        key = pair_key(a, b)
        if key in current['blocked'] or a not in parts or b not in parts:
            continue
        for path, other in ((a, b), (b, a)):
            entries = split_article(final[path])[1]
            if sum(target(path, e['href'], pol) == other for e in entries) != 1:
                raise ValueError('Accepted pair is not bilateral and unique')
    current['input_head'] = context['head']
    current['files'] = {p: digest(raw) for p, raw in output.items()}
    return output, current, notes


def save_bundle(out, context, articles, snapshot, state):
    out = Path(out)
    for name, value in (('context', context), ('catalog', articles), ('state', state)):
        write_json(out / (name + '.json'), value)
    for path in articles:
        destination = out / 'corpus' / path
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_bytes(snapshot[path])


def api_client(token='GITHUB_TOKEN'):
    return GitHub(os.environ['GITHUB_REPOSITORY'], os.environ[token])


def cmd_prepare(args):
    pol, api = policy(), api_client()
    event = read_json(args.event)
    pr = api.request('GET', f'pulls/{args.pr}')
    mode = os.environ.get('RELATED_ARTICLES_MODE', 'report') or 'report'
    if mode not in {'off', 'report', 'labelled', 'write'}:
        raise ValueError('Invalid RELATED_ARTICLES_MODE')
    context = {'run': False, 'write': False, 'reason': 'PR not eligible'}
    if mode != 'off' and api.repository == pol['repository'] and eligible(pr, api.repository, pol):
        bot = BOT
        sender = event.get('sender', {}).get('login', '')
        actor = os.environ.get('GITHUB_TRIGGERING_ACTOR') or os.environ.get('GITHUB_ACTOR', '')
        is_bot = bool(bot and sender == bot and actor == bot)
        if is_bot or permission(api, sender) and permission(api, actor):
            if pr['head']['sha'] != args.head or pr['base']['sha'] != args.base:
                raise ValueError('Event snapshot is stale')
            state = load_state(api, args.repo, args.head, args.pr, pol)
            state = human_directives(api, args.pr, state, pol)
            context, articles, redirects, snapshot = prepare(args.repo, args.base, args.head, pol, state)
            context.update(pr=args.pr, repository=api.repository, head_ref=pr['head']['ref'],
                           trusted=git(ROOT, 'rev-parse', 'HEAD').strip(), run=True,
                           write=mode == 'write' or mode == 'labelled' and any(l['name'] == pol['pilot_label'] for l in pr['labels']),
                           reason='PR increment prepared')
            if bot_only(args.repo, args.head, state, sender, bot):
                context.update(run=False, write=False, reason='Verified automation-only commit; ordinary CI still runs')
            elif is_bot:
                context.update(run=False, write=False, reason='Unverified shared-bot event; human rerun required')
            elif not context['seeds'] and not context['affected_pairs']:
                context.update(run=False, write=False, reason='No in-scope changes')
            save_bundle(args.out, context, articles, snapshot, state)
    write_json(Path(args.out) / 'context.json', context)
    if os.environ.get('GITHUB_OUTPUT'):
        with open(os.environ['GITHUB_OUTPUT'], 'a', encoding='utf-8') as stream:
            stream.write('run=' + str(context['run']).lower() + '\n')
            stream.write('write=' + str(context['write']).lower() + '\n')
    print(context['reason'])


def recompute(args):
    pol = policy()
    context = read_json(Path(args.input) / 'context.json')
    if (context['base'] != args.base or context['head'] != args.head
            or context['pr'] != args.pr or context['repository'] != pol['repository']):
        raise ValueError('Mismatched immutable context')
    state = read_json(Path(args.input) / 'state.json')
    actual, articles, redirects, snapshot = prepare(args.repo, args.base, args.head, pol, state)
    if any(actual[k] != context[k] for k in actual):
        raise ValueError('Inputs changed after preparation')
    plan = read_json(args.plan, pol['max_output_bytes'])
    output, new_state, notes = apply_plan(context, articles, redirects, snapshot, state, plan, pol)
    # Reapplying the same plan to exactly the generated result is idempotent.
    again = apply_plan(context, articles, redirects, {**snapshot, **output}, new_state, plan, pol)[0]
    if again:
        raise ValueError('Plan is not idempotent')
    return context, output, new_state, notes, snapshot, plan


def cmd_build(args):
    context, output, state, notes, snapshot, plan = recompute(args)
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    for path, raw in output.items():
        dest = out / 'files' / path
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_bytes(raw)
    patch_text = ''.join(''.join(difflib.unified_diff(
        snapshot[path].decode('utf-8').splitlines(keepends=True),
        raw.decode('utf-8').splitlines(keepends=True),
        fromfile='a/' + path, tofile='b/' + path)) for path, raw in sorted(output.items()))
    (out / 'changes.patch').write_bytes(patch_text.encode('utf-8'))
    write_json(out / 'result.json', {'context': context, 'state': state, 'notes': notes,
                                    'files': {p: digest(raw) for p, raw in output.items()},
                                    'summary': plan['summary'], 'validated': False})
    report = '# Related Articles plan {#related-articles-plan}\n\n' + plan['summary'] + '\n\n'
    for r in plan['relations']:
        report += (f"- **{r['action']}** `{r['a']}` ↔ `{r['b']}`\n"
                   f"  Evidence A: {r['evidence_a']}\n  Evidence B: {r['evidence_b']}\n"
                   f"  A→B: {r['benefit_a_to_b']}\n  B→A: {r['benefit_b_to_a']}\n"
                   f"  Applicability: {r['compatibility']}\n  Reason: {r['reason']}\n\n")
    report += '\n'.join('- ' + n for n in notes)
    (out / 'report.md').write_text(report, encoding='utf-8')
    if args.validate:
        validate_build(args.repo, context, snapshot, output, out)
        result = read_json(out / 'result.json')
        result['validated'] = True
        write_json(out / 'result.json', result)
    print(f'{len(output)} files; validation={args.validate}')


class Blocks(HTMLParser):
    def __init__(self):
        super().__init__()
        self.tags, self.stack, self.labels = [], [], []

    def handle_starttag(self, tag, attrs):
        if tag in {'hr', 'p', 'ul'}:
            self.tags.append(tag)
        if tag not in {'hr', 'br', 'img', 'meta', 'link', 'input'}:
            self.stack.append(tag)

    def handle_endtag(self, tag):
        if self.stack and self.stack[-1] == tag:
            self.stack.pop()

    def handle_data(self, data):
        if data.strip() == 'Related Articles:':
            if not self.stack or self.stack[-1] != 'p':
                raise ValueError('Related Articles must render as ordinary paragraph')
            self.labels.append(len(self.tags) - 1)


def validate_build(repo, context, snapshot, output, out, lang='en'):
    import yaml
    # No PR scripts, templates, dependencies, plugins or raw configuration run.
    # Build a fresh tree from trusted configuration and PR documentation blobs.
    config_path = f'docs/{lang}/mkdocs.yml'
    trusted_config = ROOT / config_path
    trusted_data = config_data(trusted_config.read_bytes())
    proposed_data = config_data(snapshot[config_path])
    for key in set(trusted_data) | set(proposed_data):
        if key not in {'nav', 'plugins'} and proposed_data.get(key) != trusted_data.get(key):
            raise ValueError('PR changes build configuration; trusted build cannot validate it')
    trusted_plugins = copy.deepcopy(trusted_data.get('plugins', []))
    proposed_plugins = copy.deepcopy(proposed_data.get('plugins', []))
    def without_redirects(plugins):
        return [p for p in plugins if not isinstance(p, dict) or 'redirects' not in p]
    if without_redirects(trusted_plugins) != without_redirects(proposed_plugins):
        raise ValueError('PR changes plugins; build deferred')
    with tempfile.TemporaryDirectory(prefix='related-build-') as directory:
        temp = Path(directory).resolve()
        # Give the revision-date plugin real commit history without checking
        # out files or executing PR filters. Subsequent writes are raw blobs.
        subprocess.run(['git', '-c', 'core.hooksPath=/dev/null', 'clone', '--shared', '--no-checkout',
                        str(Path(repo).resolve()), str(temp)], check=True, capture_output=True)
        git(temp, 'reset', '--mixed', context['head'])
        config_dir = temp / f'docs/{lang}'
        config_dir.mkdir(parents=True)
        # Trusted hooks are copied separately, never from the PR tree.
        for hook in trusted_data.get('hooks', []):
            hook_path = (trusted_config.parent / hook).resolve()
            if not hook_path.is_relative_to(ROOT) or not hook_path.is_file():
                raise ValueError('Untrusted build hook path')
            dest = (config_dir / hook).resolve()
            if not dest.is_relative_to(temp):
                raise ValueError('Hook escapes isolated build')
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_bytes(hook_path.read_bytes())
        # Copy trusted theme assets as git blobs, never symlinks from PR.
        trusted_sha = git(ROOT, 'rev-parse', 'HEAD').strip()
        all_docs = blobs(ROOT, tree(ROOT, trusted_sha))
        template_paths = {p for p in all_docs if '/overrides/' in p} | {p for p in snapshot if '/overrides/' in p}
        if any(snapshot.get(p) != all_docs.get(p) for p in template_paths):
            raise ValueError('PR template changes require separate validation')
        # Do not resurrect files the PR deleted by merging the old content tree.
        exported = {p: raw for p, raw in all_docs.items()
                    if '/docs/' not in p or p in snapshot}
        for path, raw in {**exported, **snapshot, **output}.items():
            # Only document/static files from PR; trusted templates remain trusted.
            destination = temp / path
            destination.parent.mkdir(parents=True, exist_ok=True)
            destination.write_bytes(raw)
        trusted_data['nav'] = proposed_data['nav']
        trusted_data['plugins'] = proposed_plugins
        trusted_data['site_dir'] = str(temp / 'site')
        (config_dir / 'mkdocs.yml').write_text(yaml.safe_dump(trusted_data, allow_unicode=True), encoding='utf-8')
        subprocess.run([sys.executable, '-I', '-m', 'mkdocs', 'build', '--strict', '-f', str(config_dir / 'mkdocs.yml')],
                       cwd=temp, env=validation_environment(), check=True)
        for path, raw in output.items():
            relative = path[len(policy()['docs_root']) + 1:]
            rendered_path = temp / 'site' / relative[:-3] / 'index.html'
            html = rendered_path.read_text(encoding='utf-8')
            parser = Blocks()
            parser.feed(html)
            if split_article(raw)[1]:
                if len(parser.labels) != 1:
                    raise ValueError('Related Articles rendering missing or duplicated')
                index = parser.labels[0]
                if index == 0 or parser.tags[index - 1:index + 2] != ['hr', 'p', 'ul']:
                    raise ValueError('Related Articles rendered sequence is invalid')
        # Run trusted anchor checking against exported candidate docs.
        import anchors
        previous = anchors.REPO_ROOT, anchors.DOCS_ROOT
        try:
            anchors.REPO_ROOT, anchors.DOCS_ROOT = temp, temp / 'docs'
            report = anchors.Report()
            pages = anchors.load_lang(lang)
            english = pages if lang == 'en' else anchors.load_lang('en')
            anchors.check_lang(lang, pages, english, report)
            if report.errors and (lang == 'en' or output):
                raise ValueError('Anchor checks failed: ' + '\n'.join(report.errors[:20]))
            if any(c['status'] in {'A', 'D', 'R'} or c['new'] == policy()['config']
                   for c in context.get('changed', [])):
                import i18n_check
                previous_i18n = i18n_check.DOCS_ROOT, i18n_check.ALLOWLIST_PATH
                try:
                    i18n_check.DOCS_ROOT = temp / 'docs'
                    i18n_check.ALLOWLIST_PATH = ROOT / 'scripts/i18n_allowlist.yml'
                    if i18n_check.main(['--lang', 'en']):
                        raise ValueError('English structure/redirect checks failed')
                finally:
                    i18n_check.DOCS_ROOT, i18n_check.ALLOWLIST_PATH = previous_i18n
        finally:
            anchors.REPO_ROOT, anchors.DOCS_ROOT = previous
    validate_live_links(context, output, snapshot, out)
    (out / 'validation.txt').write_text('Strict trusted-config build, rendered blocks, anchors, patch boundaries, idempotency and online target checks passed (new pages await deployment).\n', encoding='utf-8')


def validate_live_links(context, output, snapshot, out):
    """Only the fixed public Router origin; no credentials or arbitrary hosts."""
    from concurrent.futures import ThreadPoolExecutor
    pol = policy()
    new_pages = {c['new'] for c in context.get('changed', []) if c['status'] == 'A'}
    targets = set()
    for path, raw in output.items():
        old_entries = split_article(snapshot[path])[1]
        for entry in split_article(raw)[1]:
            other = target(path, entry['href'], pol)
            if entry not in old_entries and other and other.startswith(pol['docs_root'] + '/'):
                targets.add(other)

    class RouterRedirect(urllib.request.HTTPRedirectHandler):
        def redirect_request(self, req, fp, code, msg, headers, newurl):
            if not newurl.startswith(pol['site_url']):
                raise ValueError('Article redirect leaves Router site')
            return super().redirect_request(req, fp, code, msg, headers, newurl)

    def check(path):
        relative = path[len(pol['docs_root']) + 1:]
        if path in new_pages:
            return {'path': path, 'status': 'new article: local build passed; online deployment pending'}
        if not relative.endswith('.md'):
            raise ValueError('Unexpected article suffix')
        url = pol['site_url'] + quote(relative[:-3], safe='/.-_') + '/'
        request = urllib.request.Request(url, headers={'User-Agent': 'docs4.x-related-articles'})
        opener = urllib.request.build_opener(RouterRedirect())
        with opener.open(request, timeout=20) as response:
            if response.status != 200 or 'text/html' not in response.headers.get('Content-Type', ''):
                raise ValueError('Article did not return HTML: ' + path)
            sample = response.read(8192).decode('utf-8', errors='replace')
            if '<html' not in sample.lower():
                raise ValueError('Article returned unexpected content: ' + path)
            return {'path': path, 'url': url, 'final_url': response.url, 'status': 200}
    with ThreadPoolExecutor(max_workers=6) as pool:
        results = list(pool.map(check, sorted(targets)))
    write_json(Path(out) / 'online-links.json', results)


def publication_inputs(args):
    pol, api = policy(), api_client()
    context, output, state, notes, snapshot, plan = recompute(args)
    manifest = read_json(Path(args.out) / 'result.json')
    if (not manifest['validated'] or manifest['files'] != {p: digest(raw) for p, raw in output.items()}
            or manifest['context'] != context):
        raise ValueError('Missing or mismatched independent validation')
    # Reload provenance from GitHub rather than accepting an artifact's state.
    actual_state = load_state(api, args.repo, args.head, args.pr, pol)
    actual_state = human_directives(api, args.pr, actual_state, pol)
    if actual_state != read_json(Path(args.input) / 'state.json'):
        raise ValueError('Provenance changed before publish')
    pr = api.request('GET', f'pulls/{args.pr}')
    if not eligible(pr, api.repository, pol) or pr['head']['sha'] != args.head or pr['base']['sha'] != args.base:
        raise ValueError('PR changed before publish')
    mode = os.environ.get('RELATED_ARTICLES_MODE', 'report') or 'report'
    if mode == 'off':
        raise ValueError('Publishing disabled')
    write = mode == 'write' or mode == 'labelled' and any(l['name'] == pol['pilot_label'] for l in pr['labels'])
    actor = os.environ.get('GITHUB_TRIGGERING_ACTOR') or os.environ['GITHUB_ACTOR']
    if not permission(api, actor):
        raise ValueError('Publisher trigger no longer has write permission')
    return pol, api, context, output, state, pr, mode, write


def cmd_publish(args):
    """Stage Git objects; upload immutable provenance BEFORE changing a ref."""
    pol, api, context, output, state, pr, mode, write = publication_inputs(args)
    new_head = args.head
    if output and write:
        # Git objects API avoids executing hooks/filters, git credentials and
        # shell interpolation. Normal non-force ref update rejects races.
        commit = api.request('GET', 'git/commits/' + args.head)
        entries = []
        for path, raw in sorted(output.items()):
            blob = api.request('POST', 'git/blobs', {'content': base64.b64encode(raw).decode(), 'encoding': 'base64'})
            entries.append({'path': path, 'mode': '100644', 'type': 'blob', 'sha': blob['sha']})
        new_tree = api.request('POST', 'git/trees', {'base_tree': commit['tree']['sha'], 'tree': entries})
        created = api.request('POST', 'git/commits', {'message': 'docs: maintain reciprocal related articles',
                           'tree': new_tree['sha'], 'parents': [args.head],
                           'author': {'name': BOT, 'email': '41898282+github-actions[bot]@users.noreply.github.com'}})
        new_head = created['sha']
    if not write:
        # A report is not proof the suggested entries were actually installed.
        original_state = read_json(Path(args.input) / 'state.json')
        state['managed'] = {k: v for k, v in original_state['managed'].items()
                            if k not in state['blocked']}
        state['files'] = {}
    state.update(input_head=args.head, output_head=new_head)
    encode_state(state, pol['max_state_bytes'])
    source = os.environ['GITHUB_SHA']
    if context['trusted'] != source or os.environ['GITHUB_EVENT_NAME'] != 'pull_request_target':
        raise ValueError('Publisher must use the trusted target workflow source')
    record = {'schema': 2, 'repository': api.repository, 'pr': args.pr,
              'workflow': pol['workflow_path'], 'trusted': source,
              'run_id': int(os.environ['GITHUB_RUN_ID']),
              'run_attempt': int(os.environ['GITHUB_RUN_ATTEMPT']), 'state': state}
    write_json(Path(args.out) / 'provenance' / 'provenance.json', record)
    write_json(Path(args.out) / 'publication.json', {'head': new_head, 'write': write})
    print('Publication prepared; no branch updated. Upload provenance before finalize.')


def verify_commit(api, before, after, output):
    """The staged remote commit must contain exactly the recomputed patch."""
    if before == after:
        if output:
            raise ValueError('Expected patch commit')
        return
    commit = api.request('GET', 'git/commits/' + after)
    if [parent['sha'] for parent in commit['parents']] != [before]:
        raise ValueError('Unexpected staged commit parents')
    original = api.request('GET', 'git/commits/' + before)
    def leaves(sha):
        listing = api.request('GET', f'git/trees/{sha}?recursive=1')
        if listing.get('truncated'):
            raise ValueError('Cannot verify truncated commit tree')
        return {e['path']: (e['mode'], e['type'], e['sha']) for e in listing['tree'] if e['type'] != 'tree'}
    expected = leaves(original['tree']['sha'])
    for path, raw in output.items():
        blob_sha = hashlib.sha1(f'blob {len(raw)}\0'.encode() + raw).hexdigest()
        expected[path] = ('100644', 'blob', blob_sha)
    if leaves(commit['tree']['sha']) != expected:
        raise ValueError('Staged commit contains unexpected file changes')


def cmd_finalize(args):
    pol, api, context, output, state, pr, mode, write = publication_inputs(args)
    staged = read_json(Path(args.out) / 'publication.json')
    new_head = staged['head']
    if not SHA.fullmatch(new_head) or staged['write'] != write:
        raise ValueError('Publication mode changed')
    record = verify_provenance(api, args.repo, args.pr, int(os.environ['GITHUB_RUN_ID']),
                               int(os.environ['GITHUB_RUN_ATTEMPT']), args.artifact_id, pol)
    local_record = read_json(Path(args.out) / 'provenance/provenance.json')
    expected_state = copy.deepcopy(state)
    if not write:
        original_state = read_json(Path(args.input) / 'state.json')
        expected_state['managed'] = {k: v for k, v in original_state['managed'].items() if k not in state['blocked']}
        expected_state['files'] = {}
    expected_state.update(input_head=args.head, output_head=new_head)
    if record != local_record or record['state'] != expected_state:
        raise ValueError('Uploaded provenance does not match independently computed state')
    if new_head != args.head:
        if not write or not output:
            raise ValueError('Unexpected write commit')
        verify_commit(api, args.head, new_head, output)
    elif write and output:
        raise ValueError('Expected changed head')
    state_text = encode_state(record['state'], pol['max_state_bytes'])
    report = (Path(args.out) / 'report.md').read_text(encoding='utf-8')
    # Complete provenance is required, even when human-readable evidence is long.
    report = report.replace(STATE_MARKER, '&lt;!-- related-articles-state:')
    report = report[:max(0, 62000 - len(state_text))] + '\n\n' + state_text
    check = api.request('POST', 'check-runs', {
        'name': pol['check_name'], 'head_sha': new_head, 'status': 'completed',
        'external_id': f"related-articles-v2:{record['run_id']}:{record['run_attempt']}:{args.artifact_id}",
        'details_url': f"https://github.com/{api.repository}/actions/runs/{record['run_id']}/attempts/{record['run_attempt']}",
        'conclusion': 'success' if write else 'neutral',
        'output': {'title': 'Validated PR update' if write else 'Report only; no branch update',
                   'summary': f'Input {args.head}; output {new_head}; {len(output)} planned files. Explicit final-SHA checks and read-only review follow this publication.',
                   'text': report}})
    if new_head != args.head:
        # Recheck immediately before mutating the branch; force=false is the
        # final race guard. Record exists first so the resulting event dedupes.
        latest = api.request('GET', f'pulls/{args.pr}')
        if (not eligible(latest, api.repository, pol) or latest['head']['sha'] != args.head
                or latest['base']['sha'] != args.base
                or mode == 'labelled' and not any(l['name'] == pol['pilot_label'] for l in latest['labels'])):
            raise ValueError('Branch changed during publish; no ref updated')
        ref = 'heads/' + quote(pr['head']['ref'], safe='')
        api.request('PATCH', 'git/refs/' + ref, {'sha': new_head, 'force': False})
        verified = api.request('GET', f'pulls/{args.pr}')
        if verified['head']['sha'] != new_head:
            raise ValueError('Remote head changed after publish; inspect check and do not blindly retry')
    print(f"{pr['html_url']} commit={new_head} check={check['html_url']} write={write}")
    if os.environ.get('GITHUB_OUTPUT'):
        with open(os.environ['GITHUB_OUTPUT'], 'a', encoding='utf-8') as stream:
            stream.write(f'head={new_head}\nchanged={str(new_head != args.head).lower()}\n')


def cmd_final_checks(args):
    """Explicit checks on the exact published SHA, using only trusted scripts."""
    pol, api = policy(), api_client()
    pr = api.request('GET', f'pulls/{args.pr}')
    if not eligible(pr, api.repository, pol) or pr['head']['sha'] != args.head:
        raise ValueError('Final checks are stale')
    if git(args.repo, 'rev-parse', 'HEAD').strip() != args.head:
        raise ValueError('Wrong final-check snapshot')
    _, changed = changes(args.repo, args.base, args.head)
    snapshot = blobs(args.repo, tree(args.repo, args.head))
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    results = {}
    # Export docs as blobs; copy scripts/word lists from the trusted checkout.
    # The PR's Python/configuration code is never executed with this token.
    with tempfile.TemporaryDirectory(prefix='related-final-check-') as directory:
        temp = Path(directory).resolve()
        subprocess.run(['git', '-c', 'core.hooksPath=/dev/null', 'clone', '--shared', '--no-checkout',
                        str(Path(args.repo).resolve()), str(temp)], check=True, capture_output=True)
        git(temp, 'reset', '--mixed', args.head)
        for path, raw in snapshot.items():
            destination = temp / path
            destination.parent.mkdir(parents=True, exist_ok=True)
            destination.write_bytes(raw)
        import shutil
        shutil.copytree(ROOT / 'scripts', temp / 'scripts', ignore=shutil.ignore_patterns('__pycache__'))
        commands = {
            'structure': [sys.executable, '-I', str(temp / 'scripts/precommit.py'), '--base', args.base],
            'content': [sys.executable, '-I', str(temp / 'scripts/pr_check.py'), '--base', args.base],
        }
        # Children need no credentials; prevent incidental credential access.
        environment = validation_environment()
        for name in ('structure', 'build', 'content'):
            check = api.request('POST', 'check-runs', {'name': name, 'head_sha': args.head,
                                'status': 'in_progress', 'output': {'title': 'Checking published SHA',
                                'summary': f'Trusted explicit validation of {args.head}.'}})
            try:
                if name == 'build':
                    languages = {p.split('/')[1] for c in changed for p in (c['old'], c['new'])
                                 if p and p.startswith('docs/') and len(p.split('/')) > 2}
                    languages = {lang for lang in languages if f'docs/{lang}/mkdocs.yml' in snapshot} or {'en'}
                    for lang in sorted(languages):
                        validate_build(args.repo, {'head': args.head, 'changed': changed}, snapshot, {}, out, lang=lang)
                    detail, success = 'Strict trusted-config builds passed.', True
                else:
                    process = subprocess.run(commands[name], cwd=temp, env=environment,
                                             capture_output=True, text=True, encoding='utf-8')
                    detail, success = process.stdout + process.stderr, process.returncode == 0
                (out / (name + '.txt')).write_text(detail, encoding='utf-8')
            except Exception as error:
                detail, success = f'{type(error).__name__}: {error}', False
                (out / (name + '.txt')).write_text(detail, encoding='utf-8')
            api.request('PATCH', f"check-runs/{check['id']}", {'status': 'completed',
                        'conclusion': 'success' if success else 'failure', 'output': {
                        'title': f'Published SHA {name}: {"passed" if success else "failed"}',
                        'summary': f'Checked exact commit {args.head}; grammar is report-only and skipped without LanguageTool.',
                        'text': detail[-60000:]}})
            results[name] = success
    write_json(out / 'checks.json', {'head': args.head, 'results': results})
    if not all(results.values()):
        raise ValueError('Final SHA checks failed; see per-check logs')


def cmd_report_comment(args):
    """Upsert one advisory PR conversation comment, never apply its patch."""
    import html
    pol, api = policy(), api_client()
    context_path = Path(args.input) / 'trusted/.related-run/context.json'
    context = read_json(context_path)
    if (context.get('repository') != api.repository or context.get('pr') != args.pr
            or context.get('head') != args.head or context.get('base') != args.base):
        raise ValueError('Report context does not match this PR run')
    if not context.get('run'):
        return
    publication = Path(args.out) / 'publication.json'
    final_head = args.head
    written = False
    if args.publish_result == 'success' and publication.is_file():
        value = read_json(publication)
        final_head = value['head']
        if not SHA.fullmatch(final_head):
            raise ValueError('Invalid published report SHA')
        written = value['write'] and final_head != args.head

    def current():
        pr = api.request('GET', f'pulls/{args.pr}')
        return (eligible(pr, api.repository, pol) and pr['head']['sha'] == final_head
                and pr['base']['sha'] == args.base)

    if not current():
        print('Report is stale; leaving the current PR comment unchanged.')
        return
    run_url = (f'https://github.com/{api.repository}/actions/runs/{int(os.environ["GITHUB_RUN_ID"])}'
               f'/attempts/{int(os.environ["GITHUB_RUN_ATTEMPT"])}')
    result_path = Path(args.out) / 'result.json'
    validated = False
    if result_path.is_file():
        result = read_json(result_path)
        if result.get('context') != context:
            raise ValueError('Report result belongs to a different snapshot')
        validated = bool(result.get('validated')) and args.validation_result == 'success'
    if not validated:
        status = '分析或验证未完成；以下内容仅供排查，不能视为通过验证的修改建议。'
    elif written:
        status = '关联修改已提交到原 PR 分支，仍需审核；最终版本检查和只读审查请查看本次运行。'
    else:
        status = ('仅报告：未修改 PR 分支。本评论供审核参考。维护人员需审核并应用 '
                  '`related-result` 中的 `changes.patch`（包含双方修改）或手动修改，提交后再合并 PR。'
                  '本评论不是可直接点击接受的代码建议；只合并 PR 不会应用报告中的补丁。')
    report_path = Path(args.out) / 'report.md'
    if report_path.is_file():
        raw = report_path.read_text(encoding='utf-8')
        if len(raw) > 2_000_000:
            raise ValueError('Report text exceeds limit')
        # Report text/quotes are data; do not render embedded HTML or ping users.
        report = html.escape(raw, quote=False).replace('@', '&#64;')
    else:
        report = '未生成关联报告。请查看运行日志，确认模型分析或验证失败原因。'
    body = (f'{COMMENT_MARKER}\n## Related Articles 报告\n\n{status}\n\n'
            f'分析提交：`{args.head}`；当前报告提交：`{final_head}`。\n\n'
            f'[查看工作流摘要、检查结果及下载 artifacts]({run_url})。'
            ' `related-result` 包含报告、补丁和验证记录；'
            '无变更时不会创建关联条目。\n\n'
            '<details><summary>关联证据与双向用途</summary>\n\n')
    tail = '\n\n</details>\n\n后续运行会更新本条机器人报告，保留原 PR 描述和人工评论。'
    limit = 60000 - len(body) - len(tail)
    if len(report) > limit:
        report = report[:limit - 90] + '\n\n（报告过长，已截断；完整证据见本次运行的 related-result artifact。）'
    body += report + tail
    comments = api.paged(f'issues/{args.pr}/comments')
    existing = next((c for c in comments if c.get('user', {}).get('login') == BOT
                     and c['user'].get('type') == 'Bot'
                     and (c.get('body') or '').startswith(COMMENT_MARKER + '\n')), None)
    if not current():
        print('PR changed while preparing its report; no comment updated.')
        return
    if existing:
        if existing['body'] != body:
            api.request('PATCH', f"issues/comments/{int(existing['id'])}", {'body': body})
    else:
        api.request('POST', f'issues/{args.pr}/comments', {'body': body})
    print('PR advisory report comment updated; no document changes applied.')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest='command', required=True)
    comment = sub.add_parser('report_comment')
    for field in ('base', 'head', 'input', 'out', 'validation-result', 'publish-result'):
        comment.add_argument('--' + field, required=True)
    comment.add_argument('--pr', required=True, type=int)
    comment.set_defaults(func=cmd_report_comment)
    for name in ('prepare', 'build', 'publish', 'finalize', 'final_checks'):
        p = sub.add_parser(name)
        for field in ('repo', 'base', 'head', 'out'):
            p.add_argument('--' + field, required=True)
        p.add_argument('--pr', required=True, type=int)
        if name == 'prepare':
            p.add_argument('--event', required=True)
        elif name != 'final_checks':
            p.add_argument('--input', required=True)
            p.add_argument('--plan', required=True)
        if name == 'build':
            p.add_argument('--validate', action='store_true')
        if name == 'finalize':
            p.add_argument('--artifact-id', required=True, type=int)
        p.set_defaults(func=globals()['cmd_' + name])
    args = parser.parse_args()
    args.func(args)


if __name__ == '__main__':
    main()
