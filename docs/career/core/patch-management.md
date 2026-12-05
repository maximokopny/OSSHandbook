---
title: "SEC-04 · Patch and Vulnerability Lifecycle"
parent: Core Competencies
grand_parent: Career
nav_order: 4
competency: SEC-04
level: core
---

# SEC-04 · Patch and Vulnerability Lifecycle

**Requirement:** every system in scope is inventoried with its version, patched on a defined schedule, and tracked against known vulnerabilities. Critical vulnerabilities have a shorter path to remediation than routine updates, and end-of-life software is identified before it becomes a liability.

## Why it matters

- Most successful intrusions use a vulnerability that had a patch available for months.
- Without an inventory there is no answer to "are we affected?" when a critical CVE is published.
- End-of-life software stops receiving fixes entirely; the risk is structural, not a backlog item.
- A patching process without a reboot and verification step produces "patched" systems that still run the old kernel.

## Failure modes

| Pattern | Why it fails |
|---|---|
| "We patch when something breaks" | Patches arrive after the incident |
| No asset inventory with versions | Impact of a new CVE cannot be assessed |
| Updates applied but the service is never restarted | The vulnerable binary keeps running |
| A single maintenance window per year | Critical fixes wait for months |
| Unsupported distributions and runtime versions | No fix exists to apply |
| Container images built once and never rebuilt | The base image ages silently |

## Minimum acceptable level (Core)

1. **Inventory**: every host and service is listed with its OS and major component versions.
2. **Schedule**: a recurring patch window with an owner.
3. **SLA by severity**: a documented maximum time for critical fixes, shorter than for routine updates.
4. **Verification**: after patching, the running version is checked and the result recorded.
5. **Emergency path**: a procedure for out-of-band fixes that does not wait for the window.
6. **EOL tracking**: unsupported software is listed with a planned replacement date.

## What a mature implementation looks like

- Automated updates for the base OS, with staged rollout and a canary group.
- A vulnerability scanner whose results are triaged, not simply collected.
- Subscription to vulnerability feeds, including the CISA KEV catalogue, and a rule that exploited vulnerabilities jump the queue.
- Image rebuild pipelines so containers are never older than their base image.
- A patching dashboard that shows the age of the oldest unpatched critical finding.

## Evidence

1. **Inventory export** with versions and last patch date.
2. **Patch log** for the last two cycles, including reboots.
3. **SLA report**: how many critical findings exceeded the target time.
4. **EOL list** with replacement dates.

## Verification

| Question | Passing answer |
|---|---|
| "When was this host last patched, and what version is running now?" | A dated log entry and a verified running version |
| "A critical CVE was published today. What happens?" | A named procedure with an owner and a time limit |
| "Which systems run end-of-life software?" | A list with planned replacements |
| "Show me an unpatched critical finding older than the SLA." | The report exists, with a reason and a deadline |

## Exercise

1. Take a test host and produce an inventory of installed packages with versions.
2. Enable automatic security updates (`unattended-upgrades` on Debian/Ubuntu, `dnf-automatic` on RHEL family).
3. Apply updates, reboot, and record the running kernel version before and after.
4. Build a container image, scan it with a vulnerability scanner, rebuild it with an updated base and rescan.
5. Produce a one-page report: what was vulnerable, what was fixed, what remains and by when.

**Acceptance criteria:** the report shows the before/after versions; the remaining findings have an owner and a deadline; the process can be repeated on schedule without manual invention.

## Level expectations

| Level | Expectation |
|---|---|
| Junior | Applies updates in the window, verifies the version, reports failures |
| Middle | Owns the schedule and the inventory, triages scanner results, handles the emergency path |
| Senior | Designs the lifecycle, sets SLAs, introduces canary rollouts and EOL planning |

## Related pages

- [SEC-05 · Backup and Verified Restore](backup-restore.md)
- [SEC-07 · Auditing and Activity Logging](auditing.md)
- [Configuration Management](../../automation/configuration-management/index.md)
- [Sources and Licensing](../../reference/sources.md)
