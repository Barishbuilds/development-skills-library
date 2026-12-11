from contextlib import redirect_stdout
import copy
import io
from pathlib import Path
import sys
import tempfile
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'tools'))

from library import (ROOT, package_registry, place, rollback, selection, tree_digest, tree_files,
                     uninstall, verified_bundle)


class InstallTests(unittest.TestCase):
    def setUp(self):
        sandbox = tempfile.TemporaryDirectory()
        self.addCleanup(sandbox.cleanup)
        self.root = Path(sandbox.name).resolve()
        self.destination = self.root / 'agents' / 'skills'
        self.backups = self.root / 'backups'
        self.packages = package_registry()
        self.ids = ['better-typography']

    def install(self, dry=False, replace=None):
        with redirect_stdout(io.StringIO()):
            place(ROOT, self.packages, self.ids, self.destination, self.backups, dry, replace)

    def test_dry_run_does_not_touch_destination(self):
        self.install(dry=True)
        self.assertFalse(self.destination.exists())
        self.assertFalse(self.backups.exists())

    def test_complete_tree_installs_and_idempotent_retry_has_no_backup(self):
        self.install()
        active = self.destination / self.ids[0]
        package = self.packages[self.ids[0]]
        self.assertEqual(tree_files(active), package['files'])
        self.assertTrue((active / 'LICENSE').is_file())
        self.install()
        self.assertFalse(self.backups.exists())

    def test_collision_needs_explicit_digest_and_can_be_rolled_back(self):
        active = self.destination / self.ids[0]
        active.mkdir(parents=True)
        (active / 'SKILL.md').write_text('# Original fixture', encoding='utf-8')
        old_digest = tree_digest(tree_files(active))
        with self.assertRaises(FileExistsError):
            self.install()
        self.assertEqual(tree_digest(tree_files(active)), old_digest)
        self.install(replace=old_digest)
        backup = next(self.backups.iterdir())
        (active / 'SKILL.md').write_text('# Subsequent edit', encoding='utf-8')
        with self.assertRaises(ValueError):
            rollback(self.destination, backup, self.backups, False)
        (active / 'SKILL.md').write_bytes(
            (ROOT / 'skills' / self.ids[0] / 'SKILL.md').read_bytes())
        with redirect_stdout(io.StringIO()):
            rollback(self.destination, backup, self.backups, False)
        self.assertEqual(tree_digest(tree_files(active)), old_digest)

    def test_uninstall_preserves_and_restores_complete_package(self):
        self.install()
        with redirect_stdout(io.StringIO()):
            uninstall(self.packages, self.destination, self.ids[0], self.backups, False)
        self.assertFalse((self.destination / self.ids[0]).exists())
        backup = next(self.backups.iterdir())
        with redirect_stdout(io.StringIO()):
            rollback(self.destination, backup, self.backups, False)
        self.assertEqual(tree_files(self.destination / self.ids[0]), self.packages[self.ids[0]]['files'])

    def test_group_selection_deduplicates_and_excludes_reference_entries(self):
        result = selection(self.packages, self.ids, ['typography'])
        self.assertEqual(result.count(self.ids[0]), 1)
        self.assertGreater(len(result), 1)
        with self.assertRaises(ValueError):
            selection(self.packages, ['unslop'], [])

    def test_missing_reviewed_dependency_stops_before_write(self):
        packages = copy.deepcopy(self.packages)
        packages[self.ids[0]]['depends_on'] = ['better-layout']
        with self.assertRaises(ValueError):
            place(ROOT, packages, self.ids, self.destination, self.backups, False)
        self.assertFalse(self.destination.exists())

    def test_modified_manifest_hash_cannot_approve_different_bytes(self):
        package = copy.deepcopy(self.packages[self.ids[0]])
        package['files']['SKILL.md'] = 'a' * 64
        with self.assertRaises(ValueError):
            verified_bundle(ROOT, package)
