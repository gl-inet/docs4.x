"""Regression coverage for shared-bot permissions and explicit SHA propagation."""
from pathlib import Path
import unittest

import yaml

ROOT = Path(__file__).resolve().parents[2]


class WorkflowTests(unittest.TestCase):
    def setUp(self):
        self.text = (ROOT / '.github/workflows/related-articles.yml').read_text(encoding='utf-8')
        self.workflow = yaml.load(self.text, Loader=yaml.BaseLoader)

    def test_no_custom_identity_setup_and_write_permission_only_in_publisher(self):
        for removed in ('RELATED_ARTICLES_APP_ID', 'RELATED_ARTICLES_APP_PRIVATE_KEY',
                        'RELATED_ARTICLES_BOT', 'create-github-app-token'):
            self.assertNotIn(removed, self.text)
        jobs = self.workflow['jobs']
        self.assertEqual(jobs['publish']['permissions']['contents'], 'write')
        self.assertNotIn('environment', jobs['publish'])
        for name, job in jobs.items():
            if name != 'publish':
                self.assertNotEqual(job.get('permissions', {}).get('contents'), 'write')

    def test_model_steps_use_explicit_model_high_effort_and_stay_read_only(self):
        for job_name in ('analyze', 'final_review'):
            with self.subTest(job=job_name):
                action = next(
                    step for step in self.workflow['jobs'][job_name]['steps']
                    if step.get('uses', '').startswith('openai/codex-action@')
                )
                self.assertEqual(action['with']['model'], 'gpt-6.1-sol')
                self.assertEqual(action['with']['effort'], 'high')
                self.assertEqual(action['with']['permission-profile'], ':read-only')

    def test_branch_publication_follows_immutable_artifact_upload(self):
        steps = self.workflow['jobs']['publish']['steps']
        stage = next(i for i, s in enumerate(steps) if 'related_articles.py publish' in s.get('run', ''))
        artifact = next(i for i, s in enumerate(steps) if s.get('id') == 'provenance')
        finalize = next(i for i, s in enumerate(steps) if s.get('id') == 'finalize')
        self.assertLess(stage, artifact)
        self.assertLess(artifact, finalize)
        self.assertEqual(steps[artifact]['with']['overwrite'], 'false')
        self.assertIn('github.run_attempt', steps[artifact]['with']['name'])
        self.assertIn('--artifact-id "$ARTIFACT_ID"', steps[finalize]['run'])

    def test_explicit_checks_and_read_only_review_use_output_sha(self):
        jobs = self.workflow['jobs']
        for name in ('final_checks', 'final_review', 'final_review_report'):
            job = jobs[name]
            self.assertIn("needs.publish.outputs.changed == 'true'", job['if'])
            checkout = next(s for s in job['steps'] if s.get('with', {}).get('path') == 'pr-data')
            self.assertEqual(checkout['with']['ref'], '${{ needs.publish.outputs.head }}')
        final_checks = next(s for s in jobs['final_checks']['steps'] if ' final_checks ' in s.get('run', ''))
        self.assertEqual(final_checks['env']['FINAL_SHA'], '${{ needs.publish.outputs.head }}')
        action = next(s for s in jobs['final_review']['steps'] if s.get('uses', '').startswith('openai/codex-action'))
        self.assertEqual(action['with']['permission-profile'], ':read-only')
        self.assertNotIn('workflow_dispatch', self.workflow['on'])

    def test_executables_always_from_trusted_workflow_source(self):
        for job in self.workflow['jobs'].values():
            checkouts = [s for s in job['steps'] if s.get('with', {}).get('path') == 'trusted']
            self.assertEqual(len(checkouts), 1)
            self.assertEqual(checkouts[0]['with']['ref'], '${{ github.sha }}')
            for step in job['steps']:
                self.assertNotIn('pr-data/scripts', step.get('run', ''))

    def test_advisory_comment_is_isolated_and_runs_even_on_validation_failure(self):
        job = self.workflow['jobs']['report_comment']
        self.assertIn('always()', job['if'])
        self.assertIn("needs.analyze.outputs.run == 'true'", job['if'])
        self.assertEqual(job['permissions']['issues'], 'write')
        self.assertEqual(job['permissions']['contents'], 'read')
        self.assertNotIn('environment', job)
        self.assertEqual(set(job['needs']), {'analyze', 'validate', 'publish'})
        step = next(s for s in job['steps'] if 'report_comment ' in s.get('run', ''))
        self.assertEqual(step['env']['HEAD_SHA'], '${{ github.event.pull_request.head.sha }}')


if __name__ == '__main__':
    unittest.main()
