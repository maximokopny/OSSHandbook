---
title: "SEC-07 · Auditing and Activity Logging"
parent: Core Competencies
grand_parent: Career
nav_order: 7
competency: SEC-07
level: core
---

# SEC-07 · Auditing and Activity Logging

**Requirement:** security-relevant events are recorded centrally, with synchronised time, a defined retention period and restricted access. The question "who did what, and when" must be answerable from records, not from memory.

## Why it matters

- Without logs, an incident cannot be reconstructed and an accusation cannot be resolved.
- Logs stored only on the affected host disappear together with the host — or are edited by whoever compromised it.
- Unsynchronised clocks make correlation between systems impossible.
- Logs that nobody queries are storage cost without benefit: retention must be paired with at least a basic review.

## Failure modes

| Pattern | Why it fails |
|---|---|
| Logs exist only on the local disk | Lost with the host, editable by an intruder |
| No time synchronisation | Events from different systems cannot be ordered |
| Retention "until the disk fills" | Either lost too early or kept without control |
| Logs readable by every administrator | The person under investigation can edit the evidence |
| Credentials and tokens written into logs | The log becomes a new secret store |
| No alerting on authentication failures or privilege escalation | Nobody notices until the incident is external |

## Minimum acceptable level (Core)

1. **Central collection** for at least: authentication events, privilege escalation, configuration changes and service start/stop.
2. **Time synchronisation** on every host, verified rather than assumed.
3. **Defined retention period** appropriate to the organisation, enforced by configuration.
4. **Restricted access**: read access to logs is itself a privileged action.
5. **No secrets in logs**: tokens, passwords and session identifiers are filtered.
6. **At least one alert** on a security-relevant pattern — repeated failed logins or a new privileged account.

## What a mature implementation looks like

- A central pipeline with parsing and correlation, not a raw file dump.
- Tamper-evident storage: write-once targets or an append-only remote endpoint.
- Dashboards for authentication anomalies, privilege changes and configuration drift.
- Retention aligned with legal and contractual requirements, documented rather than defaulted.
- Log review as a scheduled task with a record, not an intention.

## Evidence

1. **Log source inventory**: which systems send which events, and where they land.
2. **Retention configuration** and the actual oldest available record.
3. **A sample query** answering a concrete question, with results.
4. **Alert rules** with a demonstrated firing.
5. **Time synchronisation check** across two hosts.

## Verification

| Question | Passing answer |
|---|---|
| "Show failed logins for the last 24 hours." | A query is executed in front of the reviewer |
| "Who added a user to the admin group last week?" | The event is found with identity and timestamp |
| "What is the retention period, and prove it." | Configuration plus the oldest stored record |
| "Can the person under investigation delete these logs?" | Access is restricted and the target is append-only |

## Exercise

1. Deploy a log collector (for example [Loki](../../observability/logging/index.md) or a remote syslog target).
2. Ship authentication logs from two hosts.
3. Verify that clocks agree within a stated tolerance.
4. Query failed logins and privilege escalations for the last day.
5. Create an alert for repeated failed logins and trigger it deliberately.
6. Confirm that a token or password does not appear in the collected logs.

**Acceptance criteria:** events from both hosts appear with correct timestamps; the query returns the expected entries; the alert fires; no secret material is present in the log output.

## Level expectations

| Level | Expectation |
|---|---|
| Junior | Knows where logs live and never disables auditing |
| Middle | Maintains collection, retention and alerts; answers investigative queries |
| Senior | Designs the logging architecture, retention policy and evidence handling |

## Related pages

- [SEC-03 · Least Privilege and Separation of Duties](least-privilege.md)
- [SEC-08 · Remote Administrative Access](remote-access.md)
- [Centralized Logging](../../observability/logging/index.md)
- [Security Monitoring and Detection](../../security/monitoring/index.md)
