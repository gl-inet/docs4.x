"""Content-only Korean firmware FAQ safeguards, independent of navigation."""
from pathlib import Path
import re
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import i18n_check

ROOT = Path(__file__).resolve().parents[2]
PAGES = ("how_to_download_firmware.md", "stuck_on_installing_during_firmware_update.md",
         "stuck_on_rebooting_during_firmware_reboot.md", "stuck_on_reverting_during_firmware_reset.md")


class KoreanFirmwareFaqTests(unittest.TestCase):
    def test_structure_links_images_and_technical_values(self):
        for name in PAGES:
            en = (ROOT / "docs/en/docs/faq" / name).read_text(encoding="utf-8")
            ko = (ROOT / "docs/ko/docs/faq" / name).read_text(encoding="utf-8")
            with self.subTest(page=name):
                for pattern in (r"\{#[^}]+\}", r"\{(?:class|target)=[^}]+\}",
                                r"`[^`]+`", r'"(?:Installing|Rebooting|Reverting)"',
                                r"(?m)^\d+\.", r"(?m)^---$",
                                r"(?<![A-Za-z0-9])\d+(?:[./-]\d+)*(?![A-Za-z0-9])"):
                    self.assertEqual(re.findall(pattern, en), re.findall(pattern, ko))
                for pattern in i18n_check.LINK_RES:
                    self.assertEqual([m.group(1) for m in pattern.finditer(en)],
                                     [m.group(1) for m in pattern.finditer(ko)])
                self.assertIn("궁금한 점이 더 있나요?", ko)

    def test_distinct_wait_times_and_success_destinations(self):
        for name, minutes, destination in (
                (PAGES[2], "5", "로그인 페이지"), (PAGES[3], "10", "설정 가이드")):
            ko = (ROOT / "docs/ko/docs/faq" / name).read_text(encoding="utf-8")
            with self.subTest(page=name):
                self.assertIn(f"최소 {minutes}분", ko)
                self.assertIn(f"{minutes}분이 지나도", ko)
                self.assertIn("30초", ko)
                self.assertEqual(3, ko.count(destination))
                self.assertIn("해결되었다면 나머지 단계는 건너뛰세요", ko)
        download = (ROOT / "docs/ko/docs/faq" / PAGES[0]).read_text(encoding="utf-8")
        for label in ("**Stable:**", "**Beta**", "**Snapshot**", "**Download**"):
            self.assertIn(label, download)
        self.assertEqual(2, download.count("일부 라우터 모델에서만 제공"))


if __name__ == "__main__":
    unittest.main()
