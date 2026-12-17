"""Korean legacy upgrade instructions retain warnings and image choices."""
from pathlib import Path
import re
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import i18n_check

ROOT = Path(__file__).resolve().parents[2]
PAGE = 'docs/faq/upgrade_to_4.md'


def text(lang):
    return (ROOT / 'docs' / lang / PAGE).read_text(encoding='utf-8')


class KoreanLegacyUpgradeFaqTests(unittest.TestCase):
    def test_structure_resources_versions_models_and_ui(self):
        en, ko = text('en'), text('ko')
        for pattern in (r'\{#[^}]+\}', r'\{(?:class|target)=[^}]+\}',
                        r'(?m)^[ \t]*\d+\.', r'(?m)^---$',
                        r'v?[34]\.x', r'GL-[A-Z0-9]+'):
            self.assertEqual(re.findall(pattern, en), re.findall(pattern, ko))
        for pattern in (*i18n_check.LINK_RES, *i18n_check.IMAGE_RES):
            self.assertEqual([m.group(1) for m in pattern.finditer(en)],
                             [m.group(1) for m in pattern.finditer(ko)])
        for label in ('Upgrade', 'Local Upgrade'):
            self.assertEqual(en.count(f'**{label}**'), ko.count(f'**{label}**'))

    def test_obsolete_notice_warnings_and_distinct_images(self):
        ko = text('ko')
        for phrase in ('더 이상 유지 관리되지 않습니다',
                       '설정을 유지하지 마세요', '불안정한 동작이 발생할 수',
                       '중요한 설정을 백업', '메시 기능을 지원하지 않습니다'):
            self.assertIn(phrase, ko)
        local, uboot = ko.split('## 방법 2.', 1)
        for phrase in ('3.x 계열의 최신 안정 버전', '일반 업그레이드용 펌웨어',
                       '4.x 펌웨어는 3.x 펌웨어와 호환되지 않습니다',
                       '설정을 **유지하지 마세요**'):
            self.assertIn(phrase, local)
        self.assertIn('U-Boot용 펌웨어', uboot)
        self.assertNotIn('일반 업그레이드용 펌웨어', uboot)
        self.assertNotIn('**U-Boot용 펌웨어', local)


if __name__ == '__main__':
    unittest.main()
