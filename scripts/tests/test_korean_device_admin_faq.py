"""Korean device-management FAQ fidelity without navigation requirements."""
from pathlib import Path
import re
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import i18n_check

ROOT = Path(__file__).resolve().parents[2]
PAGES = ("what_is_luci.md", "where_to_find_the_device_id_mac_sn.md",
         "how_to_add_brume2_into_app.md")


def text(lang, name):
    return (ROOT / f"docs/{lang}/docs/faq" / name).read_text(encoding="utf-8")


class KoreanDeviceAdminFaqTests(unittest.TestCase):
    def test_structure_resources_ui_and_identifiers(self):
        for name in PAGES:
            en, ko = text("en", name), text("ko", name)
            with self.subTest(page=name):
                for pattern in (r"\{#[^}]+\}", r"\{(?:class|target)=[^}]+\}",
                                r"(?m)^\d+\.", r"(?m)^---$"):
                    self.assertEqual(re.findall(pattern, en), re.findall(pattern, ko))
                for pattern in i18n_check.LINK_RES:
                    self.assertEqual([m.group(1) for m in pattern.finditer(en)],
                                     [m.group(1) for m in pattern.finditer(ko)])
                self.assertEqual([x for x in re.findall(r"\*\*([^*]+)\*\*", en) if x != "Topology"],
                                 [x for x in re.findall(r"\*\*([^*]+)\*\*", ko) if x != "네트워크 구성"])
                # Translate descriptive alts; keep model names in body exact.
                body_en = re.sub(r"!\[[^\]]*\]", "![]", en)
                body_ko = re.sub(r"!\[[^\]]*\]", "![]", ko)
                self.assertEqual(re.findall(r"GL-[A-Z0-9]+", body_en),
                                 re.findall(r"GL-[A-Z0-9]+", body_ko))

    def test_ownership_identifiers_and_topology_conditions(self):
        luci = text("ko", PAGES[0])
        self.assertIn("GL.iNet은 LuCI의 유지 관리를 담당하지 않습니다", luci)
        self.assertIn("웹 관리 패널의 비밀번호와 동일", luci)
        self.assertIn("SYSTEM -> Advanced Settings", luci)
        device = text("ko", PAGES[1])
        for value in ("E4:95:6E:40:DB:A1", "hh0dba1", "7c0be4bb45d96057"):
            self.assertEqual(2, device.count(value))
        self.assertIn("DDNS의 처음 7자리", device)
        self.assertIn("SYSTEM -> Overview", device)
        app = text("ko", PAGES[2])
        secondary, main = app.split("## Brume 2를 메인 라우터로 사용하는 경우")
        self.assertEqual(2, secondary.count("**80**번 포트"))
        self.assertNotIn("**80**번 포트", main)
        self.assertIn("일부 이전 모델에서는 **Firewall**", secondary)
        self.assertIn("메인 라우터의 Wi-Fi", secondary)
        self.assertIn("Access Point 모드", main)
        self.assertIn("연결되어 있지 않다면 보조 라우터의 Wi-Fi에 다시 연결", main)


if __name__ == "__main__":
    unittest.main()
