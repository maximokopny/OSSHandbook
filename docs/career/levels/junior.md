---
title: Junior
parent: Levels
nav_order: 1
---

# Junior

**Claim:** completes a bounded task correctly, on a system someone else is responsible for, and stops before causing damage.

The defining property is not how much a person knows. It is that the blast radius of their mistakes is limited by the procedure, the review and their own willingness to ask.

## Markers

| # | Marker | What it looks like | Evidence |
|---|---|---|---|
| 1 | Follows a written procedure | Executes a runbook without improvising; reports every point where the text did not match reality | the runbook with those notes, corrected afterwards |
| 2 | Asks before irreversible actions | Deletions, firewall changes, permission grants and data migrations are confirmed before, not explained after | a change log or review thread where the question was asked |
| 3 | Leaves the system in a known state | No orphan processes, no unexplained cron entries, no half-finished migrations | host inventory that matches the host |
| 4 | Reads evidence instead of guessing | Logs, exit codes and packet captures before any change | a diagnosis written from output rather than from memory |
| 5 | Keeps credentials out of files and chat | Vault in use, environment files not committed, nothing pasted into tickets | credential inventory with no plaintext entries |
| 6 | Escalates on time | Knows the threshold of their authority and uses it before the deadline | incidents where escalation happened early enough to matter |

## Not required at this level

- design or capacity decisions, and choosing between alternatives;
- owning an on-call rotation alone;
- reviewing other people's changes as an authority;
- mentoring, hiring, budget.

## Boundary cases

- **"Knows the tool, never finished a task."** Below junior. Knowledge without a finished artefact is not a level.
- **"Does the work, hides the mistakes."** Fails markers 2 and 6 regardless of technical skill; this is the one pattern that keeps a capable person at junior indefinitely.
- **"Works alone by necessity."** A sole administrator of a small environment is often junior in method and senior in exposure at the same time. The rubric measures the method: without review, marker 1 and 2 have no evidence and the claim stays open.

## Related

- [Junior track](../tracks/junior.md) - the programme that produces the artefacts above.
- [Middle](middle.md) - the next level.
- [SEC-03 · Least Privilege](../core/least-privilege.md) - markers 2 and 3 in the language of a competency.
