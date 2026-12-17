"""Korean WAN FAQ source fidelity, independent of navigation membership."""
from pathlib import Path
import re
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import i18n_check

ROOT = Path(__file__).resolve().parents[2]
PAGES = ("change_wan_to_lan.md", "connect_glinetrouter_to_starlink.md",
         "no_internet_after_replacing_the_old_router_with_glinet.md",
         "how_to_resolve_a_subnet_conflict.md",
         "do_i_have_to_configure_ethernet_wan_when_using_vpn.md")


def text(lang, name):
    return (ROOT / f"docs/{lang}/docs/faq" / name).read_text(encoding="utf-8")


class KoreanWanFaqTests(unittest.TestCase):
    def test_source_structure_images_links_values_and_ui(self):
        for name in PAGES:
            en, ko = text("en", name), text("ko", name)
            with self.subTest(page=name):
                for pattern in (r"\{#[^}]+\}", r"\{(?:class|target)=[^}]+\}",
                                r"`[^`]+`", r"(?m)^\d+\.", r"(?m)^---$"):
                    self.assertEqual(re.findall(pattern, en), re.findall(pattern, ko))
                # Descriptive alts such as "ethernet port 1" are translated;
                # technical values in the body, IDs and URLs stay exact.
                numeric = r"(?<![A-Za-z0-9])\d+(?:[./-]\d+)*(?![A-Za-z0-9])"
                en_values = re.sub(r"!\[[^\]]*\]", "![]", en)
                ko_values = re.sub(r"!\[[^\]]*\]", "![]", ko)
                self.assertEqual(re.findall(numeric, en_values), re.findall(numeric, ko_values))
                for pattern in i18n_check.LINK_RES:
                    self.assertEqual([m.group(1) for m in pattern.finditer(en)],
                                     [m.group(1) for m in pattern.finditer(ko)])
                # Note and Topology are prose labels, not firmware UI wording.
                source = re.findall(r"\*\*([^*]+)\*\*", en)
                target = re.findall(r"\*\*([^*]+)\*\*", ko)
                self.assertEqual([x for x in source if x not in ("Note", "Topology")],
                                 [x for x in target if x not in ("참고", "네트워크 구성도")])

    def test_wan_restart_warning_and_conditional_instructions(self):
        ports = text("ko", PAGES[0])
        self.assertEqual(2, ports.count("RESET 버튼을 4초 동안 눌러 WAN 인터페이스를 다시 시작"))
        self.assertEqual(2, ports.count("Wi-Fi 연결이 일시적으로 끊어질 수 있습니다"))
        self.assertEqual(3, ports.count("WAN 포트에는 아무것도 연결하지 마세요"))
        self.assertIn("지원하는 경우", text("ko", PAGES[1]))
        self.assertIn("비활성화하세요", text("ko", PAGES[1]))
        replaced = text("ko", PAGES[2])
        self.assertIn("**MAC binding**", replaced)
        self.assertIn("것일 수 있습니다", replaced)
        self.assertIn("30분 동안 기다린 후", replaced)
        self.assertIn("페이지가 자동으로 이동하지 않으면", text("ko", PAGES[3]))
        vpn = text("ko", PAGES[4])
        self.assertIn("어떤 WAN 연결 방식이든", vpn)
        self.assertIn("LAN과 WLAN 모두", vpn)


if __name__ == "__main__":
    unittest.main()
