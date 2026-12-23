"""Public Korean site integration, local navigation, media and consent contracts.

Article UI, model and table fidelity belongs to test_translation_fidelity; these
checks deliberately do not treat translated prose or a rollout inventory as API.
"""
from collections import defaultdict
from copy import deepcopy
from html.parser import HTMLParser
from pathlib import Path
import posixpath
import re
import sys
import unittest
from unittest.mock import patch
from types import SimpleNamespace
from urllib.parse import unquote, urlsplit

from jinja2 import ChoiceLoader, DictLoader, Environment, FileSystemLoader
import yaml

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import anchors
import alternate_links
import i18n_check
import translation_delta as delta
import translation_guard as guard

ROOT = Path(__file__).resolve().parents[2]
KOREAN = ROOT / "docs/ko"
ENGLISH = ROOT / "docs/en"
DOWNLOADS = "https://docs.gl-inet.com/router/en/4/downloads/"


def config(path):
    return yaml.safe_load(path.read_text(encoding="utf-8"))


def leaves(value):
    if isinstance(value, str):
        yield value
    elif isinstance(value, list):
        for item in value:
            yield from leaves(item)
    elif isinstance(value, dict):
        for item in value.values():
            yield from leaves(item)


class Links(HTMLParser):
    def __init__(self):
        super().__init__()
        self.hrefs = []

    def handle_starttag(self, tag, attrs):
        if tag == "a":
            self.hrefs.extend(value for key, value in attrs if key == "href")


class Frames(HTMLParser):
    def __init__(self):
        super().__init__()
        self.frames = []

    def handle_starttag(self, tag, attrs):
        if tag == "iframe":
            self.frames.append(dict(attrs))


def section_frames(path):
    """Group frames by shared explicit heading ID, not translated headings."""
    result = defaultdict(list)
    section = None
    # parse_headings handles the same Markdown heading syntax as anchor checks.
    lines = path.read_text(encoding="utf-8").splitlines(keepends=True)
    headings = {heading.index: heading.explicit_id for heading in anchors.parse_headings(lines)}
    parser = Frames()
    for index, line in enumerate(lines):
        if index in headings:
            section = headings[index]
        previous = len(parser.frames)
        parser.feed(line)
        result[section].extend(parser.frames[previous:])
    return {key: frames for key, frames in result.items() if frames}


class KoreanSiteTests(unittest.TestCase):
    def test_korean_is_publicly_activated(self):
        self.assertIn("ko", anchors.LANGS)
        self.assertIn("ko", delta.DEFAULT_LANGS)
        self.assertTrue(guard.allowed_path("docs/ko/docs/index.md"))
        self.assertFalse(guard.allowed_path("docs/ko/docs/downloads/index.md"))
        for lang in anchors.LANGS:
            path = ROOT / "docs" / lang / "mkdocs.yml"
            data = config(path)
            korean = [a for a in data.get("extra", {}).get("alternate", []) if a["lang"] == "ko"]
            self.assertEqual(1, len(korean), str(path))
            self.assertEqual("한국어", korean[0]["name"], str(path))
            self.assertEqual("/router/ko/4/", korean[0]["link"], str(path))
            self.assertIn("../../scripts/alternate_links.py", data["hooks"], str(path))

    def assert_local_navigation_and_redirects(self, data, pages):
        def local_target(target):
            rel, _, fragment = target.partition("#")
            self.assertIn(rel, pages, f"Missing Korean target: {target}")
            if fragment:
                self.assertIn(fragment, pages[rel].rendered_ids,
                              f"Missing Korean anchor: {target}")

        nav_targets = list(leaves(data["nav"]))
        self.assertEqual([DOWNLOADS], [url for url in nav_targets if urlsplit(url).scheme])
        for target in nav_targets:
            if target != DOWNLOADS:
                local_target(target)
        for plugin in data.get("plugins", []):
            if not isinstance(plugin, dict) or "redirects" not in plugin:
                continue
            for source, target in plugin["redirects"]["redirect_maps"].items():
                self.assertNotIn(source, pages, f"Shadowed Korean redirect: {source}")
                if not urlsplit(target).scheme:
                    local_target(target)

    def test_navigation_and_redirect_targets_are_real_pages(self):
        data = config(KOREAN / "mkdocs.yml")
        self.assertEqual("ko", data["theme"]["language"])
        self.assertEqual("https://docs.gl-inet.com/router/ko/4/", data["site_url"])
        # English pages, navigation and redirects may advance before localization.
        # Keep this site check local. The scheduled translation workflow syncs
        # navigation and checks completeness with i18n_check.py and the cache.
        self.assert_local_navigation_and_redirects(data, anchors.load_lang("ko"))
        labels = [label for group in data["nav"] for label in group]
        self.assertEqual(len(labels), len(set(labels)))
        search = next(p["search"] for p in data["plugins"] if isinstance(p, dict) and "search" in p)
        self.assertEqual("ko", search["lang"])
        self.assertFalse((KOREAN / "docs/downloads").exists())

    def test_navigation_allows_pending_english_pages(self):
        original_config = config

        def changed_english(path):
            data = original_config(path)
            if path == ENGLISH / "mkdocs.yml":
                data["nav"] = [{"New English section": [{"New page": "pending.md"}]}]
                data["plugins"] = [{"redirects": {"redirect_maps": {"old.md": "pending.md"}}}]
            return data

        # Exercise the real site check with divergent English configuration,
        # including a whole new section and redirects awaiting translation.
        with patch(f"{__name__}.config", side_effect=changed_english):
            self.test_navigation_and_redirect_targets_are_real_pages()

    def test_navigation_still_rejects_invalid_local_targets(self):
        page = anchors.load_page("ko", KOREAN / "docs/page.md", "# 예시 {#example}\n")
        data = {
            "nav": [{"예시": "page.md#example"}, {"다운로드": DOWNLOADS}],
            "plugins": [{"redirects": {"redirect_maps": {"old.md": "page.md#example"}}}],
        }
        self.assert_local_navigation_and_redirects(data, {"page.md": page})
        for target in ("missing.md", "page.md#missing"):
            with self.subTest(kind="nav", target=target):
                invalid = deepcopy(data)
                invalid["nav"][0] = {"예시": target}
                with self.assertRaises(AssertionError):
                    self.assert_local_navigation_and_redirects(invalid, {"page.md": page})
            with self.subTest(kind="redirect", target=target):
                invalid = deepcopy(data)
                invalid["plugins"][0]["redirects"]["redirect_maps"]["old.md"] = target
                with self.assertRaises(AssertionError):
                    self.assert_local_navigation_and_redirects(invalid, {"page.md": page})
        invalid = deepcopy(data)
        invalid["plugins"][0]["redirects"]["redirect_maps"] = {"page.md": "page.md#example"}
        with self.assertRaisesRegex(AssertionError, "Shadowed Korean redirect"):
            self.assert_local_navigation_and_redirects(invalid, {"page.md": page})

    def test_all_translated_page_anchors_are_valid_without_navigation(self):
        report = anchors.Report()
        # Validate Korean headings and links independently of translation backlog.
        # Source parity for edited translations belongs to precommit.py/i18n_check.py.
        anchors.check_lang("ko", anchors.load_lang("ko"), {}, report)
        self.assertEqual([], report.errors)

    def test_anchor_validation_allows_english_headings_to_advance(self):
        rel = "tutorials/example.md"
        korean = anchors.load_page("ko", KOREAN / "docs" / rel,
            "# 예시 {#example}\n\n[이전 단계](#old-steps)\n\n## 단계 {#old-steps}\n")
        english = anchors.load_page("en", ENGLISH / "docs" / rel,
            "# Example {#example}\n\n## Access steps {#access-steps}\n\n## Internet {#internet}\n")
        pages = {"ko": {rel: korean}, "en": {rel: english}}
        with patch.object(anchors, "load_lang", side_effect=pages.__getitem__):
            self.test_all_translated_page_anchors_are_valid_without_navigation()

    def test_anchor_validation_still_rejects_invalid_local_anchors(self):
        cases = (
            ("# 예시\n", "heading has no explicit ID"),
            ("# 예시 {#Example}\n", "ID is not lowercase ASCII kebab-case"),
            ("# 예시 {#example}\n\n## 중복 {#example}\n", "duplicate ID"),
            ("# 예시 {#example}\n\n[링크](#missing)\n", "broken anchor link"),
            ("# 예시 {#example}\n\n[링크](target.md#missing)\n", "broken anchor link"),
        )
        target = anchors.load_page("ko", KOREAN / "docs/target.md",
            "# 대상 {#target}\n")
        for text, error in cases:
            with self.subTest(error=error, text=text):
                page = anchors.load_page("ko", KOREAN / "docs/example.md", text)
                with patch.object(anchors, "load_lang",
                        return_value={page.rel: page, target.rel: target}):
                    with self.assertRaisesRegex(AssertionError, error):
                        self.test_all_translated_page_anchors_are_valid_without_navigation()

    def assert_local_docs_link(self, rel, url):
        """Check docs links, without mistaking shared static assets for EN fallback."""
        parsed = urlsplit(url)
        path = unquote(parsed.path)
        if parsed.scheme or parsed.netloc or path.startswith("/"):
            is_docs_host = parsed.hostname in (None, "docs.gl-inet.com")
            if is_docs_host and path.startswith("/router/"):
                if url == DOWNLOADS:
                    return
                if re.match(r"^/router/[^/]+/4(?:/|$)", path):
                    self.fail(f"Use a source-relative Korean documentation link: {rel}: {url}")
                # Other versions may be intentional external resources (e.g. v3 SSH).
                source = (ENGLISH / "docs" / rel).read_text(encoding="utf-8")
                source_urls = {link for pattern in i18n_check.LINK_RES
                               for link in pattern.findall(source)}
                self.assertIn(url, source_urls, (rel, url))
            return
        if not path:
            return
        resolved = posixpath.normpath(posixpath.join(posixpath.dirname(rel), path))
        self.assertFalse(resolved.startswith("../"), (rel, url))
        candidate = KOREAN / "docs" / resolved
        if candidate.is_file():
            return
        self.assertTrue((candidate / "index.md").is_file()
                        or (not candidate.suffix and candidate.with_suffix(".md").is_file()),
                        (rel, url))

    def test_all_korean_documentation_links_use_existing_local_targets(self):
        for path in (KOREAN / "docs").rglob("*.md"):
            rel = path.relative_to(KOREAN / "docs").as_posix()
            text = path.read_text(encoding="utf-8")
            for pattern in i18n_check.LINK_RES:
                for url in pattern.findall(text):
                    with self.subTest(page=rel, url=url):
                        self.assert_local_docs_link(rel, url)

    def test_valid_cross_article_links_are_allowed_but_missing_targets_fail(self):
        # These used to be forbidden solely because a rollout batch was a leaf.
        self.assert_local_docs_link("interface_guide/qos.md", "../faq/first_time_setup.md")
        self.assert_local_docs_link("interface_guide/data_statistics.md", "time_zone.md")
        self.assert_local_docs_link("index.md", DOWNLOADS)
        self.assert_local_docs_link("index.md", "https://static.gl-inet.com/docs/router/en/4/image.png")
        for url in ("missing-link-regression.md", "network_mode.does-not-exist", "../../outside.md",
                    "https://docs.gl-inet.com/router/en/4/faq/first_time_setup/"):
            with self.subTest(url=url), self.assertRaises(AssertionError):
                self.assert_local_docs_link("interface_guide/qos.md", url)

    def test_home_links_have_local_targets(self):
        html = Links()
        html.feed((KOREAN / "overrides/home.html").read_text(encoding="utf-8"))
        self.assertIn(DOWNLOADS, html.hrefs)
        for url in html.hrefs:
            if not url.startswith(("{{", "{%")):
                self.assert_local_docs_link("index.md", url)

    def test_iframe_attributes_match_source_by_shared_section(self):
        frame_count = 0
        for path in (KOREAN / "docs").rglob("*.md"):
            rel = path.relative_to(KOREAN / "docs")
            source = section_frames(ENGLISH / "docs" / rel)
            target = section_frames(path)
            self.assertEqual(source.keys(), target.keys(), str(rel))
            for section, frames in source.items():
                self.assertEqual(len(frames), len(target[section]), (str(rel), section))
                frame_count += len(frames)
                for original, translated in zip(frames, target[section]):
                    original, translated = dict(original), dict(translated)
                    title = translated.pop("title", None)
                    if "title" in original:
                        original.pop("title")
                        # Keep a meaningful frame label without forcing Korean:
                        # generic YouTube labels intentionally remain English.
                        self.assertTrue(title and title.strip(), (str(rel), section))
                    else:
                        self.assertIsNone(title, (str(rel), section))
                    self.assertEqual(original, translated, (str(rel), section))
        self.assertGreater(frame_count, 0)

    def selector(self):
        env = Environment(loader=ChoiceLoader([
            FileSystemLoader(str(KOREAN / "overrides")),
            DictLoader({".icons/material/translate.svg": "<svg></svg>"}),
        ]))
        env.filters["url"] = lambda value: value
        data = config(KOREAN / "mkdocs.yml")
        data["theme"]["icon"] = {}
        return env.get_template("partials/alternate.html"), data

    def test_language_selector_renders_real_hook_same_page_and_missing_page_fallback(self):
        template, data = self.selector()
        context = {"config": data, "lang": SimpleNamespace(t=lambda value: value)}
        for rel, page_url in (("index.md", ""), ("faq/first_time_setup.md", "faq/first_time_setup/"),
                              ("missing-selector-regression.md", "missing-selector-regression/")):
            page = SimpleNamespace(file=SimpleNamespace(src_path=rel), url=page_url)
            hooked = alternate_links.on_page_context(dict(context), page,
                {**data, "docs_dir": str(KOREAN / "docs")}, None)
            html = Links()
            html.feed(template.render(**hooked))
            expected = []
            for alt in data["extra"]["alternate"]:
                lang = alt["lang"]
                suffix = page_url if (ROOT / "docs" / lang / "docs" / rel).is_file() else ""
                expected.append(alt["link"] + suffix)
            self.assertEqual(expected, html.hrefs)
            if rel == "missing-selector-regression.md":
                self.assertEqual([alt["link"] for alt in data["extra"]["alternate"]], html.hrefs)
            self.assertTrue(all(url.startswith("/router/") for url in html.hrefs))
        # The actual 404 context has no hook-generated alternate_links.
        html = Links()
        html.feed(template.render(**context))
        self.assertEqual([alt["link"] for alt in data["extra"]["alternate"]], html.hrefs)
        # Absolute resolved links must not receive another origin or path prefix.
        absolute = "https://docs.gl-inet.com/router/en/4/faq/first_time_setup/"
        html = Links()
        html.feed(template.render(**context, alternate_links=[
            {"name": "English", "lang": "en", "link": absolute}]))
        self.assertEqual([absolute], html.hrefs)

    def test_analytics_and_consent_behavior_remain_source_equivalent(self):
        # Analytics is shared executable behavior; CSS and Korean prose are not.
        self.assertEqual((ENGLISH / "docs/javascripts/analytics.js").read_bytes(),
                         (KOREAN / "docs/javascripts/analytics.js").read_bytes())
        en = (ENGLISH / "docs/javascripts/cookieconsent.js").read_text(encoding="utf-8")
        ko = (KOREAN / "docs/javascripts/cookieconsent.js").read_text(encoding="utf-8")
        self.assertEqual(en[:en.index("    language:")], ko[:ko.index("    language:")])
        self.assertEqual([line.rstrip() for line in en[en.index("    onConsent:"):].splitlines()],
                         [line.rstrip() for line in ko[ko.index("    onConsent:"):].splitlines()])
        categories = lambda text: re.findall(r"linkedCategory:\s*'([^']+)'", text)
        self.assertEqual(categories(en), categories(ko))
        self.assertEqual({"necessary", "analytics", "chat", "marketing"}, set(categories(ko)))
        self.assertIn("default: 'ko'", ko)


if __name__ == "__main__":
    unittest.main()
