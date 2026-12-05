---
title: "SEC-02 · Secrets and Credentials"
parent: Core Competencies
grand_parent: Career
nav_order: 2
competency: SEC-02
level: core
---

# SEC-02 · Secrets and Credentials

This competency defines the minimum acceptable handling of every credential used in your systems: passwords, SSH keys, API tokens, database accounts, certificates and recovery codes.

It is deliberately blunt, because this is the competency where small environments most often fail and where the failure stays invisible until it is exploited.

**Requirement:** every credential is created, stored, shared, rotated and revoked through a controlled process. Plaintext storage is not permitted anywhere — not in documents, spreadsheets, chat, tickets, shell history, configuration files, repositories or terminal back-ups.

## Why it matters

- One reused password turns a leak on an unrelated website into company-wide access.
- Credentials in configuration files spread silently: they end up in back-ups, support bundles, screenshots, forks and CI logs.
- Without an audit trail nobody can answer "who had access to the billing account last Tuesday".
- Revoking access on offboarding is only possible if you know where the credentials are. If they live in someone's head, access cannot be revoked at all.
- A shared "admin" account removes accountability: an action in the logs cannot be attributed to a person.

## Failure modes

| Pattern | Why it fails |
|---|---|
| Passwords in Excel, notes, chat or a wiki page | No access control, no audit, no revocation; copies multiply |
| One shared account per system | Actions cannot be attributed to a person |
| Same password across services | Single leak compromises every service |
| Secrets committed to Git | History keeps them; forks and clones spread them |
| Secrets in `docker-compose.yml`, `.env` or Ansible defaults | Reachable from back-ups and repositories |
| No rotation after staff leaves | Former employee retains access |
| "It's only an internal network" | Internal networks are where lateral movement happens |

## Minimum acceptable level (Core)

A person or a team meets SEC-02 when all of the following are true:

1. **A password manager is in use by every administrator**, with unique passwords per service.
2. **Machine credentials live in a secret store**, not in the repository: a vault, or encrypted files when a vault is not justified.
3. **Accounts are named.** Administrative actions use personal accounts with roles, not a shared login.
4. **MFA is enabled** on the password manager, on the secret store and on remote administrative access.
5. **Rotation and revocation are documented**, including the time window for offboarding.
6. **A break-glass procedure exists** and is stored offline, so a vault outage does not lock the team out of its own infrastructure.

## What a mature implementation looks like

The difference between "a password manager" and an audited secret management process is measurable:

- The vault is integrated with the identity provider ([FreeIPA](../../security/directory-services/freeipa.md), LDAP, SAML/OIDC), so access follows group membership rather than a manual list.
- Every read of a secret is written to an audit log, exported to central storage and retained.
- Services receive short-lived or dynamic credentials instead of static passwords.
- Access to production secrets requires approval, and sensitive operations require a second person.
- Rotation is automated where the target system allows it.
- The CI pipeline scans commits for secrets and fails on a match.

## Proprietary counterparts

Large organisations usually solve SEC-02 with commercial products. The requirements stay the same; only the implementation differs. This table exists so that a reader recognises the terms in job descriptions — and knows the open alternative.

| Proprietary implementation | What it provides | Open alternative |
|---|---|---|
| Microsoft Entra ID (formerly Azure AD) | identities, groups, conditional access | [FreeIPA](../../security/directory-services/freeipa.md), [Samba4](../../security/directory-services/samba4.md), [LLDAP](../../security/directory-services/lldap.md) with [Keycloak](../../security/authentication/keycloak.md) or [Authentik](../../security/authentication/authentik.md) |
| Azure Key Vault, AWS Secrets Manager, Google Secret Manager | managed secret storage with audit | [OpenBao](../../automation/secrets-management/openbao.md), [Vault](../../automation/secrets-management/vault.md), [SOPS](../../automation/secrets-management/sops.md) with [age](../../automation/secrets-management/age.md) |
| CyberArk, BeyondTrust | privileged access management, session recording | [OpenBao](../../automation/secrets-management/openbao.md) with short-lived SSH certificates and a jump host |
| 1Password Business, Bitwarden cloud | team vaults with access control | self-hosted Bitwarden/Vaultwarden, KeePassXC with a shared database |
| HashiCorp Vault Enterprise | namespaces, replication, HSM support | [OpenBao](../../automation/secrets-management/openbao.md) |

Two cautions follow from this table.

First, the boundary between open and proprietary moves. HashiCorp moved Vault and Terraform to the Business Source Licence in 2023; the community forks OpenBao and OpenTofu continue under open licences. Check the licence of the version you actually deploy, not the reputation of the project.

Second, a commercial product is not automatically the more mature choice for a small environment. A managed vault with audit and MFA is a real advantage at scale; at five servers, a self-hosted vault plus a documented rotation procedure covers the same requirement at a fraction of the cost.

## Evidence

A specialist demonstrates SEC-02 with artefacts, not with an opinion:

1. **Inventory** of credential types and where each type is stored.
2. **Audit export** showing who opened a specific record and when.
3. **Access policy**: who may read which secrets, and who approves.
4. **Offboarding procedure** with an explicit revocation step and its time limit.
5. **Repository scan report** proving no credentials are committed to code.

## Verification

Questions a reviewer asks, and the answers that pass:

| Question | Passing answer |
|---|---|
| "Show me the password for service X." | A vault record is opened in front of the reviewer |
| "Who read the production database credential last month?" | An audit query is run and the result is shown |
| "An administrator leaves today. What happens and by when?" | A documented procedure with a time limit and a named owner |
| "A token leaked into a CI log five minutes ago. What now?" | Revoke, rotate, check the audit log, notify — in that order |
| "Where does the break-glass credential live?" | Offline, sealed, with a documented access procedure |

## Exercise

Produce the artefacts yourself in a lab:

1. Deploy [OpenBao](../../automation/secrets-management/openbao.md) or [Vault](../../automation/secrets-management/vault.md) in a container.
2. Enable an audit device and write the log to a file.
3. Create two policies: one that can read a path, one that cannot.
4. Create two identities and assign one policy to each.
5. Store three secrets: a database password, an API token and a TLS key.
6. Prove the restriction: the read succeeds for one identity and is denied for the other.
7. Rotate one secret and show both the old and the new audit entries.
8. Revoke one identity and show that access stops immediately.

**Acceptance criteria:** the audit log shows every read attempt with the identity, timestamp and path; the denied request is logged as a denial; rotation and revocation produce observable entries. A screenshot of the log is not enough — the raw log file is the artefact.

If a full vault is overkill for the environment, the same exercise is valid with [SOPS](../../automation/secrets-management/sops.md) and a Git repository: encrypted values, a reviewable diff and a documented key custody procedure. The competency is about the process; the tool is a consequence.

## Level expectations

| Level | Expectation |
|---|---|
| Junior | Uses the team password manager correctly; never stores a credential in a file; recognises a leaked secret and reports it |
| Middle | Administers the vault: policies, groups, integrations; performs rotation; explains the threat model |
| Senior | Designs the scheme: identity integration, audit retention, dynamic credentials, break-glass, review cadence |

## Where it applies

SEC-02 is part of the core for every role, and it is written into the profiles of [System Administrator](../../roles/sysadmin.md), [DevOps Engineer](../../roles/devops.md) and [Platform Engineer](../../roles/platform-engineer.md). In practice it is the first competency to check in a small environment, because everything else — backups, monitoring, access control — depends on credentials being trustworthy.

## Common objections

These arguments come up whenever the practice is introduced. Each has a factual answer that does not require agreement on values.

**"We are too small for this."** The cost of a password manager is a few hours of setup. The cost of a compromised mailbox or router credential is measured in days of recovery plus disclosure obligations. Small size changes the probability, not the consequence.

**"It slows us down."** Autofill is faster than searching a chat history for a password that may have been rotated. The slowdown is real only during migration.

**"I remember all of them."** Memory is a single point of failure with no back-up, no audit and no way to revoke it when the person is unavailable.

**"A password manager can be hacked."** Compare threat models, not absolutes: a managed vault with MFA and audit is strictly better than plaintext files, which any local process, back-up or screenshot can read.

**"We have nothing worth stealing."** Credentials are the target, not the data. Access to a mail server, a router or a hosting panel is valuable on its own as a foothold.

## Related pages

- [Secrets management tools](../../automation/secrets-management/index.md)
- [Vault](../../automation/secrets-management/vault.md), [OpenBao](../../automation/secrets-management/openbao.md), [SOPS](../../automation/secrets-management/sops.md), [Sealed Secrets](../../automation/secrets-management/sealed-secrets.md)
- [Authentication and SSO](../../security/authentication/index.md)
- [Directory services](../../security/directory-services/index.md)
- [Core Competencies](index.md)
