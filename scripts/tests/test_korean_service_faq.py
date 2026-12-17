"""Korean service FAQ structure, literal UI and data-loss safeguards."""
from pathlib import Path
import re
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import i18n_check

ROOT = Path(__file__).resolve().parents[2]
PAGES = ('how_to_make_wifi_calling_work_on_opal.md', 'macos_cannot_write_samba.md',
         'use_https_for_adh.md')


def text(lang, page):
    return (ROOT / f'docs/{lang}/docs/faq' / page).read_text(encoding='utf-8')


class KoreanServiceFaqTests(unittest.TestCase):
    def test_structure_resources_and_literal_values(self):
        for page in PAGES:
            en, ko = text('en', page), text('ko', page)
            with self.subTest(page=page):
                for pattern in (r'\{#[^}]+\}', r'\{(?:class|target)=[^}]+\}',
                                r'(?m)^[ \t]*\d+\.', r'(?m)^---$',
                                r'(?m)^[ \t]*!!! [A-Za-z]+', r'`[^`\n]+`'):
                    self.assertEqual(re.findall(pattern, en), re.findall(pattern, ko))
                for pattern in (*i18n_check.LINK_RES, *i18n_check.IMAGE_RES):
                    self.assertEqual([m.group(1) for m in pattern.finditer(en)],
                                     [m.group(1) for m in pattern.finditer(ko)])
                # Descriptive alts may use translated ordinals. Never change
                # numeric values in body, paths, IDs, or image resources.
                en = re.sub(r'!\[[^\]]*\]', '![]', en)
                ko = re.sub(r'!\[[^\]]*\]', '![]', ko)
                self.assertEqual(re.findall(r'\d+(?:\.\d+)*', en),
                                 re.findall(r'\d+(?:\.\d+)*', ko))

    def test_literal_samba_errors_commands_and_ui(self):
        en, ko = text('en', PAGES[1]), text('ko', PAGES[1])
        for error in re.findall(r'"The operation[^"\n]+"', en):
            self.assertIn(error, ko)
        for value in ('cp -X file-name', 'cp -rX folder-name', 'Read/Write',
                      'Finder', 'Disk Utility', 'First Aid', 'Run',
                      'MS-DOS (FAT)', 'System Settings', 'Software Update', '!@#'):
            self.assertEqual(en.count(value), ko.count(value))

    def test_opal_and_https_ui_and_endpoints(self):
        for index, values in ((0, ('SYSTEM -> Upgrade', '**NETWORK**', '**Network Acceleration**')),
                              (2, ('/etc/nginx/nginx.cer', '/etc/nginx/nginx.key',
                                   'APPLICATIONS -> AdGuard Home', '**Settings Page**',
                                   'Settings -> Encryption settings', 'Enable Encryption',
                                   '3001', '**192.168.8.1**', '**192.168.8.1:3001**'))):
            en, ko = text('en', PAGES[index]), text('ko', PAGES[index])
            for value in values:
                self.assertEqual(en.count(value), ko.count(value), value)

    def test_data_loss_and_troubleshooting_conditions(self):
        samba = text('ko', PAGES[1])
        for phrase in ('일부 macOS 기기', '발생할 수 있습니다', '리소스 포크, 메타데이터',
                       '모든 외부 장치를 분리한 후 30초', '먼저 꺼내기를 수행한 후',
                       '10초 동안', '포맷하면 모든 파일이 삭제됩니다',
                       '포맷하면 드라이브의 데이터가 모두 삭제되므로',
                       '먼저 모든 데이터를 백업', 'ext4는 주로 Linux',
                       'Windows 운영 체제와 호환되지 않을 수', '인식하지 못하거나',
                       '파일을 쓰지 못하는'):
            self.assertIn(phrase, samba)
        opal = text('ko', PAGES[0])
        self.assertIn('경험과 고객 피드백에 따르면', opal)
        self.assertIn('펌웨어를 업그레이드한 후', opal)
        self.assertIn('## 네트워크 가속 비활성화', opal)
        self.assertIn('SSL 인증서를 발급받거나 자체 서명 SSL 인증서를 사용',
                      text('ko', PAGES[2]))


if __name__ == '__main__':
    unittest.main()
