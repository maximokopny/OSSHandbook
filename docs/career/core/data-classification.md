---
title: "SEC-09 · Data Classification and Retention"
parent: Core Competencies
grand_parent: Career
nav_order: 9
competency: SEC-09
level: core
---

# SEC-09 · Data Classification and Retention

**Requirement:** data is classified before it is stored, handled according to its class, retained for a defined period and deleted when that period ends. Personal data is identified explicitly, and deletion covers backups, logs and derived copies.

## Why it matters

- "We will protect everything equally" produces uniform neglect: without classes there is no reason to encrypt one database and not another.
- Retention without a policy means either keeping data forever or losing records that must be produced.
- Personal data ends up in logs, tickets and test datasets, outside any protection designed for the production database.
- Deleting a record in production while keeping it in five backups is not deletion, and it is discovered during an audit or a request from a data subject.

## Failure modes

| Pattern | Why it fails |
|---|---|
| Every dataset classified as "internal" | No differentiated handling, no priorities |
| Personal data copied into test environments | Production-grade data with development-grade protection |
| Retention "as long as we have disk" | Unbounded cost and legal exposure |
| Logs kept forever with tokens and identifiers inside | A second, unmanaged copy of sensitive data |
| Deletion performed only in the primary database | Backups and replicas retain the record |
| No register of where personal data lives | Requests and audits cannot be answered |

## Minimum acceptable level (Core)

1. **A classification scheme** with three or four classes and a handling rule per class.
2. **A data map**: which class of data lives in which system, and who owns it.
3. **Retention period per class**, enforced by configuration where possible.
4. **Deletion procedure** that includes backups, replicas and logs, with the retention exception stated explicitly.
5. **A personal-data register**: what is collected, where, why and for how long.
6. **No production personal data in test environments** without anonymisation.

## What a mature implementation looks like

- Classification recorded as metadata on the data itself or in the catalogue, not only in a document.
- Automated retention: log rotation with a policy, scheduled purges, lifecycle rules on object storage.
- Anonymisation or synthetic data generation for test and analytics environments.
- Documented legal basis per data category, reviewed with the people accountable for it.
- Deletion verified by a report rather than by a command that was run once.

## Evidence

1. **Classification scheme** with handling rules.
2. **Data map** listing systems, owners and classes.
3. **Retention table** per class and where it is enforced.
4. **Deletion record** showing that backups were included.
5. **Personal-data register** with purposes and periods.

## Verification

| Question | Passing answer |
|---|---|
| "Where does customer personal data live?" | The data map, with systems and owners |
| "How long do you keep access logs, and why?" | A retention period with a stated reason |
| "A customer asks to delete their data. What happens to backups?" | A procedure covering primary, replicas and backups |
| "Is production data used in tests?" | No, or an anonymisation step is demonstrated |

## Exercise

1. Take a sample dataset and assign classes to its fields.
2. Produce a data map for one service: storage, owner, class, retention.
3. Configure retention on a log pipeline so that entries older than the policy are removed automatically.
4. Perform a deletion in the primary store, then locate the same record in a backup and demonstrate the documented procedure for it.
5. Write the register entry for one category of personal data.

**Acceptance criteria:** every field has a class; retention is enforced by configuration, not by intention; the deletion procedure names each copy of the data; the register entry states purpose and period.

## Level expectations

| Level | Expectation |
|---|---|
| Junior | Handles data according to its class, does not copy production data into tests |
| Middle | Maintains the data map and retention, performs deletions including backups |
| Senior | Designs the classification model, retention policy and anonymisation approach |

## Related pages

- [SEC-05 · Backup and Verified Restore](backup-restore.md)
- [SEC-07 · Auditing and Activity Logging](auditing.md)
- [SEC-10 · Incident Detection and Escalation](incident-response.md)
- [Backup and Disaster Recovery](../../storage/backup/index.md)
