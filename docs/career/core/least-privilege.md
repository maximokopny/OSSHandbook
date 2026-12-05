---
title: "SEC-03 · Least Privilege and Separation of Duties"
parent: Core Competencies
grand_parent: Career
nav_order: 3
competency: SEC-03
level: core
---

# SEC-03 · Least Privilege and Separation of Duties

**Requirement:** every identity holds the minimum rights required for its function, for the minimum time. Administrative rights are not the default. Privilege elevation is deliberate, attributable and logged.

## Why it matters

- **Blast radius.** An account that can do everything breaks everything when it is misused or compromised.
- **Accident prevention.** Most outages are caused by an authorised action, not an attacker.
- **Accountability.** When everyone is root, no action can be attributed to a person.
- **Compliance.** Segregation between request, approval and execution is a baseline control in every serious framework.

## Failure modes

| Pattern | Why it fails |
|---|---|
| Everyone in `sudo`/`wheel` "because it is convenient" | No separation, no review, no attribution |
| A single admin account used for daily work and for changes | Every login is privileged; a phishing page gets root |
| Service accounts with full access to the database or the cluster | One leaked config grants everything |
| Permanent access granted for a one-off task | Privilege outlives the need, nobody revokes it |
| Access reviewed only at hiring | Role changes silently accumulate rights |

## Minimum acceptable level (Core)

1. Personal accounts for daily work; separate privileged accounts for administration.
2. Privilege granted by group or role, not by editing a shared password.
3. Direct root login over the network is disabled; elevation goes through `sudo` or an equivalent, and is logged.
4. Service accounts are scoped to the resource they need and recorded with an owner.
5. Access is reviewed after every role change, not only at hiring.
6. Emergency access is documented and its use is visible in the logs.

## What a mature implementation looks like

- Just-in-time elevation with an expiry and an approval step.
- Privileged access management with session recording for critical systems.
- Policy as code: roles defined in the repository and reviewed like any other change.
- Separation of duties for production changes: the author of a change cannot approve it alone.
- Regular entitlement reports compared against the role matrix.

## Evidence

1. **Privilege matrix**: who has which role, and why.
2. **Membership export** of privileged groups (`sudo`, `wheel`, cluster admins) with dates.
3. **Elevation log** showing who used administrative rights and when.
4. **Review record** after the last role change or the last quarter.

## Verification

| Question | Passing answer |
|---|---|
| "Who can become root on this host?" | `sudoers` or group membership is shown |
| "Why does this service account need write access to the whole schema?" | A narrowed grant or a documented justification |
| "How do you grant temporary access?" | A procedure with expiry and approval |
| "Show the last privilege review." | A dated record with decisions |

## Exercise

1. On a test host, create two groups: `ops-read` and `ops-admin`.
2. Grant read-only commands to `ops-read` through `sudoers`.
3. Grant a full administrative command set to `ops-admin`.
4. Create two users, one per group, and prove the boundary: the read-only user is denied a privileged command, and the denial is logged.
5. Add a temporary rule with an expiry date for one user and show how it is removed.

**Acceptance criteria:** the denial is recorded in the authentication log with the identity and the command; the temporary rule has a documented expiry; no user has direct root login.

## Level expectations

| Level | Expectation |
|---|---|
| Junior | Works without standing admin rights, requests elevation when needed |
| Middle | Designs roles and groups, runs entitlement reviews, scopes service accounts |
| Senior | Designs the privilege model, introduces just-in-time access, defines separation of duties |

## Related pages

- [SEC-01 · Authentication and Accounts](authentication.md)
- [SEC-02 · Secrets and Credentials](secret-management.md)
- [SEC-07 · Auditing and Activity Logging](auditing.md)
- [Hardening and MAC](../../security/hardening/index.md)
