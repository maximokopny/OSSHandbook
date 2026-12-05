---
title: Core Competencies
parent: Career
nav_order: 1
has_children: true
---

# Core Competencies

The core layer is what every IT specialist must satisfy before a role profile applies at all. It does not depend on the domain, the vendor stack or the size of the company.

Each competency has a stable ID so that role profiles, tracks and exercises can reference it without duplicating text.

| ID | Competency | Status |
|---|---|---|
| [SEC-01](authentication.md) | Authentication and accounts | **published** |
| [SEC-02](secret-management.md) | Secrets and credentials management | **published** |
| [SEC-03](least-privilege.md) | Least privilege and separation of duties | **published** |
| [SEC-04](patch-management.md) | Patch and vulnerability lifecycle | **published** |
| [SEC-05](backup-restore.md) | Backup and verified restore | **published** |
| [SEC-06](encryption.md) | Encryption in transit and at rest | **published** |
| [SEC-07](auditing.md) | Auditing and activity logging | **published** |
| [SEC-08](remote-access.md) | Remote administrative access | **published** |
| [SEC-09](data-classification.md) | Data classification and retention | **published** |
| [SEC-10](incident-response.md) | Incident detection and escalation | **published** |
| [NET-01](networking.md) | Networking fundamentals for operators | **published** |
| [DOC-01](documentation.md) | Documentation and runbooks | **published** |

## Who must comply

The core applies to anyone who has, or can obtain, access to production systems, credentials or customer data — regardless of job title. That includes system administrators, DevOps and SRE engineers, developers with production access, database administrators, analysts working with real data, and managers who hold administrative accounts.

It does not apply to people who never touch those systems; for them the relevant material is the glossary and the domain pages.

This is also why the core is not nested inside any single role profile: it is a condition of access, not a property of a profession. A developer who deploys to production does not acquire the system administrator's job, but does acquire the same baseline.

## Why a shared core

The core is deliberately the same for system administrators, DevOps engineers and developers. In small teams these responsibilities overlap, and a gap in the shared layer — credentials handling, backups, auditing — is not compensated by strength in the specialist layer. A person who automates deployments but keeps credentials in a spreadsheet has automated the deployment of a future incident.
