---
title: "DOC-01 · Documentation and Runbooks"
parent: Core Competencies
grand_parent: Career
nav_order: 12
competency: DOC-01
level: core
---

# DOC-01 · Documentation and Runbooks

**Requirement:** every service has a named owner and a runbook that lets another engineer operate, diagnose and restore it without asking the author. Documentation lives in version control, not in chat history or in one person's memory.

## Why it matters

- Undocumented infrastructure is a single point of failure that no redundancy compensates for.
- The moment documentation is needed most is the moment its author is unavailable.
- A runbook written but never executed is a hypothesis; only a blind execution proves it works.
- Documentation that drifts from reality is worse than none: it produces confident mistakes.

## Failure modes

| Pattern | Why it fails |
|---|---|
| Knowledge kept in chat or in someone's head | Lost on vacation, resignation or at 03:00 |
| Documentation describing the intended state, not the actual one | Confident wrong actions |
| No owner per service | Nobody notices when it becomes obsolete |
| Runbook without restore and rollback steps | Recovery improvisation during an outage |
| Documentation outside version control | No history, no review, no diff |
| Written once, never reviewed | Decays silently for years |

## Minimum acceptable level (Core)

1. **Service inventory**: name, purpose, owner, where it runs.
2. **Runbook per service**, containing: what it does, dependencies, how to start and stop, how to check health, how to restore, known failure modes, contacts.
3. **Documentation in version control** with reviewable changes.
4. **A review date** on each page, refreshed on every significant change.
5. **A rollback step** in every procedure that changes production.
6. **Blind execution test**: someone other than the author follows the runbook end to end.

## What a mature implementation looks like

- Documentation as code, reviewed in the same pull request as the change it describes.
- Templates per document type: runbook, incident record, decision record, change plan.
- Links from alerts directly to the relevant runbook.
- A documentation debt list, so missing runbooks are tracked like technical debt.
- Postmortem actions that end in documentation updates rather than in good intentions.

## Evidence

1. **Service inventory** with owners.
2. **A runbook** for one critical service.
3. **Review dates** across the documentation set.
4. **A blind execution record**: who executed, what broke, what was corrected.

## Verification

| Question | Passing answer |
|---|---|
| "Show the runbook for this service." | A document with the required sections |
| "The owner is on vacation. Can someone else restore this?" | A successful blind execution is demonstrated or described |
| "This procedure failed. What is the rollback?" | The rollback step exists and is specific |
| "When was this page last checked against reality?" | A date and the change that followed |

## Exercise

1. Choose one service you operate.
2. Write a runbook using the required sections.
3. Ask a colleague who has never operated the service to follow it without your help.
4. Record every point where they stopped, guessed or made a wrong turn.
5. Correct the runbook and repeat the exercise.

**Acceptance criteria:** the second execution completes without verbal assistance; every correction is committed to version control; the page carries a review date.

## Level expectations

| Level | Expectation |
|---|---|
| Junior | Follows runbooks, reports inaccuracies instead of working around them |
| Middle | Writes and tests runbooks, maintains the inventory, keeps documentation current |
| Senior | Sets documentation standards, enforces review, treats documentation as part of delivery |

## Related pages

- [SEC-05 · Backup and Verified Restore](backup-restore.md)
- [SEC-10 · Incident Detection and Escalation](incident-response.md)
- [Documentation](../../development/documentation/index.md)
- [Page Standards](../../reference/page-standards.md)
