"""Auditable literal-field regression coverage, independent of Korean phrasing.

This intentionally does not prove translated warnings/conditions or firmware
claims. i18n_check/anchors and active-site tests own structural and link policy.
Unchanged translations awaiting scheduled sync use their verified cached English
baseline. Edited, synced and unrecorded targets still use current English.
"""
import json
from pathlib import Path
import subprocess
import tempfile
import unittest
from unittest.mock import patch

from doc_fidelity import Table, compare, fidelity_source, model_rows, sections
import translation_delta

ROOT = Path(__file__).resolve().parents[2]
# Historical FAQ scope; no launch dates, model inventories or expected counts.
FAQ = """
esim_profile_installation_failed
problem_notification_and_solutions_for_x3000_x2000_failure_to_work_with_ee_sim_cards
problem_notification_for_mt2500_x3000_xe3000
cannot_scan_android_5g_hotspot cannot_scan_iphone_5g_hotspot iphone_tethering_fail
internet_connection_troubleshooting what_is_luci where_to_find_the_device_id_mac_sn
how_to_add_brume2_into_app how_to_download_firmware
stuck_on_installing_during_firmware_update stuck_on_rebooting_during_firmware_reboot
stuck_on_reverting_during_firmware_reset upgrade_to_4
how_to_make_wifi_calling_work_on_opal macos_cannot_write_samba use_https_for_adh
change_wan_to_lan connect_glinetrouter_to_starlink
no_internet_after_replacing_the_old_router_with_glinet how_to_resolve_a_subnet_conflict
do_i_have_to_configure_ethernet_wan_when_using_vpn
""".split()
# Actual literal UI/command/error fields only: never all bold text. Bold wrappers
# distinguish e.g. the Stable UI label from the translatable adjective in prose.
LITERALS = {
    'esim_profile_installation_failed': ('**NETWORK**', '**DNS**', '**Manual DNS**', '**Apply**', '**LPA:**'),
    'problem_notification_and_solutions_for_x3000_x2000_failure_to_work_with_ee_sim_cards':
        ('**Modem AT Command**', '"User_APN"', '"everywhere"', 'INTERNET -> Cellular'),
    'what_is_luci': ('SYSTEM', 'Advanced Settings', '**Go To LuCI**'),
    'where_to_find_the_device_id_mac_sn': ('SYSTEM -> Overview',),
    'how_to_add_brume2_into_app': ('**80**', '**Firewall**'),
    'how_to_download_firmware': ('**Stable:**', '**Beta**', '**Snapshot**', '**Download**'),
    'stuck_on_installing_during_firmware_update': ('"Installing"',),
    'stuck_on_rebooting_during_firmware_reboot': ('"Rebooting"',),
    'stuck_on_reverting_during_firmware_reset': ('"Reverting"',),
    'upgrade_to_4': ('**Upgrade**', '**Local Upgrade**'),
    'macos_cannot_write_samba': ('cp -X file-name', 'cp -rX folder-name', 'Read/Write',
        'Finder', 'Disk Utility', 'First Aid', 'Run', 'MS-DOS (FAT)', 'System Settings',
        'Software Update', '!@#'),
    'how_to_make_wifi_calling_work_on_opal': ('SYSTEM -> Upgrade', '**NETWORK**', '**Network Acceleration**'),
    'use_https_for_adh': ('APPLICATIONS -> AdGuard Home', '**Settings Page**',
        'Settings -> Encryption settings', 'Enable Encryption', '3001'),
    'internet_connection_troubleshooting': ('**INTERNET**', '**Ethernet**', '**NETWORK**',
        '**Ethernet Port**', '**Port Management**', '**Clone**', '**Manual**', '**Apply**',
        '**Modify**', '**PPPoE username**', '**PPPoE password**', '**VLAN ID**', '**MAC binding**'),
    'no_internet_after_replacing_the_old_router_with_glinet': ('**MAC binding**',),
    'adguardhome': ('**AdGuard Home Handle Client Requests**', 'dnsmasq'),
    'help': ('Upload System Log', 'Upload Debug Info'),
    'sqm': ('**Cake Autorate**', '**Concurrent Probes**', '**Reset to Default**'),
    'qos': ('**Mbps**', '**MB/s**', '1 - 10000'),
    'how_to_set_up_urban_shield_vpn_on_glinet_router': ('**Save And Continue**', '**Go Renew**'),
    'hardware_acceleration': ('netfilter/iptables/nftables', 'qdisc', 'cake/fq_codel', 'SoC/NIC'),
    'dpi_engine': ('**Enable DPI Engine**', '**DPI Engine Version Center**'),
    'content_filter': ('**Select All**', '**Confirm**', '**Game**', 'google.com'),
    'tailscale': tuple(f'**{label}**' for label in (
        'APPLICATIONS', 'Tailscale', 'Apply', 'Device Bind Link', 'Connect',
        'Allow Remote Access WAN', 'Edit route settings',
        'Allow Remote Access LAN', 'NETWORK', 'DNS',
        'Run exit node', 'Yes', 'Custom Exit Nodes', 'Run Exit Node',
        'Save', 'Disable key expiry', 'Exit nodes', 'None',
        'IP Masquerading', 'Disable Key Expiry')),
    'zerotier': tuple(f'**{label}**' for label in (
        'New Central', 'Legacy Central', 'Network ID', 'APPLICATIONS', 'ZeroTier',
        'Apply', 'ZeroTier Central', 'Join New Network', 'Device ID', 'Name',
        'Status', 'Managed IP', 'Public IP', 'Members', 'Auth',
        'Allow Remote Access WAN', 'Allow Remote Access LAN', 'Advanced',
        'Submit', 'Managed Routes')),
    'tor': ('**gl-sdk4-ui-torview**', '**Custom Exit Nodes**', 'TCP', 'UDP', 'IPv6', 'AdGuard Home'),
    'how_to_retrieve_the_mobile_app_log': ('APP LOG(BETA)', '**Enable**', '**Show Log-Window**', '**L**'),
}
# Source-relative fields retain exact values and per-section counts. Identifier
# examples are literal data, not arbitrary numbers in prose.
FIELDS = {'where_to_find_the_device_id_mac_sn': (
    r'\*\*((?:[0-9A-F]{2}:){5}[0-9A-F]{2}|[a-z0-9]{7}|[a-f0-9]{16})\*\*',),
    'tailscale': (
        # Feature names also occur in setup introductions; emphasis is optional.
        r'\bAdvertise (?:WAN|LAN) Subnets\b',
        # Both the recorded English baseline and the updated UI are supported.
        # Compare the complete matched label, including its actual device name.
        r'\*\*(?:Use as exit node|Allow exit node routing for [a-z0-9-]+)\*\*',
        r'\*\*gl-[a-z0-9-]+\*\*',),
}
PROTOCOLS = r'DHCP|PPPoE|IPoE|IPTV|VoIP|VLAN|EAP|MAP-E|DS-Lite|ONT|BBIX|IP Passthrough|\d+'
TABLES = {
    'internet_connection_troubleshooting': (Table('isp-information', (
        (1, r'^[^(]+|\(Kabel\)|\(Telekom line\)|\(FLET\'S\)|\(Freebox\)'),
        (2, PROTOCOLS), (3, r'N/A|\d+'), (5, PROTOCOLS))),),
    'network_storage': (Table('supported-models', tuple((i, None) for i in range(6))),),
    'admin_access': (Table('prohibited-port', ((0, None),)),),
}


def article_paths():
    # The former site article methods covered feature-bearing guides/tutorials.
    # Discover current counterparts rather than keeping the obsolete pilot list.
    source = ROOT / 'docs/en/docs'
    return ([source / 'faq' / (name + '.md') for name in FAQ]
            + sorted((source / 'interface_guide').glob('*.md'))
            + sorted((source / 'tutorials').glob('*.md')))


class TranslationFidelityTests(unittest.TestCase):
    def setUp(self):
        self.cache = translation_delta.read_json(ROOT / translation_delta.CACHE_FILE)

    def pair(self, rel):
        en, ko = ((ROOT / 'docs' / lang / 'docs' / rel).read_text(encoding='utf-8')
                  for lang in ('en', 'ko'))
        source = (Path('docs/en/docs') / rel).as_posix()
        return fidelity_source(ROOT, source, 'ko', en, ko, self.cache), ko

    def test_repository_literal_fields(self):
        for path in article_paths():
            rel = path.relative_to(ROOT / 'docs/en/docs')
            if not (ROOT / 'docs/ko/docs' / rel).is_file():
                continue  # Site coverage tests own missing translation detection.
            with self.subTest(article=str(rel)):
                en, ko = self.pair(rel)
                literals = LITERALS.get(path.stem, ())
                # Source error strings, not a Korean sentence oracle.
                if path.stem == 'macos_cannot_write_samba':
                    import re
                    literals += tuple(re.findall(r'"The operation[^"\n]+"', en))
                self.assertEqual([], compare(en, ko, literals=literals,
                                             tables=TABLES.get(path.stem, ()),
                                             fields=FIELDS.get(path.stem, ())))

    def test_real_repository_mutations_exercise_retired_gaps(self):
        cases = (
            ('faq/where_to_find_the_device_id_mac_sn.md', 'hh0dba1', 'hh0dba2'),
            ('faq/where_to_find_the_device_id_mac_sn.md', 'E4:95:6E:40:DB:A1', 'E4:95:6E:40:DB:A2'),
            ('faq/where_to_find_the_device_id_mac_sn.md', '7c0be4bb45d96057', '7c0be4bb45d96058'),
            ('interface_guide/tailscale.md', '**Apply**', '**Save**'),
            ('interface_guide/zerotier.md', '**Apply**', '**Save**'),
            ('faq/problem_notification_for_mt2500_x3000_xe3000.md', '## GL-MT2500', '## GL-MT2600'),
            ('faq/macos_cannot_write_samba.md', 'cp -X file-name', 'cp -Y file-name'),
            ('faq/esim_profile_installation_failed.md', '**Manual DNS**', '**Automatic DNS**'),
            ('interface_guide/tor.md', 'GL-SFT1200', 'GL-SFT1300'),
            ('interface_guide/tor.md', '- *GL-SFT1200', '- GL-SFT1200'),
            ('interface_guide/network_storage.md', '| √', '| -'),
            ('faq/internet_connection_troubleshooting.md', '| 201 |', '| 202 |'),
            ('interface_guide/admin_access.md', '| 7 ', '| 8 '),
            ('interface_guide/reset_firmware.md', 'allowfullscreen', 'disabled'),
        )
        for rel, old, new in cases:
            with self.subTest(article=rel, changed=old):
                en, ko = self.pair(rel)
                self.assertIn(old, ko)
                stem = Path(rel).stem
                options = dict(literals=LITERALS.get(stem, ()), tables=TABLES.get(stem, ()),
                               fields=FIELDS.get(stem, ()))
                self.assertEqual([], compare(en, ko, **options))
                self.assertTrue(compare(en, ko.replace(old, new, 1), **options))

    def test_tailscale_fields_follow_pending_and_current_sources(self):
        rel = 'interface_guide/tailscale.md'
        pending, _ = self.pair(rel)
        current = (ROOT / 'docs/en/docs' / rel).read_text(encoding='utf-8')
        options = dict(literals=LITERALS['tailscale'], fields=FIELDS['tailscale'])
        import re

        for name, source in (('pending', pending), ('current', current)):
            with self.subTest(baseline=name):
                # Reproduce PR #370: the Korean setup introductions emphasize
                # feature names that are plain text in the English source.
                target = source
                for label in ('Advertise WAN Subnets', 'Advertise LAN Subnets'):
                    target = target.replace(f'set up {label}.', f'set up **{label}**.')
                self.assertEqual([], compare(source, target, **options))

                # Formatting tolerance must not hide a missing or changed UI
                # label, a stale device name, or an obsolete exit-node option.
                for pattern in FIELDS['tailscale']:
                    matches = set(re.findall(pattern, source))
                    self.assertTrue(matches)
                    for value in matches:
                        literal = value if value.startswith('**') else f'**{value}**'
                        self.assertIn(literal, target)
                        with self.subTest(field=literal):
                            for replacement in ('', '**Wrong label**'):
                                self.assertTrue(compare(
                                    source, target.replace(literal, replacement, 1), **options))

                # Replacing both source and target device names remains valid;
                # the profile must not freeze either gl-be9300 or gl-mt3000.
                devices = set(re.findall(FIELDS['tailscale'][-1], source))
                for device in devices:
                    self.assertEqual([], compare(
                        source.replace(device, '**gl-test123**'),
                        target.replace(device, '**gl-test123**'), **options))


class FidelityBaselineTests(unittest.TestCase):
    SOURCE = 'docs/en/docs/interface_guide/upgrade.md'
    OLD = '# Upgrade {#upgrade}\n## Local Upgrade {#local-upgrade}\nUse **SYSTEM** -> **Upgrade**.\n'
    NEW = OLD + 'Open **APPLICATIONS** -> **Plug-ins**.\n'
    TARGET = OLD.replace('# Upgrade ', '# 업그레이드 ').replace('Use ', '사용: ')

    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.root = Path(directory.name)
        subprocess.run(['git', 'init', '--quiet', str(self.root)], check=True)
        self.blob = subprocess.check_output(
            ['git', 'hash-object', '-w', '--stdin'], input=self.OLD.encode(),
            cwd=self.root).decode().strip()
        self.record = {'source_hash': translation_delta.sha256_text(self.OLD),
                       'source_blob': self.blob,
                       'target_hash': translation_delta.sha256_text(self.TARGET)}
        self.cache = {self.SOURCE: {'targets': {'ko': self.record}}}

    def selected(self, current=None, target=None, lang='ko', cache=None):
        return fidelity_source(self.root, self.SOURCE, lang,
                               self.NEW if current is None else current,
                               self.TARGET if target is None else target,
                               self.cache if cache is None else cache)

    def test_pending_translation_uses_verified_recorded_source(self):
        self.assertTrue(compare(self.NEW, self.TARGET))
        self.assertEqual(self.OLD, self.selected())
        self.assertEqual([], compare(self.selected(), self.TARGET))

    def test_edited_target_still_requires_current_source(self):
        for target in (self.TARGET.replace('**Upgrade**', '**Wrong**'),
                       self.TARGET + 'Partial sync.\n'):
            with self.subTest(target=target):
                self.assertEqual(self.NEW, self.selected(target=target))
                self.assertTrue(compare(self.selected(target=target), target))
        updated = self.TARGET + 'Open **APPLICATIONS** -> **Plug-ins**.\n'
        self.assertEqual([], compare(self.selected(target=updated), updated))

    def test_synced_and_unrecorded_targets_use_current_source(self):
        self.assertEqual(self.NEW, self.selected(cache={}))
        self.assertEqual(self.NEW, self.selected(lang='ja'))
        self.assertEqual(self.OLD, self.selected(current=self.OLD))
        self.record['source_hash'] = translation_delta.sha256_text(self.NEW)
        self.assertEqual(self.NEW, self.selected())
        self.assertTrue(compare(self.selected(), self.TARGET))

    def test_pending_baseline_does_not_hide_existing_translation_errors(self):
        wrong = self.TARGET.replace('**Upgrade**', '**Wrong**')
        self.record['target_hash'] = translation_delta.sha256_text(wrong)
        self.assertTrue(compare(self.selected(target=wrong), wrong))

    def test_missing_invalid_or_unavailable_baseline_fails_explicitly(self):
        for blob in (None, '--help', '0' * 40):
            with self.subTest(blob=blob):
                self.record['source_blob'] = blob
                with self.assertRaisesRegex(ValueError, 'source_blob|unavailable'):
                    self.selected()

    def test_blob_must_match_recorded_source_hash(self):
        self.record['source_hash'] = '0' * 64
        with self.assertRaisesRegex(ValueError, 'does not match source_hash'):
            self.selected()

    def test_crlf_baseline_matches_cache_normalization(self):
        self.record['source_blob'] = subprocess.check_output(
            ['git', 'hash-object', '-w', '--stdin'],
            input=self.OLD.replace('\n', '\r\n').encode(), cwd=self.root).decode().strip()
        self.assertEqual(self.OLD, self.selected())

    def test_repository_check_accepts_pr336_style_english_only_change(self):
        # Exercise the actual repository test, not just the baseline selector.
        source = self.root / self.SOURCE
        target = self.root / self.SOURCE.replace('/en/', '/ko/', 1)
        source.parent.mkdir(parents=True)
        target.parent.mkdir(parents=True)
        source.write_text(self.NEW, encoding='utf-8')
        target.write_text(self.TARGET, encoding='utf-8')
        (self.root / translation_delta.CACHE_FILE).write_text(
            json.dumps(self.cache), encoding='utf-8')
        with patch(f'{__name__}.ROOT', self.root), patch(
                f'{__name__}.article_paths', return_value=[source]):
            case = TranslationFidelityTests('test_repository_literal_fields')
            result = unittest.TestResult()
            case.run(result)
        self.assertEqual([], result.errors)
        self.assertEqual([], result.failures)
        self.assertEqual(1, result.testsRun)


class FidelityFixtureTests(unittest.TestCase):
    EN = '''# Source {#source}
## Setup {#setup}
Use `cp -X file-name` and **Apply**.
- *GL-TEST (Example) (Beta, TF)
| Model | Port |
| --- | --- |
| GL-TEST | 8443 |
![picture](image.png){class="shadow" width="700"}
<iframe src="video" allow="fullscreen" title="English"></iframe>
'''
    KO = '''# 번역 {#source}
## 설정 {#setup}
**Apply**를 누르기 전에 `cp -X file-name` 명령을 실행하세요.
- *GL-TEST (Example) (Beta, TF)
| 모델 | 포트 |
| --- | --- |
| GL-TEST | 8443 |
![다른 설명](image.png){width=700 class='shadow'}
<iframe title="동영상" allow="fullscreen" src="video"></iframe>
'''
    TABLE = (Table('setup', ((0, None), (1, None))),)

    def check(self, ko, en=None):
        return compare(en or self.EN, ko, literals=('**Apply**',), tables=self.TABLE)

    def test_rewording_new_link_dates_and_bold_prose_are_not_oracles(self):
        self.assertEqual([], self.check(self.KO + '\n새 설명 **주의** 2027년 8월 12일. [도움](help.md)'))

    def test_changed_model_table_command_ui_and_media_fail(self):
        for old, new in (('GL-TEST', 'GL-OTHER'), ('8443', '9443'),
                         ('cp -X', 'cp -Y'), ('**Apply**', '**Save**'),
                         ('width=700', 'width=701'), ('fullscreen', 'autoplay'),
                         ('(Beta, TF)', '(TF)'), ('(Beta, TF)', '(Beta)'),
                         ('- *GL-', '- GL-')):
            with self.subTest(field=old):
                self.assertTrue(self.check(self.KO.replace(old, new, 1)))

    def test_profile_metadata_is_not_vacuous(self):
        for en, ko, tables, literals in (
            (self.EN, self.KO, (Table('absent', ((0, None),)),), ()),
            (self.EN, self.KO.replace('{#setup}', '{#renamed}'), self.TABLE, ()),
            (self.EN, self.KO, (Table('setup', ((9, None),)),), ()),
            (self.EN, self.KO, (), ('**Obsolete UI**',)),
        ):
            with self.subTest(tables=tables, literals=literals):
                self.assertTrue(compare(en, ko, tables=tables, literals=literals))

    def test_longer_fence_closer_is_not_inline_code(self):
        self.assertEqual([], self.check(self.KO + '\n```sh\n`translated`\n````\n',
                                       self.EN + '\n```sh\n`source`\n````\n'))

    def test_heading_models_and_linked_literals_are_not_discarded(self):
        en = self.EN.replace('# Source ', '# GL-X100 ')
        ko = self.KO.replace('# 번역 ', '# GL-X100 번역 ')
        self.assertEqual([], self.check(ko, en))
        self.assertTrue(self.check(ko.replace('# GL-X100 ', '# GL-X200 '), en))
        for literal, replacement in (('GL-X100', 'GL-X200'), ('**Apply**', '**Save**')):
            linked_en = self.EN + f'\n[{literal}](help.md)'
            linked_ko = self.KO + f'\n[{literal}](help.md)'
            self.assertEqual([], self.check(linked_ko, linked_en))
            self.assertTrue(self.check(linked_ko.replace(f'[{literal}]', f'[{replacement}]', 1), linked_en))

    def test_expectations_follow_current_source(self):
        self.assertEqual([], self.check(self.KO.replace('8443', '9443'), self.EN.replace('8443', '9443')))

    def test_section_matching_ignores_translated_titles_and_local_legal_text(self):
        self.assertEqual([], self.check(self.KO + '\n## 법적 고지 {#safety-information}\n별도 승인 문구.'))
        moved = self.KO.replace('`cp -X file-name`', '') + '\n## 다른 절 {#other}\n`cp -X file-name`'
        self.assertTrue(self.check(moved))

    def test_role_markers_and_shared_sections_are_observable(self):
        self.assertIn('setup', sections(self.KO))
        self.assertEqual(['- *GL-TEST (Example) (Beta, TF)'], model_rows(self.KO))


if __name__ == '__main__':
    unittest.main()
