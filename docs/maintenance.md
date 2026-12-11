# Maintain and release approved packages

Run the public metadata checker as needed or from a scheduler of your choice. It reads public GitHub HEAD and default branch information. A changed commit is a review signal.

```sh
python -B tools/upstream.py
python -B tools/upstream.py --repo humbleteam/design-review
python -B tools/validate_release.py --write
python -B -m unittest discover -s tests -v
python -B tools/validate_release.py
```

## Review and synchronize an update

1. Read the proposal. Stage only the relevant exact commit in a separate review directory. Inspect the complete instruction, companions, licenses, scripts, and dependencies. Check task fit through a narrow synthetic or authorized client check. Public metadata checking does not fetch or execute candidate packages.
2. After an explicit package approval, update the canonical local source package and active client copy. Verify their complete reviewed trees and keep the previous version in a backup outside discovery. Maintainers with an existing local weekly updater can retain its schedule and use its package-integrity report for this step.
3. Export only approved, redistributable files to `skills/<name>`. Record every reviewed file hash, license and upstream commit in `catalog/reviewed-packages.json`. Maintain `catalog/upstream-sources.json` and update an approved repository baseline in `catalog/upstream-lock.json` when appropriate. An observed HEAD may change without an approved package change.
4. Regenerate the catalog, searchable manifest, license records and notices using `python -B tools/validate_release.py --write`. Update [the changelog](../CHANGELOG.md), run the tests, verify links, and inspect the exact Git tree and history for private data. Commit the reviewed tree in the dedicated publication repository.
5. Obtain approval for the exact public release. Only then push the approved commit to the intended branch and verify its remote SHA and visibility. GitHub Actions validates approved file hashes and documentation and exercises isolated fixtures. It does not fetch or activate candidates or merge changes.

Catalog regeneration follows a positive file list. Keep private source checkouts, local updater reports, credentials, assets and rollback copies outside the publication directory.
