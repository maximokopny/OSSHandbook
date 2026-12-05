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
| SEC-01 | Authentication and accounts | planned |
| [SEC-02](secret-management.md) | Secrets and credentials management | **published** |
| SEC-03 | Least privilege and separation of duties | planned |
| SEC-04 | Patch and vulnerability lifecycle | planned |
| SEC-05 | Backup and verified restore | planned |
| SEC-06 | Encryption in transit and at rest | planned |
| SEC-07 | Auditing and activity logging | planned |
| SEC-08 | Remote administrative access | planned |
| SEC-09 | Data classification and retention | planned |
| SEC-10 | Incident detection and escalation | planned |
| NET-01 | Networking fundamentals for operators | planned |
| DOC-01 | Documentation and runbooks | planned |

## Why a shared core

The core is deliberately the same for system administrators, DevOps engineers and developers. In small teams these responsibilities overlap, and a gap in the shared layer — credentials handling, backups, auditing — is not compensated by strength in the specialist layer. A person who automates deployments but keeps credentials in a spreadsheet has automated the deployment of a future incident.
