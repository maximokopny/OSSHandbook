---
title: Disk Full
parent: Runbooks
nav_order: 3
---

# Runbook: Disk Full

## Symptom

- writes fail with `No space left on device`;
- databases stop accepting writes, or the application returns 500;
- logs stop appearing;
- `df` shows 100%, or inode usage is exhausted while `df -h` looks normal.

## Impact

Anything writing to the affected filesystem: applications, databases, logs, mail queues, container runtimes. Read-only services may keep answering, which delays detection.

## First checks

```bash
df -h                 # space per filesystem
df -i                 # inodes — a full inode table looks like free space
du -xh --max-depth=1 / 2>/dev/null | sort -h | tail -20

# Files deleted but still held open by a process
lsof +L1 2>/dev/null | head -20
```

`df -i` and `lsof +L1` are the two checks most often skipped. A file deleted while a process still writes to it keeps occupying space until the process restarts.

## Triage

| Observation | Likely cause | Next step |
|---|---|---|
| One filesystem at 100%, others normal | Logs, database growth, or a runaway file | Find the largest directory, then the largest file |
| `df -h` shows space, `df -i` shows 100% | Millions of small files: sessions, cache, mail queue | Clean the directory with many small files |
| Space does not drop after deleting files | Deleted files still open | Restart or reload the holding process |
| `/var/log` grows continuously | Missing rotation or a log storm | Check rotation config and the service writing |
| Container host fills up | Images, volumes, container logs | Prune images and check the runtime log driver |
| Database files grow without bound | Missing retention, WAL/binlog accumulation | Check retention settings before deleting anything |

## Fix

**Safe immediate relief**, in this order:

1. **Rotate or truncate logs** — `logrotate -f /etc/logrotate.conf`, or truncate an open log file with `: > /path/file.log` rather than deleting it.
2. **Remove old artefacts** — package caches (`apt clean` / `dnf clean all`), old kernels, unused container images.
3. **Clear temporary directories** that are safe by definition, checking first that nothing is running.

**Never** delete files whose purpose is unclear, and never delete a database file to free space. If the database is the consumer, the fix is retention or archiving, not `rm`.

**When a deleted file is held open**, `lsof +L1` names the process; reloading or restarting it releases the space. Plan the restart — the service may be under load precisely because of the incident.

## Verification

```bash
df -h; df -i
# the service that was failing now writes
```

Confirm the application recovers, not just the filesystem. A service that failed writes may need a restart or a retry to resume.

## Prevention

1. **Alert at 80% and 90%**, separately for space and inodes.
2. **Log rotation configured for every service**, not only for the system logger.
3. **Retention for backups, container images and database WAL** set deliberately.
4. **Disk growth trend monitored**, so capacity is planned rather than discovered.
5. **A 15-minute, documented cleanup procedure** — written before it is needed.

## Record

Note which filesystem, which consumer, whether space or inodes, how much was freed, and what will prevent recurrence. If the cause was a log storm, the action item belongs to the service, not to the disk.

## Related pages

- [SEC-10 · Incident Detection and Escalation](../../career/core/incident-response.md)
- [Centralized Logging](../../observability/logging/index.md) — moving logs off the host removes a frequent cause
- [Monitoring and Metrics](../../observability/monitoring/index.md) — disk and inode alerts
- [LVM recipe](../recipes/lvm-create-restore.md) — extending a filesystem safely
