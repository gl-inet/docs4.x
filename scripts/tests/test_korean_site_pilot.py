"""Repository-level safeguards for the public Korean site."""
from html.parser import HTMLParser
from pathlib import Path
import re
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
         "tutorials/how_to_check_if_isp_assigns_you_a_public_ip_address.md",
         "tutorials/how_to_set_up_port_forwarding.md", "faq/mobile_app.md",
         "interface_guide/security.md", "interface_guide/advanced_settings.md",
         "interface_guide/firewall.md", "interface_guide/port_forwarding.md",
         "interface_guide/ipv6.md", "interface_guide/clients.md",
         "interface_guide/network_acceleration.md", "interface_guide/plugins.md",
         "interface_guide/network_mode.md", "interface_guide/mesh.md",
         "interface_guide/nat_settings.md", "interface_guide/upnp.md",
         "interface_guide/igmp_snooping.md", "interface_guide/network_quality.md",
         "interface_guide/upgrade.md", "interface_guide/log.md",
         "interface_guide/acl.md", "interface_guide/security_scan.md",
         "interface_guide/adguardhome.md", "tutorials/how_to_block_client_devices.md",
         "interface_guide/scheduled_tasks.md", "interface_guide/display_management.md",
         "interface_guide/usb_power.md", "interface_guide/toggle_button_settings.md",
         "interface_guide/admin_access.md", "interface_guide/ui_languages.md",
         "interface_guide/help.md", "interface_guide/qos.md", "interface_guide/sqm.md",
         "interface_guide/data_statistics.md", "interface_guide/system_overview.md",
         "interface_guide/hardware_acceleration.md", "interface_guide/dpi_engine.md",
         "interface_guide/how_to_set_up_urban_shield_vpn_on_glinet_router.md",
         "interface_guide/content_filter.md", "interface_guide/tor.md",
         "interface_guide/tailscale.md", "interface_guide/zerotier.md",
         "tutorials/how_to_upgrade_downgrade_router.md",
         "tutorials/how_to_retrieve_the_mobile_app_log.md",
         "tutorials/understanding_wifi_coverage_access_points_and_transmit_power.md",
         "tutorials/wireguard_server_access_to_client_lan_side.md",
         "faq/led.md", "faq/upgrade_uboot_version.md",
         "faq/debrick.md", "faq/repair_network_or_reset_firmware.md",
         "faq/cannot_access_web_admin_panel.md",
         "interface_guide/reset_firmware.md",
         "tutorials/how_to_enable_openvpn_tap_s2s_mode_on_glinet_routers.md",
         "tutorials/how_to_configure_domain_and_ip_filtering_rules_for_glinet_routers_via_an_online_text_file.md")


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
    def test_korean_is_publicly_activated(self):
        self.assertIn("ko", anchors.LANGS)
        self.assertIn("ko", delta.DEFAULT_LANGS)
        self.assertTrue(guard.allowed_path("docs/ko/docs/index.md"))
        self.assertFalse(guard.allowed_path("docs/ko/docs/downloads/index.md"))
        for lang in anchors.LANGS:
            path = ROOT / "docs" / lang / "mkdocs.yml"
            alternates = config(path).get("extra", {}).get("alternate", [])
            korean = [a for a in alternates if a["lang"] == "ko"]
            self.assertEqual(1, len(korean), str(path))
            self.assertEqual("한국어", korean[0]["name"], str(path))
            self.assertEqual("/router/ko/4/", korean[0]["link"], str(path))
        deploy = (ROOT / ".github/workflows/deploy.yml").read_text(encoding="utf-8")
        self.assertIn('"ko"', deploy)

    def test_navigation_and_redirect_targets_are_real_pages(self):
        data = config(KOREAN / "mkdocs.yml")
        self.assertEqual("ko", data["theme"]["language"])
        self.assertEqual("https://docs.gl-inet.com/router/ko/4/", data["site_url"])
        translated = {path.relative_to(KOREAN / "docs").as_posix()
                      for path in (KOREAN / "docs").rglob("*.md")}
        self.assertTrue(set(PAGES).issubset(translated))
        # Downloads is intentionally excluded; it is the only external nav target.
        downloads = "https://docs.gl-inet.com/router/en/4/downloads/"
        nav_targets = list(leaves(data["nav"]))
        self.assertEqual([downloads], [url for url in nav_targets if urlsplit(url).scheme])
        self.assertTrue((set(nav_targets) - {downloads}).issubset(translated))
        source = config(ROOT / "docs/en/mkdocs.yml")

        def nav_shape(value):
            if isinstance(value, str):
                return downloads if value == "downloads/index.md" else value
            if isinstance(value, list):
                return [nav_shape(item) for item in value]
            if isinstance(value, dict):
                return [nav_shape(item) for item in value.values()]
            self.fail(f"Unexpected navigation value: {value!r}")

        # Compare the complete ordered hierarchy, not merely a subset of targets.
        self.assertEqual(nav_shape(source["nav"]), nav_shape(data["nav"]))
        redirects = lambda cfg: next(p["redirects"]["redirect_maps"] for p in cfg["plugins"]
                                     if isinstance(p, dict) and "redirects" in p)
        self.assertEqual(redirects(source), redirects(data))
        labels = [label for group in data["nav"] for label in group]
        self.assertEqual(len(labels), len(set(labels)), "Top-level navigation groups must be unique")
        search = next(p["search"] for p in data["plugins"] if isinstance(p, dict) and "search" in p)
        self.assertEqual("ko", search["lang"])
        self.assertEqual([], i18n_check.check_language_files("ko"))
        self.assertFalse((KOREAN / "docs/downloads").exists())

    def test_all_translated_page_anchors_are_valid_without_navigation(self):
        pages = anchors.load_lang("ko")
        report = anchors.Report()
        anchors.check_lang("ko", pages, anchors.load_lang("en"), report)
        self.assertEqual([], report.errors)

    def test_relative_article_and_home_links_have_local_targets(self):
        # Check all translations, not only pages linked from navigation.
        for path in (KOREAN / "docs").rglob("*.md"):
            rel = path.relative_to(KOREAN / "docs").as_posix()
            text = (KOREAN / "docs" / rel).read_text(encoding="utf-8")
            urls = [match.group(1) for pattern in i18n_check.LINK_RES for match in pattern.finditer(text)]
            for url in urls:
                target, _, _ = url.partition("#")
                local = anchors.resolve_target(rel, target)
                if local is not None:
                    self.assertTrue((KOREAN / "docs" / local).is_file(), (rel, url))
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

    def test_leaf_batch_has_no_cross_article_dependencies(self):
        for rel in ("faq/mobile_app.md", "interface_guide/security.md",
                    "interface_guide/advanced_settings.md",
                    "tutorials/wireguard_server_access_to_client_lan_side.md",
                    "faq/led.md", "faq/upgrade_uboot_version.md",
                    "interface_guide/reset_firmware.md", "interface_guide/clients.md",
                    "interface_guide/network_acceleration.md", "interface_guide/plugins.md",
                    "interface_guide/nat_settings.md", "interface_guide/network_quality.md",
                    "interface_guide/igmp_snooping.md",
                    "interface_guide/upgrade.md", "interface_guide/log.md",
                    "interface_guide/acl.md", "interface_guide/security_scan.md",
                    "interface_guide/adguardhome.md",
                    "interface_guide/display_management.md", "interface_guide/usb_power.md",
                    "interface_guide/toggle_button_settings.md",
                    "interface_guide/admin_access.md", "interface_guide/ui_languages.md",
                    "interface_guide/sqm.md",
                    "tutorials/how_to_retrieve_the_mobile_app_log.md",
                    "tutorials/how_to_enable_openvpn_tap_s2s_mode_on_glinet_routers.md",
                    "tutorials/how_to_configure_domain_and_ip_filtering_rules_for_glinet_routers_via_an_online_text_file.md"):
            for root in (ROOT / "docs/en/docs", KOREAN / "docs"):
                text = (root / rel).read_text(encoding="utf-8")
                urls = [match.group(1) for pattern in i18n_check.LINK_RES
                        for match in pattern.finditer(text)]
                for url in urls:
                    self.assertIsNone(anchors.resolve_target(rel, url.partition("#")[0]),
                                      (str(root), rel, url))

    def test_recovery_chain_retains_exact_source_relative_links(self):
        for rel in ("faq/debrick.md", "faq/repair_network_or_reset_firmware.md",
                    "faq/cannot_access_web_admin_panel.md"):
            def relative_links(root):
                text = (root / rel).read_text(encoding="utf-8")
                urls = [match.group(1) for pattern in i18n_check.LINK_RES
                        for match in pattern.finditer(text)]
                return sorted(url for url in urls if not urlsplit(url).scheme
                              and not url.startswith("/"))
            source = relative_links(ROOT / "docs/en/docs")
            self.assertTrue(source, rel)
            self.assertEqual(source, relative_links(KOREAN / "docs"), rel)

    def test_network_mode_chain_keeps_source_links_and_mesh_model_lists(self):
        for rel in ("interface_guide/network_mode.md", "interface_guide/mesh.md",
                    "tutorials/understanding_wifi_coverage_access_points_and_transmit_power.md"):
            def links(root):
                text = (root / rel).read_text(encoding="utf-8")
                return sorted(match.group(1) for pattern in i18n_check.LINK_RES
                              for match in pattern.finditer(text))
            self.assertEqual(links(ROOT / "docs/en/docs"), links(KOREAN / "docs"), rel)
        def models(root):
            text = (root / "interface_guide/mesh.md").read_text(encoding="utf-8")
            return [line.strip() for line in text.splitlines()
                    if line.strip().startswith(("- GL-", "- ※GL-"))]
        self.assertEqual(models(ROOT / "docs/en/docs"), models(KOREAN / "docs"))
        mode = (KOREAN / "docs/interface_guide/network_mode.md").read_text(encoding="utf-8")
        self.assertEqual(2, mode.count("](mesh.md#mesh-vs-extender-vs-access-point-mode)"))
        self.assertIn("](../tutorials/understanding_wifi_coverage_access_points_and_transmit_power.md)", mode)

    def test_network_settings_preserve_source_tokens_and_model_gates(self):
        for rel in ("interface_guide/nat_settings.md", "interface_guide/upnp.md",
                    "interface_guide/igmp_snooping.md", "interface_guide/network_quality.md"):
            def tokens(root):
                text = (root / rel).read_text(encoding="utf-8")
                return (sorted(match.group(1) for pattern in i18n_check.LINK_RES
                               for match in pattern.finditer(text)),
                        re.findall(r"\{#([^}]+)\}", text),
                        re.findall(r"`([^`]+)`", text),
                        re.findall(r"v\d+(?:\.\d+)*", text))
            self.assertEqual(tokens(ROOT / "docs/en/docs"), tokens(KOREAN / "docs"), rel)
        def models(root):
            text = (root / "interface_guide/nat_settings.md").read_text(encoding="utf-8")
            return [line.strip() for line in text.splitlines()
                    if line.strip().startswith(("- GL-", "- ※GL-"))]
        self.assertTrue(models(ROOT / "docs/en/docs"))
        self.assertEqual(models(ROOT / "docs/en/docs"), models(KOREAN / "docs"))
        upnp = (KOREAN / "docs/interface_guide/upnp.md").read_text(encoding="utf-8")
        self.assertIn("](./port_forwarding.md)", upnp)
        self.assertIn("](./port_forwarding.md#dmz)", upnp)

    def test_upgrade_and_logs_keep_source_structure_and_recovery_link(self):
        for rel in ("interface_guide/upgrade.md", "interface_guide/log.md",
                    "tutorials/how_to_upgrade_downgrade_router.md",
                    "tutorials/how_to_retrieve_the_mobile_app_log.md"):
            def tokens(root):
                text = (root / rel).read_text(encoding="utf-8")
                return (sorted(match.group(1) for pattern in i18n_check.LINK_RES
                               for match in pattern.finditer(text)),
                        re.findall(r"\{#([^}]+)\}", text),
                        re.findall(r"`([^`]+)`", text),
                        re.findall(r"v\d+(?:\.[\dx]+)*", text),
                        re.findall(r"(?m)^\s*!!!\s+(\w+)", text))
            self.assertEqual(tokens(ROOT / "docs/en/docs"), tokens(KOREAN / "docs"), rel)
        upgrade = (KOREAN / "docs/interface_guide/upgrade.md").read_text(encoding="utf-8")
        self.assertIn('{class="glboxshadow" width="360"}', upgrade)
        self.assertIn('{class="glboxshadow" width=700}', upgrade)
        tutorial = (KOREAN / "docs/tutorials/how_to_upgrade_downgrade_router.md").read_text(encoding="utf-8")
        self.assertIn("](../faq/debrick.md)", tutorial)
        app = (KOREAN / "docs/tutorials/how_to_retrieve_the_mobile_app_log.md").read_text(encoding="utf-8")
        for label in ("APP LOG(BETA)", "**Enable**", "**Show Log-Window**", "**L**"):
            self.assertIn(label, app)

    def test_access_and_protection_preserve_source_tokens_and_models(self):
        for rel in ("interface_guide/acl.md", "interface_guide/security_scan.md",
                    "interface_guide/adguardhome.md", "tutorials/how_to_block_client_devices.md"):
            def tokens(root):
                text = (root / rel).read_text(encoding="utf-8")
                return (sorted(match.group(1) for pattern in i18n_check.LINK_RES
                               for match in pattern.finditer(text)),
                        re.findall(r"\{#([^}]+)\}", text),
                        re.findall(r"`([^`]+)`", text),
                        re.findall(r"v\d+(?:\.\d+)*", text),
                        [line.strip() for line in text.splitlines()
                         if line.strip().startswith("- GL-")])
            self.assertEqual(tokens(ROOT / "docs/en/docs"), tokens(KOREAN / "docs"), rel)
        adguard = (KOREAN / "docs/interface_guide/adguardhome.md").read_text(encoding="utf-8")
        self.assertIn("**AdGuard Home Handle Client Requests**", adguard)
        self.assertIn("dnsmasq", adguard)
        self.assertNotIn("https://forum.gl-inet.com", adguard)
        block = (KOREAN / "docs/tutorials/how_to_block_client_devices.md").read_text(encoding="utf-8")
        for anchor in ("#mobile-1", "#mobile-2"):
            self.assertIn("](" + anchor + ")", block)

    def test_system_controls_keep_source_models_tables_and_links(self):
        for rel in ("interface_guide/scheduled_tasks.md", "interface_guide/display_management.md",
                    "interface_guide/usb_power.md", "interface_guide/toggle_button_settings.md"):
            def tokens(root):
                text = (root / rel).read_text(encoding="utf-8")
                return (sorted(match.group(1) for pattern in i18n_check.LINK_RES
                               for match in pattern.finditer(text)),
                        re.findall(r"\{#([^}]+)\}", text),
                        re.findall(r"`([^`]+)`", text),
                        re.findall(r"v\d+(?:\.\d+)*", text),
                        [line.strip() for line in text.splitlines()
                         if line.strip().startswith(("- GL-", "| GL-"))])
            self.assertEqual(tokens(ROOT / "docs/en/docs"), tokens(KOREAN / "docs"), rel)
        schedule = (KOREAN / "docs/interface_guide/scheduled_tasks.md").read_text(encoding="utf-8")
        self.assertIn("](time_zone.md)", schedule)
        self.assertEqual(3, schedule.count("22:00"))
        self.assertEqual(3, schedule.count("07:00"))

    def test_admin_help_preserve_source_tokens_ports_and_home_link(self):
        for rel in ("interface_guide/admin_access.md", "interface_guide/ui_languages.md",
                    "interface_guide/help.md"):
            def tokens(root):
                text = (root / rel).read_text(encoding="utf-8")
                return (sorted(match.group(1) for pattern in i18n_check.LINK_RES
                               for match in pattern.finditer(text)),
                        re.findall(r"\{#([^}]+)\}", text),
                        re.findall(r"`([^`]+)`", text),
                        re.findall(r"v\d+(?:\.\d+)*", text))
            self.assertEqual(tokens(ROOT / "docs/en/docs"), tokens(KOREAN / "docs"), rel)
        def port_rows(root):
            text = (root / "interface_guide/admin_access.md").read_text(encoding="utf-8")
            return [re.split(r"\s*\|\s*", line.strip())[1]
                    for line in text.splitlines() if re.match(r"\s*\|\s*\d+\s*\|", line)]
        self.assertTrue(port_rows(ROOT / "docs/en/docs"))
        self.assertEqual(port_rows(ROOT / "docs/en/docs"), port_rows(KOREAN / "docs"))
        help_text = (KOREAN / "docs/interface_guide/help.md").read_text(encoding="utf-8")
        self.assertIn("](../index.md)", help_text)
        for label in ("Upload System Log", "Upload Debug Info"):
            self.assertIn(label, help_text)

    def test_qos_sqm_keep_source_models_units_versions_and_links(self):
        for rel in ("interface_guide/qos.md", "interface_guide/sqm.md"):
            def tokens(root):
                text = (root / rel).read_text(encoding="utf-8")
                return (sorted(match.group(1) for pattern in i18n_check.LINK_RES
                               for match in pattern.finditer(text)),
                        re.findall(r"\{#([^}]+)\}", text),
                        re.findall(r"v\d+(?:\.\d+)*", text),
                        [line.strip() for line in text.splitlines()
                         if line.strip().startswith("- GL-")],
                        text.count("**Mbps**"), text.count("**MB/s**"),
                        text.count("1 - 10000"))
            self.assertEqual(tokens(ROOT / "docs/en/docs"), tokens(KOREAN / "docs"), rel)
            for root in (ROOT / "docs/en/docs", KOREAN / "docs"):
                for url in tokens(root)[0]:
                    target = anchors.resolve_target(rel, url.partition("#")[0])
                    self.assertIn(target, (None, rel), (rel, url))
        sqm = (KOREAN / "docs/interface_guide/sqm.md").read_text(encoding="utf-8")
        for value in ("25%", "**Cake Autorate**", "**Concurrent Probes**", "**Reset to Default**"):
            self.assertIn(value, sqm)

    def test_urban_shield_keeps_source_structure_ui_and_self_link(self):
        rel = "interface_guide/how_to_set_up_urban_shield_vpn_on_glinet_router.md"
        def tokens(root):
            text = (root / rel).read_text(encoding="utf-8")
            return (sorted(match.group(1) for pattern in i18n_check.LINK_RES
                           for match in pattern.finditer(text)),
                    re.findall(r"\{#([^}]+)\}", text),
                    re.findall(r"v\d+(?:\.\d+)*", text),
                    re.findall(r"\{class=[^}]+\}", text),
                    re.findall(r"\*\*([^*]+)\*\*", text))
        self.assertEqual(tokens(ROOT / "docs/en/docs"), tokens(KOREAN / "docs"))
        text = (KOREAN / "docs" / rel).read_text(encoding="utf-8")
        for literal in ("GL-B3000", "192.168.8.1", "v4.7", "](#4-network-setup)",
                        "**Save And Continue**", "**Go Renew**"):
            self.assertIn(literal, text)
        self.assertEqual(15, text.count("!["))
        self.assertTrue(text.rstrip().endswith("---"))

    def test_overview_and_legacy_acceleration_keep_source_invariants(self):
        for rel in ("interface_guide/system_overview.md", "interface_guide/hardware_acceleration.md"):
            def tokens(root):
                text = (root / rel).read_text(encoding="utf-8")
                return (sorted(match.group(1) for pattern in i18n_check.LINK_RES
                               for match in pattern.finditer(text)),
                        re.findall(r"\{#([^}]+)\}", text),
                        re.findall(r"v\d+(?:\.\d+)*", text),
                        re.findall(r"\{class=[^}]+\}", text),
                        re.findall(r"(?m)^\s*!!!\s+(\w+)", text),
                        [line.strip() for line in text.splitlines()
                         if line.strip().startswith("- GL-")])
            self.assertEqual(tokens(ROOT / "docs/en/docs"), tokens(KOREAN / "docs"), rel)
        overview = (KOREAN / "docs/interface_guide/system_overview.md").read_text(encoding="utf-8")
        self.assertIn("](scheduled_tasks.md)", overview)
        self.assertIn('![시스템 개요, LED](https://static.gl-inet.com/docs/router/en/4/'
                      'interface_guide/system_overview/led.png){class="glboxshadow gl-70-desktop"}',
                      overview)
        accel = (KOREAN / "docs/interface_guide/hardware_acceleration.md").read_text(encoding="utf-8")
        self.assertIn("](network_acceleration.md)", accel)
        for term in ("netfilter/iptables/nftables", "qdisc", "cake/fq_codel", "SoC/NIC"):
            self.assertIn(term, accel)
        redirects = next(p["redirects"] for p in config(KOREAN / "mkdocs.yml")["plugins"]
                         if isinstance(p, dict) and "redirects" in p)["redirect_maps"]
        for name in ("system_overview", "hardware_acceleration"):
            self.assertEqual(f"interface_guide/{name}.md", redirects[f"tutorials/{name}.md"])

    def test_dpi_and_content_filter_keep_source_models_links_and_ui(self):
        for rel in ("interface_guide/dpi_engine.md", "interface_guide/content_filter.md"):
            def tokens(root):
                text = (root / rel).read_text(encoding="utf-8")
                return (sorted(match.group(1) for pattern in i18n_check.LINK_RES
                               for match in pattern.finditer(text)),
                        re.findall(r"\{#([^}]+)\}", text),
                        re.findall(r"`([^`]+)`", text),
                        re.findall(r"v\d+(?:\.\d+)*", text),
                        re.findall(r"\{class=[^}]+\}", text),
                        [line.strip() for line in text.splitlines()
                         if line.strip().startswith("- GL-")])
            self.assertEqual(tokens(ROOT / "docs/en/docs"), tokens(KOREAN / "docs"), rel)
        dpi = (KOREAN / "docs/interface_guide/dpi_engine.md").read_text(encoding="utf-8")
        self.assertIn("](upgrade.md)", dpi)
        self.assertIn("**Enable DPI Engine**", dpi)
        self.assertIn("**DPI Engine Version Center**", dpi)
        filtering = (KOREAN / "docs/interface_guide/content_filter.md").read_text(encoding="utf-8")
        for literal in ("10000", "192.168.8.0/24", "192.168.10.10", "google.com",
                        "**Select All**", "**Confirm**", "**Game**"):
            self.assertIn(literal, filtering)
        redirects = next(p["redirects"] for p in config(KOREAN / "mkdocs.yml")["plugins"]
                         if isinstance(p, dict) and "redirects" in p)["redirect_maps"]
        self.assertEqual("interface_guide/dpi_engine.md", redirects["interface_guide/dpi_license.md"])

    def test_overlay_networks_keep_models_routes_images_ui_and_redirects(self):
        for rel in ("interface_guide/tailscale.md", "interface_guide/zerotier.md"):
            def tokens(root):
                text = (root / rel).read_text(encoding="utf-8")
                return (sorted(match.group(1) for pattern in i18n_check.LINK_RES
                               for match in pattern.finditer(text)),
                        re.findall(r"\{#([^}]+)\}", text),
                        sorted(re.findall(r"`([^`]+)`", text)),
                        re.findall(r"v\d+(?:\.\d+)*", text),
                        re.findall(r"\{class=[^}]+\}", text),
                        re.findall(r"\*\*([^*]+)\*\*", text),
                        [line.strip() for line in text.splitlines()
                         if line.strip().startswith("- GL-")])
            # Ignore translated bold prose (Note/Tips) while preserving actual UI labels.
            en = tokens(ROOT / "docs/en/docs")
            ko = tokens(KOREAN / "docs")
            self.assertEqual(en[:5] + en[6:], ko[:5] + ko[6:], rel)
            for label in en[5]:
                if label not in ("Note", "Tips", "Tip", "Step 1", "Leo-Desktop", "GL-MT2500", "Troubleshooting", "custom exit node"):
                    self.assertIn("**" + label + "**", (KOREAN / "docs" / rel).read_text(encoding="utf-8"), rel)
        tail = (KOREAN / "docs/interface_guide/tailscale.md").read_text(encoding="utf-8")
        for literal in ("0.0.0.0/0", "::/0", "8.8.8.8", "100.115.61.35", "100.113.50.89",
                        "192.168.29.0/24", "192.168.8.0/24", "](#ip-masquerading)"):
            self.assertIn(literal, tail)
        self.assertIn("\n**팁**: 노드 인증 키가 만료되어 연결이 끊기는 것을 방지하려면 "
                      "출구 노드의 키 만료를 비활성화하는 것이 좋습니다.\n", tail)
        zero = (KOREAN / "docs/interface_guide/zerotier.md").read_text(encoding="utf-8")
        for literal in ("Personal", "Essential", "Scale", "2025", "10", "16",
                        "192.168.29.0/24", "192.168.8.0/24"):
            self.assertIn(literal, zero)
        redirects = next(p["redirects"] for p in config(KOREAN / "mkdocs.yml")["plugins"]
                         if isinstance(p, dict) and "redirects" in p)["redirect_maps"]
        self.assertEqual("interface_guide/tailscale.md", redirects["tutorials/tailscale.md"])
        self.assertEqual("interface_guide/zerotier.md", redirects["tutorials/zerotier.md"])

    def test_tor_keeps_source_tokens_model_markers_and_legacy_redirect(self):
        rel = "interface_guide/tor.md"
        def tokens(root):
            text = (root / rel).read_text(encoding="utf-8")
            return (sorted(match.group(1) for pattern in i18n_check.LINK_RES
                           for match in pattern.finditer(text)),
                    re.findall(r"\{#([^}]+)\}", text),
                    re.findall(r"v\d+(?:\.\d+)*", text),
                    re.findall(r"\{class=[^}]+\}", text),
                    [line.strip() for line in text.splitlines()
                     if line.strip().startswith(("- GL-", "- *GL-"))])
        self.assertEqual(tokens(ROOT / "docs/en/docs"), tokens(KOREAN / "docs"))
        text = (KOREAN / "docs" / rel).read_text(encoding="utf-8")
        for literal in ("**gl-sdk4-ui-torview**", "**Custom Exit Nodes**", "TCP", "UDP",
                        "IPv6", "AdGuard Home", "](#manual-install)"):
            self.assertIn(literal, text)
        redirects = next(p["redirects"] for p in config(KOREAN / "mkdocs.yml")["plugins"]
                         if isinstance(p, dict) and "redirects" in p)["redirect_maps"]
        self.assertEqual(rel, redirects["tutorials/tor.md"])

    def test_data_statistics_keeps_source_structure_and_storage_intervals(self):
        rel = "interface_guide/data_statistics.md"
        def tokens(root):
            text = (root / rel).read_text(encoding="utf-8")
            return (sorted(match.group(1) for pattern in i18n_check.LINK_RES
                           for match in pattern.finditer(text)),
                    re.findall(r"\{#([^}]+)\}", text),
                    re.findall(r"v\d+(?:\.\d+)*", text),
                    [line.strip() for line in text.splitlines()
                     if line.strip().startswith("- GL-")])
        self.assertEqual(tokens(ROOT / "docs/en/docs"), tokens(KOREAN / "docs"))
        text = (KOREAN / "docs" / rel).read_text(encoding="utf-8")
        self.assertEqual(2, text.count("15초마다 RAM"))
        self.assertEqual(2, text.count("1시간마다 플래시"))
        for anchor in ("data-storage-rules_1", "switch-time-range_1", "clear-statistics_1"):
            self.assertIn("{#" + anchor + "}", text)
        for url in tokens(KOREAN / "docs")[0]:
            self.assertIn(anchors.resolve_target(rel, url.partition("#")[0]), (None, rel))

    def test_client_management_prerequisites_keep_source_invariants(self):
        for rel in ("interface_guide/clients.md", "interface_guide/network_acceleration.md",
                    "interface_guide/plugins.md"):
            def tokens(root):
                text = (root / rel).read_text(encoding="utf-8")
                urls = sorted(match.group(1) for pattern in i18n_check.LINK_RES
                              for match in pattern.finditer(text))
                return (urls, re.findall(r"\{#([^}]+)\}", text),
                        re.findall(r"`([^`]+)`", text))
            self.assertEqual(tokens(ROOT / "docs/en/docs"), tokens(KOREAN / "docs"), rel)
        def model_rows(root):
            text = (root / "interface_guide/network_acceleration.md").read_text(encoding="utf-8")
            return [line.strip() for line in text.splitlines() if line.strip().startswith("- GL-")]
        self.assertEqual(model_rows(ROOT / "docs/en/docs"), model_rows(KOREAN / "docs"))

    def test_network_batch_links_match_source_and_use_existing_targets(self):
        for rel in ("interface_guide/firewall.md", "interface_guide/port_forwarding.md",
                    "interface_guide/ipv6.md"):
            def urls(root):
                text = (root / rel).read_text(encoding="utf-8")
                return sorted(match.group(1) for pattern in i18n_check.LINK_RES
                              for match in pattern.finditer(text))
            self.assertEqual(urls(ROOT / "docs/en/docs"), urls(KOREAN / "docs"), rel)
        entries = (
            ("interface_guide/wireguard_server.md", "ipv6.md", "ipv6"),
            ("tutorials/how_to_set_up_port_forwarding.md",
             "../interface_guide/port_forwarding.md", "port_forwarding"),
            ("tutorials/how_to_check_if_isp_assigns_you_a_public_ip_address.md",
             "../interface_guide/port_forwarding.md", "port_forwarding"),
        )
        for rel, target, slug in entries:
            text = (KOREAN / "docs" / rel).read_text(encoding="utf-8")
            self.assertIn("](" + target + ")", text)
            self.assertNotIn("https://docs.gl-inet.com/router/en/4/interface_guide/" + slug + "/", text)
        port = (KOREAN / "docs/interface_guide/port_forwarding.md").read_text(encoding="utf-8")
        self.assertIn("{#port-forwarding_1}", port)

    def test_recovery_entry_points_stay_local(self):
        setup = (KOREAN / "docs/faq/first_time_setup.md").read_text(encoding="utf-8")
        self.assertEqual(2, setup.count("](cannot_access_web_admin_panel.md)"))
        self.assertNotIn("https://docs.gl-inet.com/router/en/4/faq/cannot_access_web_admin_panel/", setup)
        home = Links()
        home.feed((KOREAN / "overrides/home.html").read_text(encoding="utf-8"))
        self.assertIn("faq/debrick/", home.hrefs)
        self.assertNotIn("https://docs.gl-inet.com/router/en/4/faq/debrick/", home.hrefs)
        reset = (KOREAN / "docs/faq/repair_network_or_reset_firmware.md").read_text(encoding="utf-8")
        recovery = (KOREAN / "docs/faq/debrick.md").read_text(encoding="utf-8")
        self.assertIn("U-Boot 복구 모드", reset)
        self.assertIn("U-Boot 복구 모드", recovery)
        self.assertNotIn("U-Boot 안전 모드", reset)

    def test_reset_video_attributes_match_source_and_titles_are_localized(self):
        class Frames(HTMLParser):
            def __init__(self):
                super().__init__()
                self.frames = []

            def handle_starttag(self, tag, attrs):
                if tag == "iframe":
                    self.frames.append(dict(attrs))

        for rel, expected_count in (("interface_guide/reset_firmware.md", 2),
                                    ("faq/debrick.md", 1),
                                    ("faq/repair_network_or_reset_firmware.md", 2)):
            with self.subTest(rel=rel):
                parsed = []
                for root in (ROOT / "docs/en/docs", KOREAN / "docs"):
                    parser = Frames()
                    parser.feed((root / rel).read_text(encoding="utf-8"))
                    parsed.append(parser.frames)
                self.assertEqual(expected_count, len(parsed[0]))
                self.assertEqual(len(parsed[0]), len(parsed[1]))
                for source, target in zip(*parsed):
                    self.assertEqual("YouTube 동영상 플레이어", target.pop("title"))
                    source.pop("title")
                    self.assertEqual(source, target)

    def test_language_selector_uses_standard_page_aware_links(self):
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
                self.assertIn("/router/en/4/" + page_url, html.hrefs)
                self.assertIn("/router/ko/4/" + page_url, html.hrefs)
                self.assertTrue(all(url.startswith("/router/") for url in html.hrefs))
        # 404 templates lack the page-aware context; their home fallback also works.
        html = Links()
        html.feed(env.get_template("partials/alternate.html").render(**context))
        self.assertIn("/router/en/4/", html.hrefs)
        self.assertIn("/router/ko/4/", html.hrefs)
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
