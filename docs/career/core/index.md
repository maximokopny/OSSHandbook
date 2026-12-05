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
| SEC-09 | Data classification and retention | planned |
| SEC-10 | Incident detection and escalation | planned |
| NET-01 | Networking fundamentals for operators | planned |
| DOC-01 | Documentation and runbooks | planned |

## Why a shared core

The core is deliberately the same for system administrators, DevOps engineers and developers. In small teams these responsibilities overlap, and a gap in the shared layer — credentials handling, backups, auditing — is not compensated by strength in the specialist layer. A person who automates deployments but keeps credentials in a spreadsheet has automated the deployment of a future incident.
