---
title: "SEC-06 · Encryption in Transit and at Rest"
parent: Core Competencies
grand_parent: Career
nav_order: 6
competency: SEC-06
level: core
---

# SEC-06 · Encryption in Transit and at Rest

**Requirement:** data is encrypted in transit for every connection that crosses a trust boundary, and at rest wherever the storage medium can be lost, stolen or copied. Keys are stored separately from the data they protect, and certificate expiry is monitored rather than discovered.

## Why it matters

- An expired certificate is the most common self-inflicted outage in small environments.
- Traffic inside a "trusted network" is visible to anything that reaches that network — including a compromised workstation.
- An unencrypted backup on removable media turns a lost disk into a reportable data breach.
- Keys stored next to the encrypted data provide the appearance of encryption, not its effect.

## Failure modes

| Pattern | Why it fails |
|---|---|
| Self-signed certificates everywhere, verification disabled in clients | Encryption without authentication; man-in-the-middle becomes trivial |
| "Internal traffic does not need TLS" | Lateral movement reads it in clear text |
| Certificates renewed manually, nobody tracks expiry | Outage at the least convenient moment |
| Unencrypted database or backup files | One stolen disk exposes everything |
| Keys in the same repository, bucket or directory as the data | Encryption defeated by a single compromise |
| Obsolete TLS versions and ciphers kept "for compatibility" | Known-broken protocols still in use |

## Minimum acceptable level (Core)

1. **TLS on every external service**, with certificates from a trusted authority and automated renewal where possible.
2. **Certificate inventory** with expiry dates and an alert before expiry.
3. **Encryption at rest** for laptops, removable media and every backup copy.
4. **Key separation**: keys are not stored with the data; custody is documented.
5. **No disabled verification**: no `--insecure`, no `verify=False`, no "ignore certificate errors" in production.
6. **Defined TLS baseline**: minimum protocol version and cipher policy, applied consistently.

## What a mature implementation looks like

- Internal TLS or mTLS between services, not only at the edge.
- Automated issuance and renewal through ACME or an internal certificate authority.
- Centralised key management with rotation and an audit trail of key use.
- Database-level encryption with keys held in a separate store.
- Regular review of the certificate inventory and of protocol support.

## Evidence

1. **Certificate inventory** with issuer, expiry and owner.
2. **Configuration excerpt** showing the TLS baseline in force.
3. **Confirmation of backup encryption** and where the key is kept.
4. **Key custody record** naming who can decrypt what.

## Verification

| Question | Passing answer |
|---|---|
| "When does this certificate expire, and what happens then?" | A date, and an automated renewal or a calendar entry with an owner |
| "Where is the key for this backup?" | A separate location with a named custodian |
| "Show the TLS configuration for this service." | A configuration file or command output, not a description |
| "Is any client in production skipping verification?" | A search result, with an explanation for each exception |

## Exercise

1. Obtain a certificate from a public authority in staging mode, or issue one from an internal authority.
2. Configure a web server with it and confirm the chain with `openssl s_client`.
3. Set up automatic renewal and verify that the reload happens without downtime.
4. Disable an obsolete protocol version and show that it is refused.
5. Create an encrypted backup repository and demonstrate that the key is required to read it.

**Acceptance criteria:** the certificate chain validates; the obsolete protocol is rejected; the backup cannot be opened without the key; renewal is scheduled and observable.

## Level expectations

| Level | Expectation |
|---|---|
| Junior | Notices expiring certificates, never disables verification |
| Middle | Automates issuance and renewal, maintains the inventory, applies the TLS baseline |
| Senior | Designs the key management model, internal PKI and rotation policy |

## Related pages

- [SEC-02 · Secrets and Credentials](secret-management.md)
- [SEC-05 · Backup and Verified Restore](backup-restore.md)
- [Cryptography](../../security/cryptography/index.md)
- [Secrets Management](../../automation/secrets-management/index.md)
