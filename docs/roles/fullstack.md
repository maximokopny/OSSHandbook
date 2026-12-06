---
title: Fullstack Developer
parent: IT Roles
---

# Fullstack Developer

The Fullstack Developer works across the whole application: frontend (UI) and backend (logic, APIs, data) in a single role. In small teams this is the default "one developer builds the product" position; in large teams it usually means competence in both areas with a deeper focus on one side.

A profile has two layers: the **core**, mandatory for everyone with production access, and the **role-specific** scope described below.

## Core requirements (mandatory)

See [Core Competencies](../career/core/index.md) for the full requirements. The third column states whether the role owns the competency or only has to respect it.

| ID | Competency | Position in this role |
|---|---|---|
| [SEC-01](../career/core/authentication.md) | Authentication and accounts | Owns service identities and user authentication |
| [SEC-02](../career/core/secret-management.md) | Secrets and credentials | Owns secrets on both the server and the client side |
| [SEC-03](../career/core/least-privilege.md) | Least privilege | Applies: scoped service accounts and client permissions |
| [SEC-04](../career/core/patch-management.md) | Patch and vulnerability lifecycle | Applies: dependencies patched on both ends |
| [SEC-05](../career/core/backup-restore.md) | Backup and verified restore | Understands: recovery is owned by operations; migrations reversible |
| [SEC-06](../career/core/encryption.md) | Encryption in transit and at rest | Applies: TLS end to end |
| [SEC-07](../career/core/auditing.md) | Auditing and activity logging | Owns audit logs for security-relevant actions |
| [SEC-08](../career/core/remote-access.md) | Remote administrative access | Understands: production access follows approved paths |
| [SEC-09](../career/core/data-classification.md) | Data classification and retention | Owns data handling across the stack |
| [SEC-10](../career/core/incident-response.md) | Incident detection and escalation | Applies: alerts reach the on-call team |
| [NET-01](../career/core/networking.md) | Networking fundamentals | Applies: diagnosing across browser, network and server |
| [DOC-01](../career/core/documentation.md) | Documentation and runbooks | Owns service documentation |

## Job duties

1. Build the user interface and client-side interactions ([Frontend](#frontend)).
2. Implement server-side logic and APIs ([Backend](#backend)).
3. Model and query data ([Databases](#databases-and-storage)).
4. Integrate services and message brokers ([Integration](#integration-and-messaging)).
5. Deploy and run the application in collaboration with DevOps ([Delivery and operations](#delivery-and-operations)).

## Responsibility domains

### Frontend

- [JavaScript/TypeScript](../development/programming-languages/javascript.md), HTML, CSS.
- Frameworks: React, Vue, Svelte, Angular.
- [Playwright/Cypress/Selenium](../development/testing/cypress.md) for UI tests.

### Backend

- [Python](../development/programming-languages/python.md), [Go](../development/programming-languages/go.md), [Java](../development/programming-languages/index.md), Node.js.
- Frameworks: Django/FastAPI, Spring Boot, Express/NestJS.

### APIs and web

- REST, GraphQL; [HTTP](../foundations/protocols/index.md).
- [Nginx](../communications/web/nginx.md), [HAProxy](../communications/web/haproxy.md).

### Databases and storage

- [PostgreSQL](../databases/relational/postgresql.md), [MySQL/MariaDB](../databases/relational/mariadb.md).
- [Redis](../databases/nosql/redis.md), [MongoDB](../databases/nosql/mongodb.md).

### Integration and messaging

- [RabbitMQ](../message-brokers/rabbitmq.md), [Kafka](../message-brokers/kafka.md).

### Delivery and operations

- [Git](../development/version-control/git.md), [GitLab CE](../development/version-control/gitlab.md).
- Containers: [Docker](../containers/container-engines/docker.md) (basics).
- [CI/CD](../orchestration/gitops/argo-cd.md) (basics).

## Out of scope

- Deep infrastructure engineering (DevOps/SRE).
- Full database administration (DBA).
- Formal UX research (design).

## Career path

- **Fullstack → Senior Fullstack** — end-to-end ownership of a product domain.
- **Fullstack → Backend/Frontend specialization** — deeper focus as the team grows.
- **Fullstack → Tech Lead** — architectural ownership.

## Related

- [Frontend Developer](frontend.md)
- [Backend Developer](backend.md)
- [Software Engineer](software-engineer.md)