"""Do not disguise source-relative links as published-language URLs."""
from pathlib import Path
import sys
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import pr_check


class RelativeArticleLinkTests(unittest.TestCase):
    def check(self, english, localized, changed={1}, lang='ko'):
        source = 'docs/en/docs/interface_guide/ddns.md'
        target = f'docs/{lang}/docs/interface_guide/ddns.md'
        with patch.object(pr_check, 'page_lines', side_effect=lambda path: english if path == source else localized):
            return pr_check.check_relative_links({target: changed})

    def test_converted_source_relative_link_fails_even_when_destination_is_equivalent(self):
        findings = self.check(['[Options](vpn_dashboard_v4.8.md#tunnel-options)'],
                              ['[옵션](https://docs.gl-inet.com/router/en/4/interface_guide/vpn_dashboard_v4.8/#tunnel-options)'])
        self.assertEqual(1, len(findings))
        self.assertEqual(('error', 'relative-link'), (findings[0].level, findings[0].check))

    def test_relative_links_and_deliberate_external_source_links_pass(self):
        self.assertEqual([], self.check(['[Options](vpn_dashboard_v4.8.md#tunnel-options)'],
                                       ['[옵션](vpn_dashboard_v4.8.md#tunnel-options)']))
        url = 'https://docs.gl-inet.com/router/en/4/downloads/'
        self.assertEqual([], self.check([f'[Manuals]({url})'], [f'[설명서]({url})']))

    def test_other_languages_html_and_changed_line_scope(self):
        en = ['<a href="vpn_dashboard_v4.8.md#tunnel-options">Options</a>']
        localized = ['<a href="https://docs.gl-inet.com/router/de/4/interface_guide/vpn_dashboard_v4.8/#tunnel-options">Optionen</a>']
        self.assertEqual(1, len(self.check(en, localized, lang='de')))
        self.assertEqual([], self.check(en, localized, changed={2}, lang='de'))

    def test_mixed_source_relative_and_absolute_occurrences_preserve_absolute_budget(self):
        url = 'https://docs.gl-inet.com/router/en/4/interface_guide/vpn_dashboard_v4.8/#tunnel-options'
        english = ['[Options](vpn_dashboard_v4.8.md#tunnel-options)', f'[Related]({url})']
        faithful = ['[옵션](vpn_dashboard_v4.8.md#tunnel-options)', f'[관련]({url})']
        self.assertEqual([], self.check(english, faithful, changed={1, 2}))
        converted = [f'[옵션]({url})', f'[관련]({url})']
        self.assertEqual(1, len(self.check(english, converted, changed={1, 2})))

    def test_images_and_code_examples_are_not_article_links(self):
        self.assertEqual([], self.check(['[Options](vpn_dashboard_v4.8.md#tunnel-options)'],
            ['![image](https://static.gl-inet.com/docs/router/en/4/image.png)']))
        self.assertEqual([], self.check(['[Options](vpn_dashboard_v4.8.md#tunnel-options)'],
            ['```markdown', '[Options](https://docs.gl-inet.com/router/en/4/interface_guide/vpn_dashboard_v4.8/#tunnel-options)', '```'], changed={2}))


if __name__ == '__main__':
    unittest.main()
