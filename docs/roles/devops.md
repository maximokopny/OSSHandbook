---
title: DevOps Engineer
parent: IT Roles
---

# DevOps Engineer

DevOps unifies development and operations: automate the delivery pipeline, shorten feedback loops, make releases predictable. As a job title it usually means the person who owns CI/CD, infrastructure-as-code, containers and application observability. Because the stack varies a lot between companies, this page maps the role into responsibility domains and the technologies that recur most often in real vacancies.

A profile has two layers: the **core**, mandatory for everyone with production access, and the **role-specific** scope described below.

## Core requirements (mandatory)

All twelve profiles apply to this role; see [Core Competencies](../career/core/index.md) for the full requirements.

| ID | Competency | Why it matters here |
|---|---|---|
| [SEC-01](../career/core/authentication.md) | Authentication and accounts | Pipeline identities and service accounts for runners |
| [SEC-02](../career/core/secret-management.md) | Secrets and credentials | Deploy keys, registry tokens, pipeline secrets |
| [SEC-03](../career/core/least-privilege.md) | Least privilege | Runners must not hold cluster-admin by default |
| [SEC-04](../career/core/patch-management.md) | Patch and vulnerability lifecycle | Base images, build agents, runner hosts |
| [SEC-05](../career/core/backup-restore.md) | Backup and verified restore | State files, cluster state, artefact storage |
| [SEC-06](../career/core/encryption.md) | Encryption in transit and at rest | Ingress TLS, encrypted state, signed artefacts |
| [SEC-07](../career/core/auditing.md) | Auditing and activity logging | Who deployed what, and when |
| [SEC-08](../career/core/remote-access.md) | Remote administrative access | Access to clusters and hosts through SSO or a bastion |
| [SEC-09](../career/core/data-classification.md) | Data classification and retention | No production data in staging environments |
| [SEC-10](../career/core/incident-response.md) | Incident detection and escalation | Rollback decisions and the escalation path |
| [NET-01](../career/core/networking.md) | Networking fundamentals | Diagnosing connectivity, DNS and TLS in pipelines |
| [DOC-01](../career/core/documentation.md) | Documentation and runbooks | Runbooks for pipelines and platforms |

## Job duties

1. Build and maintain CI/CD pipelines for application delivery ([CI/CD](#cicd)).
2. Own infrastructure as code for environments and releases ([Infrastructure as Code](#infrastructure-as-code), [Cloud platforms (often)](#cloud-platforms-often)).
3. Manage container images and orchestrated workloads ([Containers and orchestration](#containers-and-orchestration)).
4. Operate observability for deployed applications: metrics, logs, tracing ([Application observability](#application-observability)).
5. Automate deployments, rollbacks and release feedback loops ([CI/CD](#cicd)).
6. Script and maintain delivery tooling in Bash, Python or Go ([Scripting and languages](#scripting-and-languages)).
7. Collaborate with developers and operations on the delivery pipeline ([CI/CD](#cicd)).

## Responsibility domains

### Containers and orchestration

- Engines: [Docker](../containers/container-engines/docker.md), [Podman](../containers/container-engines/podman.md), [containerd](../containers/container-engines/containerd.md).
- Orchestration: [Kubernetes](../orchestration/schedulers/kubernetes.md), [K3s](../orchestration/schedulers/k3s.md), [Docker Swarm](../orchestration/schedulers/docker-swarm.md).
- Package/install: [Helm](../orchestration/package-management/helm.md), [Kustomize](../orchestration/package-management/kustomize.md).
- Build: [Buildah](../containers/image-builders/buildah.md), [Packer](../automation/provisioning/packer.md).
- Runtime: [CRI-O](../containers/container-runtimes/cri-o.md), [runc](../containers/container-runtimes/runc.md).

### CI/CD

- GitLab CI, GitHub Actions, Jenkins, [Argo CD](../orchestration/gitops/argo-cd.md), [Flux](../orchestration/gitops/flux-cd.md).
- Version control: [Git](../development/version-control/git.md), [GitLab CE](../development/version-control/gitlab.md), [Gitea](../development/version-control/gitea.md).

### Infrastructure as Code

- Provision: [Terraform](../automation/iac/terraform.md), [OpenTofu](../automation/iac/opentofu.md), [Pulumi](../automation/iac/pulumi.md).
- Configure: [Ansible](../automation/configuration-management/ansible.md), [Chef](../automation/configuration-management/chef.md), [Puppet](../automation/configuration-management/puppet.md), [SaltStack](../automation/configuration-management/saltstack.md).
- Secrets: [Vault](../automation/secrets-management/vault.md), [SOPS](../automation/secrets-management/sops.md), [External Secrets](../automation/secrets-management/external-secrets.md).
- State: [etcd](../automation/state-management/etcd.md), [Consul](../automation/state-management/consul.md).

### Application observability

- Metrics: [Prometheus](../observability/monitoring/prometheus.md), [VictoriaMetrics](../observability/monitoring/victoriametrics.md).
- Dashboards: [Grafana](../observability/alerting/grafana.md).
- Logs: [Loki](../observability/logging/loki.md), [ELK/EFK](../observability/logging/elasticsearch.md), [Vector](../observability/logging/vector.md).
- Tracing: [Jaeger](../observability/alerting/jaeger.md).
- Alerting: [Alertmanager](../observability/alerting/alertmanager.md).

### Scripting and languages

- Bash, [Python](../development/programming-languages/python.md), [Go](../development/programming-languages/go.md), [Shell](../development/programming-languages/shell.md).

### Cloud platforms (often)

- [AWS, Azure, GCP](../virtualization/cloud-virtualization/index.md), [OpenStack](../virtualization/cloud-virtualization/openstack.md).

## Out of scope

- Business application features and code (developer).
- Desktops, hardware, user support (sysadmin).
- Formal reliability ownership with SLOs/error budgets (SRE - blurred).
- Security program ownership (SecOps).

## Career path

- **DevOps → SRE** — shift focus from delivery to measurable reliability.
- **DevOps → Platform Engineer** — build the internal platform and shared tooling.
- **DevOps → DevSecOps** — embed security scans and policy checks into the pipeline.

## Related

- [SRE](sre.md)
- [Platform Engineer](platform-engineer.md)
- [DevSecOps](devsecops.md)
- [System Administrator](sysadmin.md)
- [Core Competencies](../career/core/index.md)
