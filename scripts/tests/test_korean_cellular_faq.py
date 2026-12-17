"""Fidelity checks for Korean eSIM, EE SIM and affected-batch notices."""
from pathlib import Path
import re
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import i18n_check

ROOT = Path(__file__).resolve().parents[2]
PAGES = (
    'esim_profile_installation_failed.md',
    'problem_notification_and_solutions_for_x3000_x2000_failure_to_work_with_ee_sim_cards.md',
    'problem_notification_for_mt2500_x3000_xe3000.md',
)


def text(lang, page):
    return (ROOT / f'docs/{lang}/docs/faq' / page).read_text(encoding='utf-8')


class KoreanCellularFaqTests(unittest.TestCase):
    def test_structure_links_images_code_and_technical_values(self):
        for page in PAGES:
            en, ko = text('en', page), text('ko', page)
            with self.subTest(page=page):
                for pattern in (r'\{#[^}]+\}', r'\{(?:class|target)=[^}]+\}',
                                r'(?m)^[ \t]*\d+\.', r'(?m)^---$',
                                r'```[\s\S]*?```', r'`[^`\n]+`',
                                r'GL-[A-Z0-9]+', r'uboot-[^\]\s]+\.bin'):
                    self.assertEqual(re.findall(pattern, en), re.findall(pattern, ko))
                for pattern in i18n_check.LINK_RES:
                    self.assertEqual([m.group(1) for m in pattern.finditer(en)],
                                     [m.group(1) for m in pattern.finditer(ko)])
                # Descriptive image labels are translated; their resources and
                # attributes above remain exact. Table dimensions stay aligned.
                self.assertEqual([line.count('|') for line in en.splitlines() if line.lstrip().startswith('|')],
                                 [line.count('|') for line in ko.splitlines() if line.lstrip().startswith('|')])

    def test_literal_esim_ui_dns_and_at_commands(self):
        en, ko = text('en', PAGES[0]), text('ko', PAGES[0])
        for label in ('NETWORK', 'DNS', 'Manual DNS', 'Apply', 'LPA:'):
            self.assertEqual(en.count(f'**{label}**'), ko.count(f'**{label}**'))
        for value in ('8.8.8.8', '8.8.4.4', '1.1.1.1', '1.0.0.1', 'Smarty', 'AdGuard Home'):
            self.assertEqual(en.count(value), ko.count(value))
        ee = text('ko', PAGES[1])
        for value in ('AT+CGDCONT=1,"IP","User_APN"', 'AT+CFUN=0', 'AT+CFUN=1',
                      '"User_APN"', '"everywhere"', '**Modem AT Command**'):
            self.assertIn(value, ee)
        self.assertEqual(1, ee.count('AT+CFUN=0'))

    def test_notice_dates_browser_and_model_order(self):
        notice = text('ko', PAGES[2])
        for date in ('2026년 11월 11일', '2025년 7월 1일', '2025년 3월 26일'):
            self.assertIn(date, notice)
        for browser in ('Chrome', 'Microsoft Edge', 'Mozilla/Firefox'):
            self.assertIn(browser, notice)
        self.assertEqual(['GL-MT2500', 'GL-X3000', 'GL-XE3000'],
                         re.findall(r'^## (GL-[A-Z0-9]+)', notice, re.M))
        self.assertIn('2025년 6월 17일', text('ko', PAGES[1]))

    def test_conditions_and_safety_qualifiers(self):
        esim = text('ko', PAGES[0])
        for phrase in ('사용할 수 있고 활성화되어 있다면', '대부분의 eSIM 프로필은 한 번만',
                       '여러 기기에서 활성화할 수 없습니다', '만료되었다면 새 코드를 발급',
                       '확인 코드가 필요한지', '이미 시도한 문제 해결 방법(있는 경우)'):
            self.assertIn(phrase, esim)
        ee = text('ko', PAGES[1])
        for phrase in ('일부 EE SIM 카드는 IPv4 프로토콜만', 'IPv4와 IPv6를 동시에',
                       '셀룰러 연결을 시작한 후', '순서대로', '일반적으로',
                       '재시작할 때마다', '이전 펌웨어에서는'):
            self.assertIn(phrase, ee)
        notice = text('ko', PAGES[2])
        header, historical = notice.split('**게시일:', 1)
        for phrase in ('특정 생산 배치의 기기에만', '이후(당일 포함)', '가능성이 높으며',
                       '변경 작업을 하기 전에', '영향을 받는 생산 배치에만 적용'):
            self.assertIn(phrase, header)
        for phrase in ('두 업그레이드 절차 모두 필수', '생략해서는 안 됩니다',
                       '이미 설치되어 있다면', '건너뛰어도 됩니다',
                       'Mozilla/Firefox는 사용하지 마세요', '무상으로 1년',
                       '업그레이드 후에도 문제가 지속되면', '새 제품으로 무상 교체'):
            self.assertIn(phrase, historical)


if __name__ == '__main__':
    unittest.main()
