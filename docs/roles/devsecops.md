---
title: DevSecOps
parent: IT Roles
---

# DevSecOps

DevSecOps embeds security into the software delivery lifecycle instead of bolting it on at the end. The practitioner extends the DevOps pipeline with automated checks: scanning code, dependencies and container images for vulnerabilities, detecting secrets, and enforcing policy as code. This page maps the role into its responsibility domains and the concrete technologies that belong to each one.

A profile has two layers: the **core**, mandatory for everyone with production access, and the **role-specific** scope described below.

## Core requirements (mandatory)

See [Core Competencies](../career/core/index.md) for the full requirements. The third column states whether the role owns the competency or only has to respect it.

| ID | Competency | Position in this role |
|---|---|---|
| [SEC-01](../career/core/authentication.md) | Authentication and accounts | Applies: identity in pipelines |
| [SEC-02](../career/core/secret-management.md) | Secrets and credentials | Owns secrets in CI and CD |
| [SEC-03](../career/core/least-privilege.md) | Least privilege | Applies: least privilege for runners |
| [SEC-04](../career/core/patch-management.md) | Patch and vulnerability lifecycle | Owns vulnerability scanning in the pipeline |
| [SEC-05](../career/core/backup-restore.md) | Backup and verified restore | Understands: recovery of pipeline state and artefacts |
| [SEC-06](../career/core/encryption.md) | Encryption in transit and at rest | Owns signing and TLS in the pipeline |
| [SEC-07](../career/core/auditing.md) | Auditing and activity logging | Owns the pipeline audit trail |
| [SEC-08](../career/core/remote-access.md) | Remote administrative access | Applies: access to runners and agents |
| [SEC-09](../career/core/data-classification.md) | Data classification and retention | Applies: no production data in CI |
| [SEC-10](../career/core/incident-response.md) | Incident detection and escalation | Owns security escalation from the pipeline |
| [NET-01](../career/core/networking.md) | Networking fundamentals | Applies: diagnosing pipeline connectivity |
| [DOC-01](../career/core/documentation.md) | Documentation and runbooks | Owns documentation of security gates |

## Job duties

1. Embed SAST and DAST checks into the delivery pipeline ([SAST and DAST](#sast-and-dast)).
2. Scan dependencies and container images for vulnerabilities ([Dependency and image scanning](#dependency-and-image-scanning)).
3. Centralize and protect secrets for applications and pipelines ([Secrets management](#secrets-management)).
4. Enforce compliance and security policy as code ([Policy as code](#policy-as-code)).
5. Harden the software supply chain and GitOps delivery ([Secure supply chain and GitOps](#secure-supply-chain-and-gitops)).

## Responsibility domains

### SAST and DAST

- Static application security testing: SonarQube (self-hosted, see [SonarQube](../development/analysis/sonarqube.md)); Semgrep, CodeQL (referenced as text).
- Dynamic application security testing: OWASP ZAP, Burp Suite (referenced as text).

### Dependency and image scanning

- Container and filesystem vulnerability scanning: [Trivy](../security/monitoring/trivy.md).
- SBOM and supply-chain metadata: syft, Grype (referenced as text).
- Registry hygiene and image signing: cosign/Sigstore (referenced as text).

### Secrets management

- Central secrets engine: [Vault](../automation/secrets-management/vault.md), [OpenBao](../automation/secrets-management/openbao.md).
- Git-encrypted secrets: [SOPS](../automation/secrets-management/sops.md), [age](../automation/secrets-management/age.md).
- In-cluster reconciliation: [Sealed Secrets](../automation/secrets-management/sealed-secrets.md), [External Secrets](../automation/secrets-management/external-secrets.md).

### Policy as code

- OPA (Open Policy Agent) and Conftest (referenced as text) for policy checks over configs and IaC.
- Kubernetes admission policy: Kyverno (referenced as text).
- Infrastructure validation at apply time: [Terraform](../automation/iac/terraform.md), [OpenTofu](../automation/iac/opentofu.md) with policy gates.

### Secure supply chain and GitOps

- Controlled delivery of commit to production: [Argo CD](../orchestration/gitops/argo-cd.md), [Flux](../orchestration/gitops/flux-cd.md).
- Version control and merge-request review: [GitLab CE](../development/version-control/gitlab.md), [Gitea](../development/version-control/gitea.md), [Forgejo](../development/version-control/forgejo.md).
- Provenance and SLSA conformance (referenced as text).

## Out of scope

- Operating the whole enterprise security program (SecOps/CISO).
- Building application features (developer).
- Manual penetration testing engagements (pentester).
- Day-to-day infrastructure operations (sysadmin/DevOps).

## Career path

- **DevOps → DevSecOps** — DevOps engineers who add security automation to their pipelines grow into this.
- **DevSecOps ↔ SecOps** — DevSecOps guards the pipeline; SecOps guards the environment; they exchange findings constantly.
- **DevSecOps → Security Architect** — long-term senior path.

## Related

- [SecOps / Security Engineer](secops.md)
- [DevOps Engineer](devops.md)
- [InfoSec / Incident Response](infosec.md)