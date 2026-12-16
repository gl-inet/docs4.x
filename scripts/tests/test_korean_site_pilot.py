"""Repository-level safeguards for the local-only Korean pilot."""
from html.parser import HTMLParser
from pathlib import Path
import sys
import unittest
from types import SimpleNamespace

from jinja2 import DictLoader, Environment, FileSystemLoader, ChoiceLoader
from urllib.parse import urlsplit

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import anchors
import alternate_links
import i18n_check
import translation_delta as delta
import translation_guard as guard

ROOT = Path(__file__).resolve().parents[2]
KOREAN = ROOT / "docs/ko"
PAGES = ("index.md", "faq/first_time_setup.md", "faq/openvpn_tcp_udp.md",
         "interface_guide/admin_password.md", "interface_guide/time_zone.md",
         "interface_guide/wireguard_server.md", "interface_guide/network_storage.md",
         "interface_guide/ipv6.md", "interface_guide/ddns.md", "interface_guide/port_forwarding.md",
         "tutorials/how_to_check_if_isp_assigns_you_a_public_ip_address.md",
         "tutorials/how_to_set_up_port_forwarding.md")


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


class KoreanSitePilotTests(unittest.TestCase):
    def test_pilot_is_not_publicly_activated(self):
        self.assertNotIn("ko", anchors.LANGS)
        self.assertNotIn("ko", delta.DEFAULT_LANGS)
        self.assertFalse(guard.allowed_path("docs/ko/docs/index.md"))
        for path in (ROOT / "docs").glob("*/mkdocs.yml"):
            alternates = config(path).get("extra", {}).get("alternate", [])
            self.assertNotIn("ko", [a["lang"] for a in alternates], str(path))
        deploy = (ROOT / ".github/workflows/deploy.yml").read_text(encoding="utf-8")
        self.assertNotIn('"ko"', deploy)

    def test_navigation_and_redirect_targets_are_real_pilot_pages(self):
        data = config(KOREAN / "mkdocs.yml")
        self.assertEqual("ko", data["theme"]["language"])
        self.assertEqual("https://docs.gl-inet.com/router/ko/4/", data["site_url"])
        self.assertEqual(set(PAGES), set(leaves(data["nav"])))
        search = next(p["search"] for p in data["plugins"] if isinstance(p, dict) and "search" in p)
        self.assertEqual("ko", search["lang"])
        self.assertEqual([], i18n_check.check_language_files("ko", require_complete=False))
        self.assertFalse((KOREAN / "docs/downloads").exists())

    def test_article_links_preserve_source_relative_paths_and_home_targets_exist(self):
        # The unpublished pilot deliberately defers untranslated destinations.
        # Assert source fidelity, not a false claim of complete Korean coverage.
        def relative_links(text):
            return [match.group(1) for pattern in i18n_check.LINK_RES
                    for match in pattern.finditer(text)
                    if not urlsplit(match.group(1)).scheme
                    and not match.group(1).startswith(("/", "#"))]
        for rel in PAGES:
            text = (KOREAN / "docs" / rel).read_text(encoding="utf-8")
            source = (ROOT / "docs/en/docs" / rel).read_text(encoding="utf-8")
            self.assertEqual(relative_links(source), relative_links(text), rel)
        html = Links()
        html.feed((KOREAN / "overrides/home.html").read_text(encoding="utf-8"))
        self.assertIn("https://docs.gl-inet.com/router/en/4/downloads/", html.hrefs)
        for url in html.hrefs:
            parsed = urlsplit(url)
            if parsed.scheme or url.startswith(("/", "#", "{{", "{%")):
                continue
            self.assertTrue((KOREAN / "docs" / parsed.path / "index.md").is_file()
                            or (KOREAN / "docs" / (parsed.path.rstrip("/") + ".md")).is_file(), url)

    def test_vpn_prerequisites_stay_local_and_table_data_stays_exact(self):
        server = (KOREAN / "docs/interface_guide/wireguard_server.md").read_text(encoding="utf-8")
        for rel in ("how_to_check_if_isp_assigns_you_a_public_ip_address.md",
                    "how_to_set_up_port_forwarding.md"):
            self.assertIn("](../tutorials/" + rel + ")", server)
        check = (KOREAN / "docs/tutorials/how_to_check_if_isp_assigns_you_a_public_ip_address.md").read_text(encoding="utf-8")
        self.assertIn("](../interface_guide/wireguard_server.md)", check)
        en = (ROOT / "docs/en/docs/interface_guide/network_storage.md").read_text(encoding="utf-8")
        ko = (KOREAN / "docs/interface_guide/network_storage.md").read_text(encoding="utf-8")
        # Translate the header, never model names, capabilities, firmware gates or order.
        rows = lambda text: [line.strip() for line in text.splitlines() if line.startswith("| GL-")]
        self.assertTrue(rows(en))
        self.assertEqual(rows(en), rows(ko))

    def test_translated_vpn_dependencies_replace_english_fallbacks(self):
        links = {
            "interface_guide/wireguard_server.md": ("ipv6.md", "ddns.md"),
            "interface_guide/ddns.md": ("../tutorials/how_to_check_if_isp_assigns_you_a_public_ip_address.md",),
            "tutorials/how_to_check_if_isp_assigns_you_a_public_ip_address.md": ("../interface_guide/port_forwarding.md",),
            "tutorials/how_to_set_up_port_forwarding.md": ("../interface_guide/port_forwarding.md",),
        }
        for rel, targets in links.items():
            text = (KOREAN / "docs" / rel).read_text(encoding="utf-8")
            for target in targets:
                with self.subTest(rel=rel, target=target):
                    self.assertIn("](" + target + ")", text)
        for rel in PAGES:
            text = (KOREAN / "docs" / rel).read_text(encoding="utf-8")
            for target in ("ipv6", "ddns", "port_forwarding"):
                self.assertNotIn("https://docs.gl-inet.com/router/en/4/interface_guide/" + target + "/", text, rel)

    def test_language_selector_uses_published_page_urls_in_standalone_preview(self):
        env = Environment(loader=ChoiceLoader([
            FileSystemLoader(str(KOREAN / "overrides")),
            DictLoader({".icons/material/translate.svg": "<svg></svg>"}),
        ]))
        env.filters["url"] = lambda value: value
        data = config(KOREAN / "mkdocs.yml")
        data["theme"]["icon"] = {}
        context = {"config": data, "lang": SimpleNamespace(t=lambda value: value)}
        # The real hook must retain the sibling's page path, not just the home URL.
        for rel, page_url in (("index.md", ""), ("faq/first_time_setup.md", "faq/first_time_setup/")):
            with self.subTest(rel=rel):
                page = SimpleNamespace(file=SimpleNamespace(src_path=rel), url=page_url)
                hooked = alternate_links.on_page_context(dict(context), page,
                    {**data, "docs_dir": str(KOREAN / "docs")}, None)
                html = Links()
                html.feed(env.get_template("partials/alternate.html").render(**hooked))
                self.assertIn("https://docs.gl-inet.com/router/en/4/" + page_url, html.hrefs)
                self.assertTrue(all(url.startswith("https://docs.gl-inet.com/router/") for url in html.hrefs))
        # 404 templates lack the page-aware context; their home fallback also works.
        html = Links()
        html.feed(env.get_template("partials/alternate.html").render(**context))
        self.assertIn("https://docs.gl-inet.com/router/en/4/", html.hrefs)
        # Already absolute links must not acquire a duplicate origin.
        html = Links()
        html.feed(env.get_template("partials/alternate.html").render(**context,
            alternate_links=[{"name": "English", "lang": "en", "link": "https://docs.gl-inet.com/router/en/4/"}]))
        self.assertEqual(["https://docs.gl-inet.com/router/en/4/"], html.hrefs)

    def test_shared_assets_and_consent_categories_remain_source_equivalent(self):
        for rel in ("docs/stylesheets/extra.css", "docs/javascripts/analytics.js"):
            self.assertEqual((ROOT / "docs/en" / rel).read_bytes(), (KOREAN / rel).read_bytes(), rel)
        en = (ROOT / "docs/en/docs/javascripts/cookieconsent.js").read_text(encoding="utf-8")
        ko = (KOREAN / "docs/javascripts/cookieconsent.js").read_text(encoding="utf-8")
        self.assertEqual([line.rstrip() for line in en[en.index("    onConsent:"):].splitlines()],
                         [line.rstrip() for line in ko[ko.index("    onConsent:"):].splitlines()])
        for category in ("necessary", "analytics", "chat", "marketing"):
            self.assertIn("linkedCategory: '" + category + "'", ko)
        self.assertIn("default: 'ko'", ko)


if __name__ == "__main__":
    unittest.main()
