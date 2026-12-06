---
title: Backup Tool
parent: Decisions
nav_order: 2
---

# Decision: Backup Tool

The decisive factor is not the feature list but the restore path: how long it takes to get data back, and whether the tool protects the repository from the machine it backs up.

## Criteria

1. **Restore model** — can you restore a single file without mounting a full snapshot?
2. **Repository protection** — can a compromised host delete the backups?
3. **Deduplication and compression** — does the storage cost stay sane over months?
4. **Encryption and key handling** — is the key separable from the data?
5. **Operational weight** — one binary or a service with a database?

## Comparison

| | restic | Borg | Kopia | Duplicati | Duplicacy |
|---|---|---|---|---|---|
| Restore granularity | Per file, per snapshot | Per file, per archive | Per file, per snapshot | Per file | Per file |
| Repository isolation | Any backend, immutable via object lock | Local/SSH repository | Any backend, object lock | Any backend | Any backend |
| Deduplication | Content-defined chunks | Content-defined chunks | Content-defined chunks | Block based | Chunk based |
| Encryption | Always, age or password | Always | Always | Configurable | Always |
| Licence | BSD-2-Clause | BSD-3-Clause | Apache-2.0 | MIT | proprietary (free for personal use) |

## Choose restic if

You want a single binary, many storage backends, and a repository that can live in object storage with immutability. It is the easiest to automate and the easiest to explain to someone else during an incident.

## Choose Borg if

Backups stay on a server you control and you want mature deduplication with a long track record. Borg needs a repository host and an SSH path, which is a feature when that host is separate from production.

## Choose Kopia if

You want a modern client with policies, multiple snapshots schedules and a UI, and you are comfortable with a slightly younger ecosystem.

## Choose Duplicati if

The environment is a workstation or a small NAS and a graphical interface matters more than scriptability. Verify the restore path before relying on it for servers.

## Choose Duplicacy if

You already use it and accept a proprietary licence: the client is free for personal use, commercial use requires a paid licence.

## Not included

- **rsync and snapshots** — excellent for replication and rollback, but not a backup: deletion propagates.
- **Bacula** — a full backup system for tape and large estates; too much machinery for a single host.

## The rule that outranks the choice

Whichever tool is chosen, the requirement is the same: an **offline or immutable copy** that production cannot delete, and a **restore that has been performed and timed**, not assumed. See [SEC-05 · Backup and Verified Restore](../../career/core/backup-restore.md).

## Related pages

- [restic](../../storage/backup/restic.md), [BorgBackup](../../storage/backup/borgbackup.md), [Duplicati](../../storage/backup/duplicati.md), [Duplicacy](../../storage/backup/duplicacy.md)
- [Backup with restic and Borg](../backup-restic-borg.md)
- [Backup and Disaster Recovery](../../storage/backup/index.md)
