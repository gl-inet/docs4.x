"""Content-only Korean connectivity FAQ safeguards; no navigation requirement."""
from pathlib import Path
import re
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import i18n_check

ROOT = Path(__file__).resolve().parents[2]
PAGES = ("cannot_scan_android_5g_hotspot.md", "cannot_scan_iphone_5g_hotspot.md",
         "iphone_tethering_fail.md", "internet_connection_troubleshooting.md")


class KoreanConnectivityFaqTests(unittest.TestCase):
    def test_source_structure_images_values_and_ui_are_preserved(self):
        for name in PAGES:
            en = (ROOT / "docs/en/docs/faq" / name).read_text(encoding="utf-8")
            ko = (ROOT / "docs/ko/docs/faq" / name).read_text(encoding="utf-8")
            with self.subTest(page=name):
                # Preserve the English UI wording, including MAC binding.
                # Korean may place a parent UI label before its child in prose.
                self.assertEqual(sorted(re.findall(r"\*\*([^*]+)\*\*", en)),
                                 sorted(re.findall(r"\*\*([^*]+)\*\*", ko)))
                for pattern in (r"\{#[^}]+\}", r"\{class=[^}]+\}",
                                r"(?<![A-Za-z0-9])\d+(?:[./-]\d+)*(?![A-Za-z0-9])"):
                    self.assertEqual(re.findall(pattern, en), re.findall(pattern, ko))
                for pattern in i18n_check.LINK_RES:
                    self.assertEqual([m.group(1) for m in pattern.finditer(en)],
                                     [m.group(1) for m in pattern.finditer(ko)])

    def test_isp_table_keeps_provider_order_protocols_and_vlan_values(self):
        def rows(lang):
            text = (ROOT / f"docs/{lang}/docs/faq/internet_connection_troubleshooting.md").read_text(encoding="utf-8")
            return [[cell.strip() for cell in line.split("|")[1:-1]]
                    for line in text.splitlines() if line.startswith("|")][2:]
        en, ko = rows("en"), rows("ko")
        self.assertEqual(len(en), len(ko))
        for source, target in zip(en, ko):
            with self.subTest(isp=source[1]):
                self.assertEqual(6, len(target))
                # NBN is the name; its parenthetical scope is explanatory prose.
                expected_provider = source[1].replace("(various ISPs)", "(여러 ISP)")
                self.assertEqual(expected_provider, target[1])
                self.assertEqual(re.findall(r"N/A|\d+", source[3]),
                                 re.findall(r"N/A|\d+", target[3]))
                for pattern in (r"\d+", r"DHCP|PPPoE|IPoE|IPTV|VoIP|VLAN|EAP|MAP-E|DS-Lite|ONT|BBIX|IP Passthrough"):
                    self.assertEqual(re.findall(pattern, "|".join(source[2:])),
                                     re.findall(pattern, "|".join(target[2:])))


if __name__ == "__main__":
    unittest.main()
