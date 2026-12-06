---
title: Middle
parent: Levels
nav_order: 2
---

# Middle

**Claim:** owns one system end to end, without supervision, including its failure modes.

The defining property is independent ownership. A middle does not need the task defined, only the goal stated, and is accountable for the consequences of the system they run.

## Markers

| # | Marker | What it looks like | Evidence |
|---|---|---|---|
| 1 | Owns a service through its lifecycle | Deployed it, monitors it, patches it, backs it up and has restored it at least once | runbook, monitoring dashboard, patch history, restore record |
| 2 | Works from symptom to cause without a recipe | Diagnoses an unfamiliar failure by method rather than by searching for the error text | incident write-ups with a timeline and the point where the cause was identified |
| 3 | Reviews changes in their area and can refuse them | Rejects a change with a reason, and the reason changes the outcome | review comments that altered a decision |
| 4 | Scopes and estimates | States what will not fit before the deadline instead of after | plan versus actual, with the reduction explained |
| 5 | Notices drift | Detects the gap between documented and actual state before it becomes an incident | a drift or audit report with findings |
| 6 | Onboards someone into their system | Another person operates it without them present | a handover that was tested by that person |

## Not required at this level

- architecture that spans several teams;
- budget and vendor ownership;
- setting standards that bind people outside their own area;
- hiring and performance decisions.

## Boundary cases

- **"Senior by tenure."** If nobody else can operate the system and no decision is documented, the evidence points to middle: ownership without transfer.
- **"Strong in one competency, absent in the rest."** Ownership is the claim, so a gap in backup or patching keeps the claim at middle even if the engineering quality is high.
- **"Ops for others, not for a system."** A person who only executes requests from other teams has no system of their own and no ownership evidence; that is a junior scope executed reliably.

## Related

- [Junior](junior.md) - the level below.
- [Senior](senior.md) - the level above.
- [SEC-05 · Backup and Verified Restore](../core/backup-restore.md) - marker 1 in the language of a competency.
- [DOC-01 · Documentation and Runbooks](../core/documentation.md) - markers 5 and 6.
