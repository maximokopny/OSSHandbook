---
title: Backup Job Failed
parent: Runbooks
nav_order: 5
---

# Runbook: Backup Job Failed

## Symptom

- an alert reports a failed or missed backup job;
- the job log shows `repository is already locked`, `permission denied`, or `no space left on device`;
- a scheduled restore test failed;
- the last successful snapshot is older than the retention window allows.

## Impact

Until the job succeeds, the recovery point moves further into the past. The risk is not the failed job itself but the unnoticed gap: three weeks of silence looks the same as three weeks of success in a dashboard that only counts files.

## First checks

```bash
# What does the tool say, not the wrapper script?
journalctl -u <backup-unit> --since "24 hours ago" | tail -50
# restic / borg examples
restic snapshots --last 5
borg list --last 5

# Repository health and space
restic check --read-data-subset=5%
df -h /path/to/repository
```

## Triage

| Observation | Likely cause | Next step |
|---|---|---|
| `repository is already locked` | A previous run died and left a lock | Confirm no run is active, then unlock |
| `permission denied` | Key or credentials changed; wrong user | Check the unit's user and the repository credentials |
| `no space left on device` | Repository growth, retention not enforced | Apply retention, then re-run |
| Job runs but snapshot is not created | Source path missing or excluded by mistake | Compare the job definition with the actual paths |
| Slow but successful | Repository over network, or cache cold | Measure duration; consider a local cache |
| Integrity check fails | Repository corruption | Restore from the secondary copy before pruning anything |

## Fix

**Stale lock** — only after confirming that no backup process is running:

```bash
restic unlock            # removes stale locks
# borg: borg break-lock /path/to/repo
```

Never unlock while a real run is in progress: two writers on one repository is how corruption starts.

**Disk full** — apply the retention policy rather than deleting snapshots at random:

```bash
restic forget --keep-daily 7 --keep-weekly 4 --keep-monthly 6 --prune
```

Pruning rewrites the repository; do it after the integrity check, not before.

**Credentials or permissions** — restore the previous working configuration from version control, verify with a dry run.

**Corruption** — stop writing to the repository, verify the secondary copy, and only then decide which one to keep. Deleting the "broken" repository first is how both copies are lost.

## Verification

```bash
restic check
restic snapshots --last 1
# and the check that matters:
restic restore latest --target /tmp/restore-test --include /path/to/a/file
```

A job that exits 0 is not a verified backup. The verification is a restore of one file, compared with its source.

## Prevention

1. **Alert on the absence of a successful snapshot**, not on the exit code alone.
2. **Retention enforced automatically**, so the repository does not grow until it fails.
3. **A second, independent repository** — different host or provider, ideally immutable.
4. **Scheduled restore test** with a recorded duration, at least quarterly.
5. **Monitoring of repository space** alongside the primary disk.

## Record

Note the last successful snapshot, the cause, whether any recovery point was lost, and what the restore test showed. If the failure went unnoticed for days, the action item is the alert, not the backup.

## Related pages

- [SEC-05 · Backup and Verified Restore](../../career/core/backup-restore.md)
- [SEC-10 · Incident Detection and Escalation](../../career/core/incident-response.md)
- [Backup and Disaster Recovery](../../storage/backup/index.md)
- [Backup with restic and Borg](../backup-restic-borg.md)
- [Decision: Backup tool](../decisions/backups.md)
