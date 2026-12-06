---
title: SecOps / Security Engineer
parent: IT Roles
---

# SecOps / Security Engineer

SecOps (Security Operations) is the practice of protecting the environment and responding to threats as they are detected. A Security Engineer designs, implements and operates the security controls: monitoring and detection, vulnerability management, access control and incident handling. This page maps the role into its responsibility domains and the concrete technologies that belong to each one.

A profile has two layers: the **core**, mandatory for everyone with production access, and the **role-specific** scope described below.

## Core requirements (mandatory)

See [Core Competencies](../career/core/index.md) for the full requirements. The third column states whether the role owns the competency or only has to respect it.

| ID | Competency | Position in this role |
|---|---|---|
| [SEC-01](../career/core/authentication.md) | Authentication and accounts | Owns review of identity controls |
| [SEC-02](../career/core/secret-management.md) | Secrets and credentials | Owns secrets policy and its audits |
| [SEC-03](../career/core/least-privilege.md) | Least privilege | Owns access reviews |
| [SEC-04](../career/core/patch-management.md) | Patch and vulnerability lifecycle | Owns vulnerability management |
| [SEC-05](../career/core/backup-restore.md) | Backup and verified restore | Understands: backup as a recovery control |
| [SEC-06](../career/core/encryption.md) | Encryption in transit and at rest | Owns cryptographic policy |
| [SEC-07](../career/core/auditing.md) | Auditing and activity logging | Owns detection and log review |
| [SEC-08](../career/core/remote-access.md) | Remote administrative access | Owns remote access policy |
| [SEC-09](../career/core/data-classification.md) | Data classification and retention | Owns data classification policy |
| [SEC-10](../career/core/incident-response.md) | Incident detection and escalation | Owns the incident response process |
| [NET-01](../career/core/networking.md) | Networking fundamentals | Applies: network-based detection |
| [DOC-01](../career/core/documentation.md) | Documentation and runbooks | Owns security runbooks |

## Job duties

1. Operate host and network detection, log aggregation and alerting ([Monitoring and detection](#monitoring-and-detection)).
2. Run vulnerability scanning and prioritization ([Vulnerability management](#vulnerability-management)).
3. Manage identity, access and least-privilege elevation ([Identity and access](#identity-and-access)).
4. Apply hardening baselines and configuration audits ([Hardening and baselines](#hardening-and-baselines)).
5. Respond to and triage security incidents ([Incident handling](#incident-handling)).

## Responsibility domains

### Monitoring and detection

- Host IDS/SIEM: [Wazuh](../security/monitoring/wazuh.md), OSSEC (referenced as text).
- Network IDS/IPS: Suricata, Zeek (referenced as text).
- Behavior-rule engine on firewall logs: [CrowdSec](../networking/intrusion-prevention/crowdsec.md), [Fail2ban](../networking/intrusion-prevention/fail2ban.md).
- Log aggregation for detection: [ELK](../observability/logging/elasticsearch.md), Graylog (referenced as text).
- Vulnerability scanner feeding detection pipelines: [Trivy](../security/monitoring/trivy.md).

### Vulnerability management

- Container and filesystem scanning: [Trivy](../security/monitoring/trivy.md).
- Network vulnerability assessment: [OpenVAS](../security/pentest/openvas.md).
- Discovery and enumeration: [Nmap](../security/pentest/nmap.md).
- Commercial scanners (Nessus, Qualys) and Grype referenced as text.

### Identity and access

- Identity provider / SSO: [Keycloak](../security/authentication/keycloak.md), [Authentik](../security/authentication/authentik.md).
- Directory services: [FreeIPA](../security/directory-services/freeipa.md), [LLDAP](../security/directory-services/lldap.md), [Samba AD DC](../security/directory-services/samba4.md).
- Least-privilege elevation: [sudo](../security/hardening/sudo.md), [doas](../security/hardening/doas.md).

### Hardening and baselines

- Audit and hardening checks: [Lynis](../security/hardening/lynis.md).
- MAC enforcement: [SELinux](../security/hardening/selinux.md), [AppArmor](../security/hardening/apparmor.md).
- Disk and filesystem encryption: [LUKS](../security/cryptography/luks.md), [GNU Privacy Guard](../security/cryptography/gnupg.md).
- Web application firewall: [ModSecurity](../security/waf/modsecurity.md).

### Incident handling

- Detection to response workflow and evidence preservation (process), supported by monitoring and forensics tooling.
- Log integrity and pivoting sources for postmortem analysis: [Wazuh](../security/monitoring/wazuh.md), Graylog (referenced as text).

## Out of scope

- Day-to-day server administration and user help (sysadmin).
- Building application features (developer).
- Writing the CI/CD pipeline (DevOps) - though SecOps reviews it.
- Formal legal and compliance ownership (that is GRC/CISO - overlapping).

## Career path

- **SysAdmin → SecOps** — the natural lateral move for sysadmins who enjoyed hardening and monitoring.
- **SecOps → InfoSec/IR** — specialization into incident response and digital forensics.
- **SecOps ↔ DevSecOps** — SecOps guards the whole environment; DevSecOps embeds security into the software pipeline.

## Related

- [DevSecOps](devsecops.md)
- [InfoSec / Incident Response](infosec.md)
- [System Administrator](sysadmin.md)