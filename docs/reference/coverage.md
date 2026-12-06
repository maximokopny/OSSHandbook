---
title: Coverage
parent: Reference
nav_order: 4
---

# Coverage

What actually exists in the handbook, measured rather than planned. The table is updated when a section is added or a batch of pages is completed.

## Software catalogue

| Domain | Tool pages | Licence verified |
|---|---|---|
| [Operating Systems](../operating-systems/index.md) | 17 | 5 (29%) |
| [Virtualization and Compute](../virtualization/index.md) | 13 | 10 (77%) |
| [Containers and Runtimes](../containers/index.md) | 12 | 12 (100%) |
| [Cluster Orchestration](../orchestration/index.md) | 16 | 16 (100%) |
| [Networking](../networking/index.md) | 35 | 31 (89%) |
| [Security](../security/index.md) | 26 | 21 (81%) |
| [Storage](../storage/index.md) | 33 | 25 (76%) |
| [Databases](../databases/index.md) | 13 | 13 (100%) |
| [Development](../development/index.md) | 37 | 31 (84%) |
| [Communications](../communications/index.md) | 45 | 37 (82%) |
| [Observability](../observability/index.md) | 20 | 20 (100%) |
| [Infrastructure Automation](../automation/index.md) | 23 | 23 (100%) |
| [Engineering Systems](../engineering/index.md) | 53 | 28 (53%) |
| [Message Brokers](../message-brokers/index.md) | 3 | 3 (100%) |
| **Total** | **346** | **276 (80%)** |

The remaining pages are listed in the [Licence Backlog](licence-backlog.md) with the reason each one is unresolved.

## Learning material

| Type | Count | Where |
|---|---|---|
| Core competencies | 12 | [Core Competencies](../career/core/index.md) — mandatory for every role |
| Role profiles | 17 | [IT Roles](../roles/index.md) — each mapped to the core |
| Learning paths | 8 | [Learning Paths](../learning-paths/index.md) |
| Tracks | 1 | [Tracks](../career/tracks/index.md) — junior; middle and senior not written |
| Glossary | 1 | [Glossary](../glossary/index.md) |

## Operational material

| Type | Count | Covers |
|---|---|---|
| [Runbooks](../guides/runbooks/index.md) | 6 | Certificates, DNS, disk, mail delivery, backup jobs, unreachable services |
| [Decision pages](../guides/decisions/index.md) | 3 | Reverse proxy, backup tool, relational database |
| [Guides](../guides/index.md) | 10 | Full self-hosted deployments |
| [Recipes](../guides/recipes/index.md) | 10 | One-task procedures |

## Gaps worth naming

1. **Licence coverage is uneven.** Engineering sits at 53%: many products there have no public repository or publish no licence at all.
2. **Decision pages cover three questions out of many.** There is no decision page for container orchestration, log aggregation, monitoring stack or mail server.
3. **Runbooks cover infrastructure, not clusters.** There is nothing for a failing Kubernetes workload or a database that will not start.
4. **Tracks stop at junior.** Middle and senior are not written, and the junior track has not been tested on a real person.
5. **Roles are the classical seventeen.** Analyst and management roles are not written yet.
6. **No versioning.** The handbook describes current tools; there is no way to read the page as it was a year ago.

## How this page stays true

The counts are recomputed when a batch of work lands. A number here that disagrees with the catalogue is a bug, not a rounding error.
