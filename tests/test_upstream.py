from pathlib import Path
import subprocess
import sys
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'tools'))

from upstream import candidate_report, public_head


class UpstreamTests(unittest.TestCase):
    def test_same_changed_and_newly_reachable_are_reported_without_changing_pins(self):
        rows = [{'repo': 'example/stable', 'baseline': 'a' * 40},
                {'repo': 'example/updates', 'baseline': 'b' * 40},
                {'repo': 'example/new', 'baseline': None}]
        report = candidate_report(rows, lambda name: ('a' * 40, 'main'))
        self.assertEqual([r['state'] for r in report['repositories']], ['same', 'changed', 'newly reachable'])
        self.assertEqual(rows[1]['baseline'], 'b' * 40)
        self.assertIn('compare', report['repositories'][1])

    def test_lookup_failure_is_recorded_without_exposing_error_details(self):
        def blocked(name):
            raise OSError('Local error text')

        report = candidate_report([{'repo': 'example/stable', 'baseline': 'a' * 40}], blocked)
        self.assertEqual(report['repositories'][0]['state'], 'unavailable')
        self.assertNotIn('Local error text', str(report))

    def test_git_head_requires_single_sha_and_default_branch(self):
        text = f'ref: refs/heads/main\tHEAD\n{"a" * 40}\tHEAD\n'
        with patch('upstream.shutil.which', return_value='git'), patch('upstream.subprocess.run') as run:
            run.return_value = subprocess.CompletedProcess([], 0, text, '')
            self.assertEqual(public_head('example/skills'), ('a' * 40, 'main'))
            command = run.call_args.args[0]
            self.assertIn('http.sslVerify=true', command)
            self.assertIn('credential.helper=', command)
            run.return_value = subprocess.CompletedProcess([], 0, 'invalid', '')
            with self.assertRaises(ValueError):
                public_head('example/skills')

    def test_arbitrary_hosts_and_paths_are_rejected(self):
        for name in ('example/../skills', 'https://example.org/repo', 'owner/..'):
            with self.subTest(name=name), self.assertRaises(ValueError):
                public_head(name)
