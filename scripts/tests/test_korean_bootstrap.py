"""Active Korean language selection and snapshot-authoritative validation."""
import io
import json
import os
from contextlib import redirect_stdout
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import anchors
import doc_languages as languages
import i18n_check as i18n
import precommit
import translation_delta as delta
import translation_guard as guard


ACTIVE = ("de", "es", "fr", "it", "ja", "nl", "pl", "sv", "uk", "ko")


class KoreanBootstrapTests(unittest.TestCase):
    source = "docs/en/docs/page.md"
    target = "docs/ko/docs/page.md"
    english = "# Setup {#setup}\n\nConnect the router.\n"
    korean = "# 설정 {#setup}\n\n라우터를 연결하세요.\n"

    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        old = Path.cwd()
        self.root = Path(temp.name).resolve()
        os.chdir(self.root)
        self.addCleanup(os.chdir, old)
        self.git("init", "-q")
        for key, value in (("core.autocrlf", "false"), ("core.hooksPath", ".disabled-hooks"),
                           ("user.name", "Korean Test"), ("user.email", "test@example.invalid"),
                           ("commit.gpgsign", "false")):
            self.git("config", key, value)
        self.put(self.source, self.english)
        for lang in ("en", "ko"):
            self.put(f"docs/{lang}/mkdocs.yml", "plugins: []\n")
        self.put(delta.CACHE_FILE, "{}\n")
        self.commit()
        for module, name, value in (
            (anchors, "REPO_ROOT", self.root), (anchors, "DOCS_ROOT", self.root / "docs"),
            (i18n, "DOCS_ROOT", self.root / "docs"),
            (i18n, "ALLOWLIST_PATH", self.root / "scripts/i18n_allowlist.yml"),
        ):
            p = patch.object(module, name, value)
            p.start()
            self.addCleanup(p.stop)

    def git(self, *args):
        return subprocess.check_output(["git", *args], stderr=subprocess.STDOUT).decode("utf-8")

    def put(self, path, text):
        path = Path(path)
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")

    def commit(self):
        self.git("add", ".")
        self.git("commit", "-qm", "fixture")
        return self.git("rev-parse", "HEAD").strip()

    def capture(self, fn, args):
        out = io.StringIO()
        with redirect_stdout(out):
            result = fn(args)
        return result, out.getvalue()

    def mark(self):
        return self.capture(delta.cmd_mark, [self.source, "--lang", "ko", "--model", "test"])

    def test_defaults_include_active_korean(self):
        self.assertEqual(ACTIVE, delta.DEFAULT_LANGS)
        self.assertEqual(("en", *ACTIVE), anchors.LANGS)
        self.assertEqual(("en", *ACTIVE), languages.SUPPORTED_LANGS)
        self.assertEqual(ACTIVE, languages.ACTIVE_TRANSLATION_LANGS)
        self.assertEqual(ACTIVE, languages.SUPPORTED_TRANSLATION_LANGS)
        # Invalid Korean content must participate in implicit checks.
        self.put(self.target, "# Broken Korean without an ID\n")
        with patch.object(anchors, "cmd_check", return_value=0) as check:
            self.capture(anchors.main, ["check"])
            self.assertEqual(list(anchors.LANGS), check.call_args.args[0].lang)
        with patch.object(i18n, "check_files") as check:
            self.capture(i18n.main, [])
            self.assertEqual(list(anchors.LANGS), [c.args[0] for c in check.call_args_list])
        code, output = self.capture(delta.cmd_report, ["--json"])
        self.assertEqual(0, code)
        self.assertIn('"ko"', output)
        self.capture(delta.cmd_mark, [self.source, "--lang", "all"])
        self.assertEqual({}, json.loads(Path(delta.CACHE_FILE).read_text()))
        self.assertEqual(ACTIVE, guard.LANGS)
        self.assertTrue(guard.allowed_path(self.target))
        for forbidden in ("docs/en/docs/page.md", "docs/xx/docs/page.md",
                          "docs/ko/site/index.html", "docs/ko/../en/page.md",
                          "scripts/doc_languages.py"):
            self.assertFalse(guard.allowed_path(forbidden), forbidden)
        self.assertFalse(guard.allowed_path("docs/ko/docs/downloads/index.md"))

    def test_explicit_anchor_add_check_and_i18n_accept_korean(self):
        self.put(self.target, self.korean.replace(" {#setup}", ""))
        self.assertEqual(1, self.capture(anchors.main, ["check", "--lang", "ko"])[0])
        self.assertEqual(0, self.capture(anchors.main, ["add", "--lang", "ko"])[0])
        self.assertIn("{#setup}", Path(self.target).read_text(encoding="utf-8"))
        self.assertEqual(0, self.capture(anchors.main, ["check", "--lang", "ko"])[0])
        # Scoped checks allow a reviewed pilot without declaring full coverage.
        self.assertEqual(0, self.capture(i18n.main, ["page.md", "--lang", "ko"])[0])
        code, output = self.capture(i18n.main, ["typo.md", "--lang", "ko"])
        self.assertEqual(1, code)
        self.assertIn("orphan", output)
        self.put("docs/en/docs/missing.md", "# Missing {#missing}\n")
        code, output = self.capture(i18n.main, ["missing.md", "--lang", "ko"])
        self.assertEqual(1, code)
        self.assertIn("missing-page", output)
        code, output = self.capture(i18n.main, ["--lang", "ko"])
        self.assertEqual(1, code)
        self.assertIn("missing-page", output)

    def test_korean_url_normalization_and_text_rules(self):
        self.assertEqual(i18n.normalize_url("https://static.example/docs/en/image.png"),
                         i18n.normalize_url("https://static.example/docs/ko/image.png"))
        self.put(self.target, self.korean + "\nVPN 클라이언트의 IP 주소를 입력하세요.\n漢字\n")
        page = anchors.load_page("ko", self.root / self.target)
        issues = []
        i18n.check_text("ko", page, issues)
        self.assertEqual([], issues)
        self.put(self.target, self.korean + "\nこれはテストです\nПривет\nThis is the router and you can connect.\n")
        issues = []
        i18n.check_text("ko", anchors.load_page("ko", self.root / self.target), issues)
        self.assertIn("english-text", {x.check for x in issues})
        self.assertEqual(2, sum(x.check == "foreign-script" for x in issues))

    def test_mark_diff_and_staged_cache_use_real_korean_hashes(self):
        # Active-language structure checks require complete page coverage. Keep
        # the unrelated page in the baseline; only page.md and its cache record
        # are submitted, preserving the incremental cache/snapshot regression.
        self.put("docs/en/docs/later.md", "# Later {#later}\n")
        self.put("docs/ko/docs/later.md", "# 나중에 {#later}\n")
        self.commit()
        self.put(self.target, self.korean)
        self.git("add", self.target)
        self.assertTrue(precommit.cache_errors(precommit.staged_files()))
        code, output = self.mark()
        self.assertEqual(0, code, output)
        record = json.loads(Path(delta.CACHE_FILE).read_text())[self.source]["targets"]["ko"]
        self.assertEqual(delta.target_hash(Path(self.target)), record["target_hash"])
        self.assertIn(record["source_hash"], delta.source_hashes(Path(self.source), Path(self.source).read_bytes()))
        self.git("add", delta.CACHE_FILE)
        self.assertEqual([], precommit.cache_errors(precommit.staged_files()))
        code, output = self.capture(precommit.main, [])
        self.assertEqual(0, code, output)
        base = self.git("rev-parse", "HEAD").strip()
        self.commit()
        self.assertEqual([], precommit.cache_errors(precommit.staged_files(base), base=base))
        code, output = self.capture(precommit.main, ["--base", base])
        self.assertEqual(0, code, output)
        self.assertEqual(0, self.capture(delta.cmd_diff, [self.source, "--lang", "ko"])[0])
        self.put(self.target, self.korean + "\n추가 설명입니다.\n")
        self.git("add", self.target)
        self.assertTrue(precommit.cache_errors(precommit.staged_files()))
        # An unstaged repair must not hide the stale staged target.
        self.put(self.target, self.korean)
        self.assertTrue(precommit.cache_errors(precommit.staged_files()))
        # Commit a stale translation, then fix only the index/worktree: PR validation
        # must still reject the invalid HEAD snapshot.
        self.put(self.target, self.korean + "\n커밋된 변경입니다.\n")
        self.commit()
        self.put(self.target, self.korean)
        self.git("add", self.target)
        self.assertEqual([], precommit.cache_errors(precommit.staged_files()))
        self.assertTrue(precommit.cache_errors(precommit.staged_files(base), base=base))

    def test_bootstrap_files_keep_orphan_and_existing_redirect_checks(self):
        self.put(self.target, self.korean)
        self.put("docs/ko/docs/orphan.md", "# 고아 {#orphan}\n")
        self.put("docs/en/mkdocs.yml", "plugins:\n  - redirects:\n      redirect_maps:\n        old.md: page.md\n        pending.md: later.md\n")
        self.put("docs/ko/mkdocs.yml", "plugins:\n  - redirects:\n      redirect_maps:\n        old.md: absent.md\n")
        issues = i18n.check_language_files("ko", require_complete=False)
        self.assertEqual({"orphan", "redirect-mismatch", "redirect-target"}, {x.check for x in issues})
        self.assertFalse(any("pending.md" in str(x) for x in issues))
        # The whole-site release check must still require the missing redirect.
        self.assertTrue(any("pending.md" in str(x) for x in i18n.check_language_files("ko")))
        Path("docs/ko/docs/orphan.md").unlink()
        self.put("docs/ko/mkdocs.yml", "site_name: 한국어 문서\nplugins: []\n")
        before = Path(delta.CACHE_FILE).read_bytes()
        code, output = self.capture(delta.cmd_mark, ["docs/en/mkdocs.yml", "--lang", "ko"])
        self.assertEqual(1, code, output)
        self.assertIn("redirect-mismatch", output)
        self.assertEqual(before, Path(delta.CACHE_FILE).read_bytes())
        # Active config marking succeeds only after redirect parity and target
        # coverage are complete; the explicit partial-check API above remains.
        self.put("docs/en/docs/later.md", "# Later {#later}\n")
        self.put("docs/ko/docs/later.md", "# 나중에 {#later}\n")
        self.put("docs/ko/mkdocs.yml", "site_name: 한국어 문서\nplugins:\n  - redirects:\n      redirect_maps:\n        old.md: page.md\n        pending.md: later.md\n")
        code, output = self.capture(delta.cmd_mark, ["docs/en/mkdocs.yml", "--lang", "ko"])
        self.assertEqual(0, code, output)

    def test_staged_bootstrap_redirects_ignore_worktree_repairs(self):
        self.put(self.target, self.korean)
        self.put("docs/en/docs/destination.md", "# Target {#target}\n")
        config = "plugins:\n  - redirects:\n      redirect_maps:\n        old.md: destination.md\n"
        self.put("docs/en/mkdocs.yml", config)
        self.put("docs/ko/mkdocs.yml", "site_name: 한국어\n" + config)
        self.git("add", ".")
        # Worktree-only target lets mark validate the config, but must not make
        # the submitted redirect pass the snapshot-authoritative hook.
        self.put("docs/ko/docs/destination.md", "# 대상 {#target}\n")
        self.assertEqual(0, self.mark()[0])
        code, output = self.capture(delta.cmd_mark, ["docs/en/mkdocs.yml", "--lang", "ko"])
        self.assertEqual(0, code, output)
        self.git("add", delta.CACHE_FILE)
        code, output = self.capture(precommit.main, [])
        self.assertEqual(1, code)
        self.assertIn("redirect-target", output)
        # Repairing only the worktree config cannot hide the same staged error.
        self.put("docs/ko/mkdocs.yml", "site_name: 한국어\nplugins: []\n")
        code, output = self.capture(precommit.main, [])
        self.assertEqual(1, code)
        self.assertIn("redirect-target", output)

    def test_unstaged_orphan_does_not_block_valid_staged_pilot(self):
        self.put(self.target, self.korean)
        self.assertEqual(0, self.mark()[0])
        self.git("add", self.target, delta.CACHE_FILE)
        self.put("docs/ko/docs/untracked.md", "# 미제출 {#untracked}\n")
        code, output = self.capture(precommit.main, [])
        self.assertEqual(0, code, output)

    def test_missing_or_invalid_target_does_not_advance_cache(self):
        self.assertEqual(1, self.mark()[0])
        self.put(self.target, "# 설정 {#wrong}\n\n라우터를 연결하세요.\n")
        self.assertEqual(1, self.mark()[0])
        self.assertEqual({}, json.loads(Path(delta.CACHE_FILE).read_text()))

    def test_korean_submitted_heading_and_legal_errors_are_not_skipped(self):
        self.put(self.target, self.korean + "\n## 안전 정보 {#safety-information}\n\n승인된 문구입니다.\n")
        base = self.commit()
        self.put(self.target, self.korean.replace("{#setup}", "{#wrong}"))
        self.git("add", self.target)
        self.assertTrue(precommit.protected_errors())
        code, output = self.capture(precommit.main, [])
        self.assertEqual(1, code)
        self.assertIn("setup", output)
        self.assertIn("protected-section", output)
        self.commit()
        self.assertTrue(precommit.protected_errors(base=base))
        code, output = self.capture(precommit.main, ["--base", base])
        self.assertEqual(1, code)
        self.assertIn("protected-section", output)

    def test_mark_all_records_only_active_languages(self):
        self.put(self.target, self.korean)
        for lang in ACTIVE:
            self.put(f"docs/{lang}/docs/page.md", self.korean)
        # This test isolates language selection, not translation quality.
        with patch.object(delta, "check_target", return_value=[]):
            code, output = self.capture(delta.cmd_mark, [self.source, "--lang", "all"])
        self.assertEqual(0, code, output)
        records = json.loads(Path(delta.CACHE_FILE).read_text())[self.source]["targets"]
        self.assertEqual(set(ACTIVE), set(records))

    def test_default_full_check_still_reports_unused_allowlist_entries(self):
        entry = i18n.AllowEntry({"de"}, "unused.md", "links", None, "fixture")
        with patch.object(i18n, "check_files"), patch.object(i18n, "load_allowlist", return_value=[entry]):
            code, output = self.capture(i18n.main, [])
        self.assertEqual(0, code)
        self.assertIn("WARNING unused allowlist entry", output)

    def test_explicit_delta_report_and_unknown_language_rejection(self):
        code, output = self.capture(delta.cmd_report, ["--langs", "ko", "--json"])
        self.assertEqual(0, code)
        self.assertIn('"ko"', output)
        with redirect_stdout(io.StringIO()), patch("sys.stderr", new_callable=io.StringIO):
            for command, args in ((anchors.main, ["check", "--lang", "xx"]),
                                  (i18n.main, ["--lang", "xx"]),
                                  (delta.cmd_report, ["--langs", "xx"])):
                with self.subTest(args=args), self.assertRaises(SystemExit):
                    command(args)


if __name__ == "__main__":
    unittest.main()
