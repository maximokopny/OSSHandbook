---
title: InfoSec / Incident Response
parent: IT Roles
---

# InfoSec / Incident Response

InfoSec is the security program owner: it writes the policies, runs the audit evidence, and leads incident response end to end. Where SecOps operates the detection tooling, InfoSec decides what is protected, how to respond when something happens, and how to prove compliance. This page maps the role into its responsibility domains and the concrete technologies that belong to each one.

A profile has two layers: the **core**, mandatory for everyone with production access, and the **role-specific** scope described below.

## Core requirements (mandatory)

See [Core Competencies](../career/core/index.md) for the full requirements. The third column states whether the role owns the competency or only has to respect it.

| ID | Competency | Position in this role |
|---|---|---|
| [SEC-01](../career/core/authentication.md) | Authentication and accounts | Owns identity assurance |
| [SEC-02](../career/core/secret-management.md) | Secrets and credentials | Owns response to credential compromise |
| [SEC-03](../career/core/least-privilege.md) | Least privilege | Applies: least privilege review |
| [SEC-04](../career/core/patch-management.md) | Patch and vulnerability lifecycle | Applies: vulnerability oversight |
| [SEC-05](../career/core/backup-restore.md) | Backup and verified restore | Understands: recovery capability and its testing |
| [SEC-06](../career/core/encryption.md) | Encryption in transit and at rest | Owns cryptographic standards |
| [SEC-07](../career/core/auditing.md) | Auditing and activity logging | Owns log retention and evidence handling |
| [SEC-08](../career/core/remote-access.md) | Remote administrative access | Understands: access paths and their weaknesses |
| [SEC-09](../career/core/data-classification.md) | Data classification and retention | Owns data classification |
| [SEC-10](../career/core/incident-response.md) | Incident detection and escalation | Owns incident response and investigation |
| [NET-01](../career/core/networking.md) | Networking fundamentals | Applies: network forensics |
| [DOC-01](../career/core/documentation.md) | Documentation and runbooks | Owns incident response playbooks |

## Job duties

1. Write and maintain security policies, standards and procedures ([Policy and governance](#policy-and-governance)).
2. Operate monitoring, SIEM and endpoint protection ([Monitoring and endpoint protection](#monitoring-and-endpoint-protection)).
3. Lead incident response end to end ([Incident response](#incident-response)).
4. Perform digital forensics on affected systems ([Digital forensics](#digital-forensics)).
5. Run audits and collect compliance evidence ([Audit and compliance evidence](#audit-and-compliance-evidence)).
6. Manage cryptography and secrets hygiene ([Cryptography and secrets hygiene](#cryptography-and-secrets-hygiene)).

## Responsibility domains

### Policy and governance

- Security policy, standards and procedures maintained as versioned documents: [Git](../development/version-control/git.md).
- Risk treatment and control selection (process; frameworks such as ISO 27001 referenced as text).

### Monitoring and endpoint protection

- Host IDS/SIEM and endpoint telemetry: [Wazuh](../security/monitoring/wazuh.md), OSSEC (referenced as text).
- Log collection for SIEM: [ELK](../observability/logging/elasticsearch.md), [Vector](../observability/logging/vector.md), Graylog (referenced as text).

### Incident response

- Detection-to-remediation workflow and evidence preservation (process), supported by monitoring and forensics tooling.
- Remote protection during an active incident: [Fail2ban](../networking/intrusion-prevention/fail2ban.md), [CrowdSec](../networking/intrusion-prevention/crowdsec.md).

### Digital forensics

- Disk image acquisition and analysis: [Guymager](../security/forensics/guymager.md), [Foremost](../security/forensics/foremost.md), [The Sleuth Kit](../security/forensics/sleuth-kit.md).
- Memory forensics: [Volatility](../security/forensics/volatility.md).

### Audit and compliance evidence

- Configuration audit and hardening posture: [Lynis](../security/hardening/lynis.md).
- Cryptographic integrity of recorded evidence: [GNU Privacy Guard](../security/cryptography/gnupg.md), [LUKS](../security/cryptography/luks.md) for at-rest protection.
- Vulnerability posture summary: [OpenVAS](../security/pentest/openvas.md), [Trivy](../security/monitoring/trivy.md).

### Cryptography and secrets hygiene

- Key management and signing: [GNU Privacy Guard](../security/cryptography/gnupg.md).

## Out of scope

- Operating day-to-day security tooling and vulnerability fixing (SecOps - overlapping).
- Embedding scans into delivery pipelines (DevSecOps).
- Server and network administration (sysadmin/network engineer).
- Legal counsel and negotiation (lawyer/CISO level).

## Career path

- **SecOps → InfoSec/IR** — move from operating detection tooling to owning policy and incident command.
- **InfoSec → CISO / Security Architect** — senior path into program and strategy ownership.
- **InfoSec/IR → DevSecOps** — when focus shifts to embedding security into software delivery.

## Related

- [SecOps / Security Engineer](secops.md)
- [DevSecOps](devsecops.md)
- [System Administrator](sysadmin.md)