---
title: "SEC-10 · Incident Detection and Escalation"
parent: Core Competencies
grand_parent: Career
nav_order: 10
competency: SEC-10
level: core
---

# SEC-10 · Incident Detection and Escalation

**Requirement:** an incident is recognised, classified by severity, escalated to a named person within a defined time, and recorded. Fixing the symptom silently is not acceptable handling; the record and the follow-up are part of the response.

## Why it matters

- An incident handled quietly by one person is a single point of failure: when that person is unavailable, the context is lost.
- Without severity levels, every alert is treated as equally urgent, which in practice means none is.
- Without a record, the same failure recurs and no prevention is possible.
- Regulated incidents have disclosure deadlines; the clock starts at detection, not at the moment someone decides to report.

## Failure modes

| Pattern | Why it fails |
|---|---|
| "Fixed it, didn't tell anyone" | No record, no learning, no visibility for the people accountable |
| No severity scale | Escalation is decided by mood, not by impact |
| Contact list in someone's head | Unavailable exactly when needed |
| Postmortem only for catastrophes | Recurring small incidents never analysed |
| Blame-oriented review | Facts are hidden, the next incident is worse |
| No detection at all | The incident is discovered by a customer |

## Minimum acceptable level (Core)

1. **Severity levels** with concrete criteria: impact, scope, duration.
2. **Contact and escalation path** with names, roles and time limits per severity.
3. **An incident record**: what happened, when, who was involved, what was done.
4. **Postmortem** for every incident above a stated threshold, blameless and factual.
5. **At least one detection source** that is not a customer complaint: an alert, a monitor or a scheduled check.
6. **Disclosure obligations** identified in advance for the data classes involved.

## What a mature implementation looks like

- Alerting tied to symptoms that matter, with a tested delivery path to a human.
- Runbooks per incident type, so response does not start from a blank page.
- Measured detection and recovery times, reviewed over time.
- Postmortems with action items that have owners and dates, tracked to closure.
- Communication templates for customers and management prepared before they are needed.

## Evidence

1. **Severity matrix** with criteria.
2. **Contact sheet** with roles and escalation times.
3. **Incident record** from the last real event.
4. **Postmortem** for the last significant incident, with action items.
5. **Alert configuration** and evidence that it reached a person.

## Verification

| Question | Passing answer |
|---|---|
| "The database is down at 03:00. What do you do?" | A named path: who is called, in what order, within what time |
| "Show the last incident record." | A dated document with timeline and actions |
| "What was the last postmortem, and what changed after it?" | A document and a completed action item |
| "How would you learn about a failure before a customer does?" | An alert, demonstrated |

## Exercise

1. Take one realistic failure: a full disk, an expired certificate or a failed backup.
2. Trigger it in a lab and record the time of detection.
3. Classify it by severity using your own matrix.
4. Follow the escalation path and record who was contacted and when.
5. Write the incident record and a short blameless postmortem with two action items.

**Acceptance criteria:** detection time is recorded; severity is justified; the escalation follows the documented path; the postmortem contains causes and actions with owners, not blame.

## Level expectations

| Level | Expectation |
|---|---|
| Junior | Reports incidents instead of hiding them, follows the escalation path |
| Middle | Classifies severity, writes incident records and postmortems, maintains alerts |
| Senior | Designs detection and escalation, sets thresholds, drives follow-up to closure |

## Related pages

- [SEC-07 · Auditing and Activity Logging](auditing.md)
- [SEC-09 · Data Classification and Retention](data-classification.md)
- [Visualization and Alerting](../../observability/alerting/index.md)
- [Security Monitoring and Detection](../../security/monitoring/index.md)
