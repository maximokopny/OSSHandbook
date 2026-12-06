---
title: Frontend Developer
parent: IT Roles
---

# Frontend Developer

The Frontend Developer builds the user interface of web applications: what runs in the browser - HTML, CSS and JavaScript, usually through a framework. The role focuses on UX, interaction, performance in the browser and integration with backend APIs.

A profile has two layers: the **core**, mandatory for everyone with production access, and the **role-specific** scope described below.

## Core requirements (mandatory)

See [Core Competencies](../career/core/index.md) for the full requirements. The third column states whether the role owns the competency or only has to respect it.

| ID | Competency | Position in this role |
|---|---|---|
| [SEC-01](../career/core/authentication.md) | Authentication and accounts | Understands: session and identity flows the UI participates in |
| [SEC-02](../career/core/secret-management.md) | Secrets and credentials | Owns: no secrets in client code; tokens handled correctly |
| [SEC-03](../career/core/least-privilege.md) | Least privilege | Applies: least privilege in client-side permissions |
| [SEC-04](../career/core/patch-management.md) | Patch and vulnerability lifecycle | Applies: dependency and build-tool patching |
| [SEC-05](../career/core/backup-restore.md) | Backup and verified restore | Understands: assets must be reproducible from source |
| [SEC-06](../career/core/encryption.md) | Encryption in transit and at rest | Applies: TLS everywhere, no mixed content |
| [SEC-07](../career/core/auditing.md) | Auditing and activity logging | Understands: client events logged without personal data |
| [SEC-08](../career/core/remote-access.md) | Remote administrative access | Understands: no direct production access is required |
| [SEC-09](../career/core/data-classification.md) | Data classification and retention | Owns: no personal data in client storage beyond the need |
| [SEC-10](../career/core/incident-response.md) | Incident detection and escalation | Understands: how errors surface to the on-call team |
| [NET-01](../career/core/networking.md) | Networking fundamentals | Applies: diagnosing CORS, DNS, TLS and caching |
| [DOC-01](../career/core/documentation.md) | Documentation and runbooks | Owns build and release documentation |

## Job duties

1. Turn designs into interactive UI components ([UI and layout](#ui-and-layout)).
2. Implement client-side logic and state management ([Client-side logic](#client-side-logic)).
3. Secure API integration with the backend ([APIs and data fetching](#apis-and-data-fetching)).
4. Optimize page performance, accessibility and responsiveness ([Performance and quality](#performance-and-quality)).
5. Write unit/E2E tests for the UI ([Testing](#testing)).

## Responsibility domains

### UI and layout

- Languages: [JavaScript/TypeScript](../development/programming-languages/javascript.md), HTML, CSS.
- Frameworks (community, open source): React, Vue, Svelte, Angular.

### Client-side logic

- State management, routing, component libraries.
- Build tooling: Vite, Webpack, esbuild.

### APIs and data fetching

- HTTP/REST, GraphQL, WebSocket.
- [HTTP and related protocols](../foundations/protocols/index.md).

### Performance and quality

- [SonarQube](../development/analysis/sonarqube.md) for static analysis.
- Lighthouse and WebPageTest for performance budgets and field metrics.

### Testing

- Unit and component tests: Vitest, Jest, Testing Library.
- End-to-end: [Playwright](../development/testing/playwright.md), [Cypress](../development/testing/cypress.md), [Selenium](../development/testing/selenium.md).

### Version control

- [Git](../development/version-control/git.md), [GitLab CE](../development/version-control/gitlab.md), [Gitea](../development/version-control/gitea.md).

## Out of scope

- Server-side business logic (backend).
- Database design and migrations (backend/DBA).
- Infrastructure operations (DevOps).

## Career path

- **Frontend → Senior Frontend** — design systems, performance, mentoring.
- **Frontend → Fullstack** — add backend skills (Node.js, databases).
- **Frontend → UX/Design Engineering** — specialized design/tech hybrid.

## Related

- [Backend Developer](backend.md)
- [Fullstack Developer](fullstack.md)
- [Software Engineer](software-engineer.md)