from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'tools'))

from library import ROOT, safe_relative
from validate_release import catalog_outputs, disclosure_signals, read_sources


class ValidationTests(unittest.TestCase):
    def test_source_inventory_has_unique_pinned_entries(self):
        entries, repos = read_sources(ROOT)
        self.assertEqual(len(entries), len({(x['repository'].casefold(), x['source_path']) for x in entries}))
        self.assertTrue(repos)
        self.assertTrue(all(x['source_commit'] for x in entries))

    def test_generated_manifests_match_reviewed_package_files(self):
        generated = catalog_outputs(ROOT)
        for name, content in generated.items():
            self.assertEqual((ROOT / name).read_text(encoding='utf-8'), content)

    def test_local_paths_and_token_shaped_data_are_detected(self):
        path_fixture = ('Q:' + '/Users' + '/fixture/example').encode('utf-8')
        secret_fixture = ('gh' + 'p_' + 'a' * 32).encode('utf-8')
        self.assertIn('private host path', disclosure_signals('fixture.md', path_fixture))
        self.assertIn('private credentials', disclosure_signals('fixture.md', secret_fixture))
        self.assertEqual(disclosure_signals('fixture.md', b'A safe fixture'), [])

    def test_package_paths_are_relative_and_portable(self):
        self.assertEqual(safe_relative('references/guide.md').as_posix(), 'references/guide.md')
        for value in ('refs/../../secret', '/etc/file', './SKILL.md', 'refs//guide', 'NUL.md', '.'):
            with self.subTest(path=value), self.assertRaises(ValueError):
                safe_relative(value)
