---
title: "SEC-05 · Backup and Verified Restore"
parent: Core Competencies
grand_parent: Career
nav_order: 5
competency: SEC-05
level: core
---

# SEC-05 · Backup and Verified Restore

**Requirement:** every system that holds data has a backup, the backup is protected from deletion together with the primary data, and a restore is performed and recorded on a defined schedule. A backup that has never been restored is an assumption, not a backup.

## Why it matters

- Ransomware encrypts backups that are reachable from the compromised host; an offline or immutable copy is the difference between an incident and a closure.
- Restore time is discovered during the incident, when it is too late to change it.
- Silent job failures are the norm: a backup that stopped three months ago looks exactly like a working one in a dashboard that only counts files.
- Retention without a policy means either keeping everything forever or losing the copy that was needed.

## Failure modes

| Pattern | Why it fails |
|---|---|
| "Backups run every night" and nobody has restored one | The restore path is untested and usually broken |
| Backup stored on the same disk or the same host | Lost together with the primary data |
| Backups reachable with the same credentials as production | Encrypted or deleted by the same attacker |
| No monitoring of job status | Failure discovered during recovery |
| Unencrypted backups on removable media | A lost disk becomes a data breach |
| Retention "as long as the disk allows" | Legal and storage consequences, no guaranteed window |

## Minimum acceptable level (Core)

1. **Scope defined**: which data is backed up, and which is explicitly not.
2. **Three copies, two media, one offsite** — at minimum, one copy that the production host cannot delete.
3. **Encryption at rest** for every backup copy.
4. **Monitoring**: a failed or missed job produces an alert, not a log line nobody reads.
5. **Restore test** on a schedule, with a written record of what was restored and how long it took.
6. **Retention policy** with a stated period and a deletion procedure.

## What a mature implementation looks like

- Immutable or object-locked repositories, so a compromised host cannot erase history.
- Automated verification: a scheduled job restores a sample and checks its checksum.
- Documented RPO and RTO, agreed with the business rather than invented by the administrator.
- A disaster-recovery runbook that has been executed at least once in a drill.
- Deduplicated, encrypted repositories such as [restic or Borg](../../guides/backup-restic-borg.md), with keys stored separately from the data.

## Evidence

1. **Backup scope and schedule** for each system.
2. **Last restore test report**: date, what was restored, duration, result.
3. **Retention policy** and where it is enforced.
4. **Alert configuration** showing that failures reach a human.
5. **Key custody record** for encrypted repositories.

## Verification

| Question | Passing answer |
|---|---|
| "When did you last restore from backup, and how long did it take?" | A dated report with a measured duration |
| "Where is the copy that production cannot delete?" | An offline or immutable target, shown |
| "A backup job fails silently. How do you find out?" | An alert rule, demonstrated |
| "Where are the encryption keys, and who can use them?" | A separate location and a named custodian |

## Exercise

1. Install [restic](../../guides/backup-restic-borg.md) and create an encrypted repository on a second disk.
2. Back up a directory with a known checksum.
3. Delete the source directory entirely.
4. Restore it and compare checksums before and after.
5. Run repository integrity verification (`restic check`).
6. Break the repository password on purpose and confirm the recovery procedure fails safely.
7. Measure and record the restore duration.

**Acceptance criteria:** checksums match; the integrity check passes; the restore duration is recorded; the failure case is documented.

## Level expectations

| Level | Expectation |
|---|---|
| Junior | Verifies that jobs run, performs a restore under supervision |
| Middle | Owns the schedule, monitoring and retention; runs restore tests independently |
| Senior | Defines RPO/RTO, designs immutability and key custody, runs disaster-recovery drills |

## Related pages

- [SEC-04 · Patch and Vulnerability Lifecycle](patch-management.md)
- [SEC-06 · Encryption in Transit and at Rest](encryption.md)
- [Backup and Disaster Recovery](../../storage/backup/index.md)
- [Backup with restic and Borg](../../guides/backup-restic-borg.md)
