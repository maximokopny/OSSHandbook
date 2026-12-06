---
title: Backend Developer
parent: IT Roles
---

# Backend Developer

The Backend Developer builds the server side of applications: business logic, data processing, APIs, integration with databases and external services. The role often specializes by language (Python, Java, Go, C#, PHP, Ruby...), but the responsibility domains stay the same.

A profile has two layers: the **core**, mandatory for everyone with production access, and the **role-specific** scope described below.

## Core requirements (mandatory)

See [Core Competencies](../career/core/index.md) for the full requirements. The third column states whether the role owns the competency or only has to respect it.

| ID | Competency | Position in this role |
|---|---|---|
| [SEC-01](../career/core/authentication.md) | Authentication and accounts | Owns service identities |
| [SEC-02](../career/core/secret-management.md) | Secrets and credentials | Owns secrets in code and configuration |
| [SEC-03](../career/core/least-privilege.md) | Least privilege | Applies: service accounts scoped to the application |
| [SEC-04](../career/core/patch-management.md) | Patch and vulnerability lifecycle | Applies: dependencies and base images are patched |
| [SEC-05](../career/core/backup-restore.md) | Backup and verified restore | Understands: recovery is owned by operations; migrations must be reversible |
| [SEC-06](../career/core/encryption.md) | Encryption in transit and at rest | Owns TLS on outbound calls and correct verification |
| [SEC-07](../career/core/auditing.md) | Auditing and activity logging | Owns application audit logging for security events |
| [SEC-08](../career/core/remote-access.md) | Remote administrative access | Understands: production access follows approved paths |
| [SEC-09](../career/core/data-classification.md) | Data classification and retention | Owns handling and retention of the data the service stores |
| [SEC-10](../career/core/incident-response.md) | Incident detection and escalation | Applies: failures reach the people on call |
| [NET-01](../career/core/networking.md) | Networking fundamentals | Applies: diagnosing timeouts, DNS and TLS from the application side |
| [DOC-01](../career/core/documentation.md) | Documentation and runbooks | Owns API documentation and the service runbook |

## Job duties

1. Design and implement server-side business logic ([Server-side development](#server-side-development)).
2. Build and maintain APIs (REST, GraphQL, gRPC) ([APIs](#apis)).
3. Model, store and query data ([Databases and storage](#databases-and-storage)).
4. Integrate external services and message flows ([Integration and messaging](#integration-and-messaging)).
5. Ensure security, performance and reliability of endpoints ([Security and performance](#security-and-performance)).
6. Write automated tests for services ([Testing](#testing)).

## Responsibility domains

### Server-side development

- Languages (choose by team): [Python](../development/programming-languages/python.md), [Java](../development/programming-languages/index.md), [Go](../development/programming-languages/go.md), [C#](../development/programming-languages/index.md), PHP, Ruby.
- Frameworks: Django/FastAPI, Spring Boot, ASP.NET Core, Laravel, Rails (open source).

### APIs

- REST, GraphQL, gRPC; [HTTP](../foundations/protocols/index.md), [TLS](../foundations/standards/index.md).
- API gateways: [Traefik](../networking/load-balancing/traefik.md), [Nginx](../communications/web/nginx.md), [Envoy](../networking/load-balancing/envoy.md).

### Databases and storage

- Relational: [PostgreSQL](../databases/relational/postgresql.md), [MySQL/MariaDB](../databases/relational/mariadb.md).
- NoSQL/cache: [Redis](../databases/nosql/redis.md), [MongoDB](../databases/nosql/mongodb.md).
- Search: [Elasticsearch](../observability/logging/elasticsearch.md).

### Integration and messaging

- [RabbitMQ](../message-brokers/rabbitmq.md), [Kafka](../message-brokers/kafka.md).

### Security and performance

- [LUKS and cryptography concepts](../security/cryptography/index.md), OWASP basics, caching, profiling.

### Testing

- [Selenium](../development/testing/selenium.md), [Cypress](../development/testing/cypress.md), unit-level with pytest/JUnit.

## Out of scope

- UI/browser work (frontend).
- Infrastructure and deployment pipelines (DevOps) - though backend devs use them.
- Deep database administration (DBA).

## Career path

- **Backend → Senior Backend** — system design, scale, mentoring.
- **Backend → Fullstack** — add frontend skills.
- **Backend → DevOps/Platform** — infrastructure-oriented backend.

## Related

- [Frontend Developer](frontend.md)
- [Fullstack Developer](fullstack.md)
- [Software Engineer](software-engineer.md)
- [DBA](dba.md)