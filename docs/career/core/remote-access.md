---
title: "SEC-08 · Remote Administrative Access"
parent: Core Competencies
grand_parent: Career
nav_order: 8
competency: SEC-08
level: core
---

# SEC-08 · Remote Administrative Access

**Requirement:** administrative access from outside the trusted network goes through a controlled channel: key-based authentication, a bastion or access proxy, and a logged session. Password authentication on administrative interfaces is disabled, and every key or certificate belongs to a named person.

## Why it matters

- An SSH service with password authentication on a public address is found by scanners within hours and attacked continuously.
- A shared private key cannot be revoked for one person without breaking everyone else.
- Direct exposure of administrative panels to the internet removes every layer of defence except the application's own login form.
- Without session logs, a compromised credential leaves no trace of what was done with it.

## Failure modes

| Pattern | Why it fails |
|---|---|
| SSH with password authentication exposed to the internet | Brute force and credential stuffing succeed eventually |
| `PermitRootLogin yes` | The most valuable account is reachable directly |
| One shared key copied to every laptop and stored in a repository | No attribution, no revocation |
| Administrative panel bound to `0.0.0.0` "temporarily" | Becomes permanent and is indexed by scanners |
| Keys without a passphrase and without an expiry | A stolen laptop gives permanent access |
| VPN without MFA | One password is the entire perimeter |

## Minimum acceptable level (Core)

1. **Key-based SSH only**; password authentication disabled on every administrative interface.
2. **No direct root login**; administrative work happens through `sudo` from a named account.
3. **A single entry point** for remote administration: a bastion host, a VPN or an access proxy.
4. **MFA on the entry point**, not only on the destination host.
5. **Key inventory**: each key belongs to a person, has an owner and a removal procedure.
6. **Session visibility**: authentication and command activity reach the central log (see [SEC-07](auditing.md)).

## What a mature implementation looks like

- Short-lived SSH certificates issued by an internal authority instead of static keys.
- Access proxied through an identity-aware gateway, with per-request authorisation.
- Session recording for privileged operations on critical systems.
- Automatic key and certificate expiry, with renewal tied to employment status.
- A documented break-glass path for the case when the identity provider is unavailable.

## Evidence

1. **Configuration excerpt** for `sshd` or the equivalent, showing the authentication policy.
2. **Key inventory** with owners and last use.
3. **Entry-point configuration**: bastion, VPN or proxy, with MFA enabled.
4. **Log excerpt** showing a successful and a failed administrative login.

## Verification

| Question | Passing answer |
|---|---|
| "How do you connect to this host from home?" | The documented path is demonstrated |
| "Is password authentication disabled?" | The effective configuration is shown |
| "Who holds a key that can reach production?" | An inventory with owners |
| "An employee leaves. How is their access removed today?" | A concrete revocation step, performed |

## Exercise

1. On a test host, set `PermitRootLogin no` and `PasswordAuthentication no`.
2. Create a key pair with a passphrase for a named user, and confirm that password login is refused.
3. Configure a second host as a jump host and reach the first host only through it.
4. Trigger a failed login and show the event in the central log.
5. Revoke the key and demonstrate that access is lost.

**Acceptance criteria:** password login fails; root login is refused; the jump path works; the failed attempt is logged with source address and identity; revocation is immediate.

## Level expectations

| Level | Expectation |
|---|---|
| Junior | Uses the approved access path, never shares keys |
| Middle | Administers `sshd` policy, bastion and VPN, maintains the key inventory |
| Senior | Designs the access architecture: certificates, proxy, session recording, break-glass |

## Related pages

- [SEC-01 · Authentication and Accounts](authentication.md)
- [SEC-07 · Auditing and Activity Logging](auditing.md)
- [VPN](../../networking/vpn/index.md)
- [Authentication and SSO](../../security/authentication/index.md)
