from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'tools'))

from discovery import search_discovery
from library import ROOT, read_json


class DiscoveryTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.manifest = read_json(ROOT / 'SKILLS_MANIFEST.json')
        cls.skills = cls.manifest['skills']

    def test_reference_paths_and_bundled_companions(self):
        for row in self.skills:
            if row['installation']['available']:
                self.assertIsNone(row['instruction']['url'])
                self.assertTrue((ROOT / row['instruction']['path']).is_file())
                for resource in row['resources']:
                    self.assertTrue((ROOT / resource['path']).is_file())
            else:
                source = row['source']
                prefix = f"https://raw.githubusercontent.com/{source['repository']}/{source['commit']}/"
                self.assertTrue(row['instruction']['url'].startswith(prefix))
                self.assertTrue(all(file['url'].startswith(prefix) for file in row['resources']))
        self.assertEqual(sum(row['installation']['available'] for row in self.skills), 11)
        self.assertEqual(self.manifest['inventory']['upstream_entries'], 299)
        self.assertEqual(self.manifest['inventory']['upstream_repositories'], 34)

    def test_common_tasks_find_relevant_instructions(self):
        cases = {
            'typography and spacing of a mobile interface': 'better-typography',
            'remove generic AI-generated design patterns': 'unslop',
            'design native Flutter animations': 'flutter-motion',
            'audit Firebase authentication and authorization': 'firebase-auth-basics',
            'handle API retries, timeouts and duplicate requests': 'reliable-api-review',
            'review security and software supply-chain risks': 'supply-chain-risk-auditor',
            'discover and update existing agent Skills': 'skill-library-maintenance',
        }
        for task, expected in cases.items():
            with self.subTest(task=task):
                hits = [row['name'] for row in search_discovery(self.skills, task)[:12]]
                self.assertIn(expected, hits)

    def test_installable_search_excludes_conditional_sources(self):
        results = search_discovery(self.skills, 'Firebase authorization', 'active')
        self.assertIn('reliable-api-review', [row['name'] for row in results])
        self.assertTrue(all(row['installation']['available'] for row in results))

    def test_search_by_source_repository(self):
        results = search_discovery(self.skills, 'humbleteam/design-review')
        self.assertTrue(any(row['source']['repository'] == 'humbleteam/design-review'
                            for row in results))
