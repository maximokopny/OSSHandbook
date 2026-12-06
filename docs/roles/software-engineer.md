---
title: Software Engineer
parent: IT Roles
---

# Software Engineer

The Software Engineer develops, tests and maintains software products. This is the umbrella role for anyone writing production code; specialized variants are listed separately (Frontend, Backend, Fullstack) plus language-focused specializations such as Python or Java developers.

A profile has two layers: the **core**, mandatory for everyone with production access, and the **role-specific** scope described below.

## Core requirements (mandatory)

See [Core Competencies](../career/core/index.md) for the full requirements. The third column states whether the role owns the competency or only has to respect it.

| ID | Competency | Position in this role |
|---|---|---|
| [SEC-01](../career/core/authentication.md) | Authentication and accounts | Owns service identities |
| [SEC-02](../career/core/secret-management.md) | Secrets and credentials | Owns secrets handling in code |
| [SEC-03](../career/core/least-privilege.md) | Least privilege | Applies: least privilege for services |
| [SEC-04](../career/core/patch-management.md) | Patch and vulnerability lifecycle | Applies: dependency and image patching |
| [SEC-05](../career/core/backup-restore.md) | Backup and verified restore | Understands: recovery owned by operations; migrations reversible |
| [SEC-06](../career/core/encryption.md) | Encryption in transit and at rest | Applies: TLS and key handling |
| [SEC-07](../career/core/auditing.md) | Auditing and activity logging | Owns application audit logging |
| [SEC-08](../career/core/remote-access.md) | Remote administrative access | Understands: production access via approved paths |
| [SEC-09](../career/core/data-classification.md) | Data classification and retention | Owns data classification inside the service |
| [SEC-10](../career/core/incident-response.md) | Incident detection and escalation | Applies: failure signals reach on-call |
| [NET-01](../career/core/networking.md) | Networking fundamentals | Applies: diagnosing connectivity from the application |
| [DOC-01](../career/core/documentation.md) | Documentation and runbooks | Owns design and API documentation |

## Job duties

1. Design, implement and maintain application features ([Development](#development)).
2. Write and review code with peers (code review).
3. Test changes at unit and integration level ([Testing](#testing)).
4. Integrate with databases, APIs and external services ([Databases](#databases), [APIs and services](#apis-and-services)).
5. Work with source control and CI/CD environments ([Version control](#version-control)).
6. Debug and fix production issues ([Debugging](#debugging)).

## Responsibility domains

### Development

- Languages: [Python](../development/programming-languages/python.md), [Go](../development/programming-languages/go.md), [C/C++](../development/programming-languages/cpp.md), [Rust](../development/programming-languages/rust.md), [Java](../development/programming-languages/index.md), [JavaScript/TypeScript](../development/programming-languages/javascript.md).
- IDEs/editors: [VS Code](../development/workspace/vscode.md), [Neovim](../development/workspace/neovim.md), [Emacs](../development/workspace/emacs.md).

### Version control

- [Git](../development/version-control/git.md), [GitLab CE](../development/version-control/gitlab.md), [GitHub/Gitea](../development/version-control/gitea.md), [LazyGit](../development/version-control/lazygit.md).

### Testing

- Frameworks and E2E: [Selenium](../development/testing/selenium.md), [Cypress](../development/testing/cypress.md), [Playwright](../development/testing/playwright.md).
- Static analysis: [SonarQube](../development/analysis/sonarqube.md).

### Databases

- Relational: [PostgreSQL](../databases/relational/postgresql.md), [MySQL/MariaDB](../databases/relational/mariadb.md).
- NoSQL: [Redis](../databases/nosql/redis.md), [MongoDB](../databases/nosql/mongodb.md).

### APIs and services

- Web servers/proxies: [Nginx](../communications/web/nginx.md), [HAProxy](../communications/web/haproxy.md).
- Message brokers: [RabbitMQ](../message-brokers/rabbitmq.md), [Kafka](../message-brokers/kafka.md).

### Debugging

- [GDB](../development/debugging/gdb.md), [Valgrind](../development/debugging/valgrind.md).
- [strace](../development/debugging/strace.md), [ltrace](../development/debugging/ltrace.md) for syscall and library tracing.

## Out of scope

- Operating servers and infrastructure (sysadmin/DevOps).
- Security program ownership (SecOps).
- Network design (network engineer).

## Career path

- **Software Engineer → Senior/Lead** — architecture, mentoring, system design.
- **Software Engineer → Staff/Principal** — cross-team technical leadership.
- **Software Engineer → DevOps/Platform** — when you move into infrastructure tooling.

## Related

- [Frontend Developer](frontend.md)
- [Backend Developer](backend.md)
- [Fullstack Developer](fullstack.md)