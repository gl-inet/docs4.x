"""Exercise known failed-sync outputs with real page/cache checks, offline.

These fixtures validate acceptance/rejection of edits, not the model's ability
to produce them. No model call, repository translation, or live workflow runs.
"""
from contextlib import redirect_stdout
import io
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import anchors
import i18n_check as i18n
import translation_delta as delta


class TranslationExecutionRegressions(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        previous = Path.cwd()
        self.root = Path(directory.name).resolve()
        os.chdir(self.root)
        self.addCleanup(os.chdir, previous)
        self.git('init', '-q')
        for key, value in (
            ('user.name', 'Translation Test'), ('user.email', 'test@example.invalid'),
            ('core.autocrlf', 'false'), ('core.hooksPath', '.disabled-hooks'),
            ('commit.gpgsign', 'false'),
        ):
            self.git('config', key, value)
        for lang in ('en', 'de'):
            self.put(f'docs/{lang}/mkdocs.yml', 'plugins: []\n')
        self.put(delta.CACHE_FILE, '{}\n')
        self.commit()
        for module, name, value in (
            (anchors, 'REPO_ROOT', self.root),
            (anchors, 'DOCS_ROOT', self.root / 'docs'),
            (i18n, 'REPO_ROOT', self.root),
            (i18n, 'DOCS_ROOT', self.root / 'docs'),
            (i18n, 'ALLOWLIST_PATH', self.root / 'scripts/i18n_allowlist.yml'),
        ):
            context = patch.object(module, name, value)
            context.start()
            self.addCleanup(context.stop)

    def git(self, *args):
        return subprocess.check_output(['git', *args], stderr=subprocess.STDOUT)

    def put(self, path, text):
        destination = Path(path)
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_text(text, encoding='utf-8', newline='\n')

    def commit(self):
        self.git('add', '.')
        self.git('commit', '-qm', 'fixture')

    def paths(self, rel):
        return f'docs/en/docs/{rel}', f'docs/de/docs/{rel}'

    def mark(self, source):
        output = io.StringIO()
        with redirect_stdout(output):
            result = delta.cmd_mark([source, '--lang', 'de', '--model', 'test'])
        return result, output.getvalue()

    def baseline(self, source, target, english, german):
        self.put(source, english)
        self.commit()
        self.put(target, german)
        code, output = self.mark(source)
        self.assertEqual(0, code, output)
        self.commit()

    def test_mesh_noop_and_duplicate_blocks_are_rejected_then_targeted_move_passes(self):
        source, target = self.paths('interface_guide/mesh.md')
        old = ('# Mesh {#mesh}\n\n## Supported Models {#supported-models}\n\n'
               '??? "Supported Models"\n    - GL-BE9300 (Flint 3)\n\n'
               '??? "Unsupported Models"\n    - GL-MT6000 (Fortify)\n'
               '    - GL-MG1300 (Mango 2)\n')
        german = old.replace('Supported Models', 'Unterstützte Modelle').replace(
            'Unsupported Models', 'Nicht unterstützte Modelle')
        self.baseline(source, target, old, german)
        new = old.replace('    - GL-MT6000 (Fortify)\n', '').replace(
            '??? "Supported Models"\n',
            '??? "Supported Models"\n    - GL-MT6000 (Fortify)\n')
        self.put(source, new)
        self.commit()
        cache_before = Path(delta.CACHE_FILE).read_bytes()
        # The failed run searched English labels in localized files: a silent no-op.
        noop = german.replace('??? "Supported Models"\n',
                              '??? "Supported Models"\n    - GL-MT6000 (Fortify)\n')
        self.assertEqual(german, noop)
        self.put(target, noop)
        code, output = self.mark(source)
        self.assertEqual(1, code, output)
        self.assertIn('English changed', output)
        self.assertEqual(cache_before, Path(delta.CACHE_FILE).read_bytes())
        # Deleting conflict markers and keeping both sides duplicates the blocks.
        duplicate = german + '\n' + new.split('\n\n', 2)[2]
        self.put(target, duplicate)
        code, output = self.mark(source)
        self.assertEqual(1, code, output)
        self.assertIn('[admonitions]', output)
        self.assertEqual(cache_before, Path(delta.CACHE_FILE).read_bytes())
        # Apply the move to the actual localized section, retaining its wording.
        updated = german.replace('    - GL-MT6000 (Fortify)\n', '').replace(
            '??? "Unterstützte Modelle"\n',
            '??? "Unterstützte Modelle"\n    - GL-MT6000 (Fortify)\n')
        self.put(target, updated)
        self.assertEqual([], i18n.check_page('de', 'interface_guide/mesh.md', base='HEAD'))
        code, output = self.mark(source)
        self.assertEqual(0, code, output)
        self.assertIn('marked 1, failed 0', output)
        self.assertEqual(1, updated.count('GL-MT6000 (Fortify)'))
        self.assertIn('??? "Unterstützte Modelle"', updated)
        self.assertNotIn('??? "Supported Models"', updated)

    def test_luci_title_ids_require_sync_and_mark_does_not_write_git_index(self):
        source, target = self.paths('tutorials/access_luci.md')
        old = ('# Access LuCI {#access-luci}\n\n'
               '## Steps to access LuCI {#steps-to-access-luci}\n\n'
               'Connect the router to the network.\n')
        german = ('# LuCI öffnen {#access-luci}\n\n'
                  '## Schritte zum Öffnen von LuCI {#steps-to-access-luci}\n\n'
                  'Verbinden Sie den Router mit dem Netzwerk.\n')
        self.baseline(source, target, old, german)
        self.put(source, old.replace('Steps to access LuCI {#steps-to-access-luci}',
                                     'Access steps {#access-steps}'))
        self.commit()
        code, output = self.mark(source)
        self.assertEqual(1, code, output)
        self.assertIn('[missing-section]', output)
        self.assertIn('[extra-section]', output)
        self.put(target, german.replace('Schritte zum Öffnen von LuCI {#steps-to-access-luci}',
                                       'Zugriffsschritte {#access-steps}'))
        # An occupied index lock rejects Git writers even on Windows. Mark must
        # still pass the real validators and update only the working-tree cache.
        index_before = Path('.git/index').read_bytes()
        lock = Path('.git/index.lock')
        lock.write_bytes(b'occupied by regression fixture\n')
        self.addCleanup(lock.unlink, missing_ok=True)
        with patch.dict(os.environ, {'GIT_OPTIONAL_LOCKS': '0'}):
            code, output = self.mark(source)
        self.assertEqual(0, code, output)
        self.assertIn('marked 1, failed 0', output)
        self.assertEqual(index_before, Path('.git/index').read_bytes())
        self.assertEqual(b'occupied by regression fixture\n', lock.read_bytes())
        self.assertIn('Zugriffsschritte {#access-steps}',
                      Path(target).read_text(encoding='utf-8'))

    def test_rename_and_configuration_use_file_checks_not_deleted_page_checks(self):
        old_source, old_target = self.paths('old.md')
        new_source, new_target = self.paths('new.md')
        english = '# Setup {#setup}\n\nConnect the router to the network.\n'
        german = '# Einrichtung {#setup}\n\nVerbinden Sie den Router mit dem Netzwerk.\n'
        self.put(old_source, english)
        self.put(old_target, german)
        self.commit()
        Path(old_source).unlink()
        self.put(new_source, english)
        config = ('plugins:\n  - redirects:\n      redirect_maps:\n'
                  '        old.md: new.md#setup\n')
        self.put('docs/en/mkdocs.yml', config)
        self.commit()
        checks = {issue.check for issue in i18n.check_language_files('de')}
        self.assertTrue({'orphan', 'missing-page', 'redirect-mismatch'} <= checks)
        Path(old_target).unlink()
        self.put(new_target, german)
        self.put('docs/de/mkdocs.yml', config)
        self.assertEqual([], i18n.check_language_files('de'))
        self.assertEqual([], i18n.check_page('de', 'new.md', base='HEAD'))
        self.assertEqual(0, self.mark(new_source)[0])
        code, output = self.mark('docs/en/mkdocs.yml')
        self.assertEqual(0, code, output)
        # Deleted paths are not valid mark inputs even after a correct rename.
        with self.assertRaises(SystemExit):
            delta.source_arg(old_source)
        self.assertFalse(Path(old_target).exists())

    def test_new_english_placeholder_cannot_be_marked_but_translation_can(self):
        source, target = self.paths('user_guide/new-router/index.md')
        english = ('# Router User Guide {#router-user-guide}\n\n'
                   '## Setup {#setup}\n\n'
                   'Connect the router to the network and enter the password.\n')
        self.put(source, english)
        self.commit()
        self.assertIn('missing-page', {
            issue.check for issue in i18n.check_page('de', 'user_guide/new-router/index.md')})
        self.put(target, english)
        cache_before = Path(delta.CACHE_FILE).read_bytes()
        code, output = self.mark(source)
        self.assertEqual(1, code, output)
        self.assertIn('[english-text]', output)
        self.assertEqual(cache_before, Path(delta.CACHE_FILE).read_bytes())
        german = ('# Router-Handbuch {#router-user-guide}\n\n'
                  '## Einrichtung {#setup}\n\n'
                  'Verbinden Sie den Router mit dem Netzwerk und geben Sie das Passwort ein.\n')
        self.put(target, german)
        code, output = self.mark(source)
        self.assertEqual(0, code, output)
        self.assertIn('marked 1, failed 0', output)
        record = delta.read_json(Path(delta.CACHE_FILE))[source]['targets']['de']
        self.assertEqual(delta.target_hash(Path(target)), record['target_hash'])
        self.assertEqual(self.git('rev-parse', 'HEAD:' + source).decode().strip(),
                         record['source_blob'])
        self.assertEqual(german, Path(target).read_text(encoding='utf-8'))


if __name__ == '__main__':
    unittest.main()
