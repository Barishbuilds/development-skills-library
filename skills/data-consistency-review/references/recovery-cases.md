# Recovery cases

- Restart before persistence and verify the documented recovery point.
- Interrupt after server commit but before local acknowledgment and reconcile the exact receipt.
- Deliver a delete and an old update out of order and verify the record stays deleted.
- Retry the same operation concurrently and compare resulting revisions.
- Exercise mixed old and new data records during migration.
- Switch accounts with pending work and verify ownership and visibility stay scoped.
