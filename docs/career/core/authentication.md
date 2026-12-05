---
title: "SEC-01 · Authentication and Accounts"
parent: Core Competencies
grand_parent: Career
nav_order: 1
competency: SEC-01
level: core
---

# SEC-01 · Authentication and Accounts

**Requirement:** every person and every automated process acts under a unique, named identity. Administrative access requires multi-factor authentication. Credentials are never shared between people, and every account has a named owner.

## Why it matters

- **Attribution.** A shared account makes the audit log useless: the log says "admin", not who.
- **Revocation.** An account without an owner cannot be disabled when the person leaves, because nobody knows it exists.
- **Blast radius.** One reused administrator password compromises every system it opens.
- **Detection.** A named account with MFA turns a stolen password into a failed login instead of a breach.

## Failure modes

| Pattern | Why it fails |
|---|---|
| One shared "admin" login for the team | No attribution, no revocation, password never rotated |
| Generic accounts (`test`, `backup`, `monitoring`) without an owner | Forgotten, never reviewed, often with excessive rights |
| MFA "available but optional" | Bypassed by the first person in a hurry |
| The same local administrator password on every host | Lateral movement in a single step |
| Accounts of former employees still active | Access survives employment |

## Minimum acceptable level (Core)

1. Named accounts for people, service accounts for processes. No shared human logins.
2. MFA on administrative interfaces, remote access, the password manager and the secret store.
3. Privileged accounts are separate from day-to-day accounts.
4. Every account has an owner recorded in the inventory.
5. Joiner/mover/leaver process: access granted on request, reviewed on role change, revoked on exit within a documented window.
6. Emergency shared access exists only as a documented break-glass procedure.

## What a mature implementation looks like

- Single sign-on with group-based access: [Keycloak](../../security/authentication/keycloak.md), [Authentik](../../security/authentication/authentik.md) or [FreeIPA](../../security/directory-services/freeipa.md).
- Conditional access: device or network conditions, not only a password.
- Passkeys or passwordless authentication where the protocol supports it.
- Periodic access reviews with a recorded decision per account.
- Automated deprovisioning tied to the HR system rather than to a reminder in chat.

## Evidence

1. **Identity inventory**: account, owner, purpose, last review date.
2. **MFA coverage report**: share of privileged accounts protected by MFA.
3. **Access review record** with decisions and dates.
4. **Offboarding procedure** with an explicit revocation step and its time limit.

## Verification

| Question | Passing answer |
|---|---|
| "Show me every account with administrative rights." | A list from the identity provider or `sudoers`, not from memory |
| "Who owns the `backup` account?" | A named person in the inventory |
| "How is MFA enforced on the router?" | The configuration or policy is shown |
| "An employee left yesterday. Is their access gone?" | The account is disabled and the timestamp is shown |

## Exercise

1. Deploy [Keycloak](../../security/authentication/keycloak.md) or [Authentik](../../security/authentication/authentik.md).
2. Create two users and one group.
3. Enable TOTP for both.
4. Grant access to a test application through the group only.
5. Remove one user from the group and show that access is lost without touching the application.
6. Disable the second account and show the failed login in the logs.

**Acceptance criteria:** group membership drives access; disabling an account blocks login immediately; both events are visible in the audit log with the identity and timestamp.

## Level expectations

| Level | Expectation |
|---|---|
| Junior | Uses a personal account, never shares credentials, enables MFA when asked |
| Middle | Administers users and groups, runs access reviews, explains the joiner/mover/leaver flow |
| Senior | Designs the identity model, integrates systems, defines the review cadence and break-glass procedure |

## Related pages

- [SEC-02 · Secrets and Credentials](secret-management.md)
- [SEC-03 · Least Privilege and Separation of Duties](least-privilege.md)
- [SEC-08 · Remote Administrative Access](remote-access.md)
- [Authentication and SSO](../../security/authentication/index.md)
- [Directory services](../../security/directory-services/index.md)
