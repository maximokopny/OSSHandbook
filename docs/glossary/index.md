---
title: Glossary
parent: Theory
nav_order: 4
has_children: false
---

# Glossary

A quick-reference dictionary of terms used across the encyclopedia. Each entry gives a short definition, links to the related pages in the wiki, and tags for faster navigation. Where a term is ambiguous (for example "orchestration" in different contexts), the entry explains the difference.

## Contents

- [Automation](#automation)
- [Backup](#backup)
- [Choreography](#choreography)
- [CI/CD](#cicd)
- [Configuration Management](#configuration-management)
- [Container](#container)
- [Firewall](#firewall)
- [Infrastructure as Code (IaC)](#infrastructure-as-code-iac)
- [Kubernetes](#kubernetes)
- [Microservices](#microservices)
- [Monolith](#monolith)
- [Observability](#observability)
- [Orchestration](#orchestration)
- [Provisioning](#provisioning)
- [Replication](#replication)
- [Snapshot](#snapshot)
- [SSO (Single Sign-On)](#sso-single-sign-on)
- [Stateful vs Stateless](#stateful-vs-stateless)
- [Virtualization](#virtualization)
- [VPN](#vpn)

## Automation

Automation is the ability of a system to perform a single, well-defined task without human intervention: running a script, copying a file, restarting a service. It is the building block of everything below. When many automated tasks must run in a coordinated way, see [Orchestration](#orchestration).

- **Tags:** `#automation` `#fundamentals`
- **See also:** [Automation domain](../automation/index.md)

## Backup

Backup is the process of creating a recoverable copy of data so it can be restored after loss or corruption. Backups differ from [Snapshots](#snapshot) and [Replication](#replication): a backup is a deliberate, stored copy, typically off-host.

- **Tags:** `#storage` `#resilience`
- **See also:** [Backup and Disaster Recovery](../storage/backup/index.md), [Backup guide](../guides/backup-restic-borg.md)

## Choreography

Choreography is a **decentralized** coordination model: there is no central controller; each service reacts to events and knows what to do next. It is the opposite of [Orchestration](#orchestration), where a central coordinator drives every step. Choreography suits event-driven systems (for example Apache Kafka): services publish events and subscribe to the events they care about.

- **Tags:** `#coordination` `#events` `#architecture`
- **See also:** [Message Brokers](../message-brokers/index.md), [Kafka](../message-brokers/kafka.md)

## CI/CD

CI/CD (Continuous Integration / Continuous Delivery or Deployment) is the practice of automatically building, testing and delivering code changes. CI runs tests on every commit; CD takes the tested artifact and ships it to staging or production. It is a core practice of the [DevOps role](../roles/devops.md).

- **Tags:** `#development` `#delivery` `#automation`
- **See also:** [GitLab CI and GitOps](../orchestration/gitops/index.md), [Gitea guide](../guides/git-server-gitea.md)

## Configuration Management

Configuration Management is the discipline of describing and enforcing the desired state of servers and applications (packages, files, services) via code, typically with tools such as Ansible, Puppet or Chef. It is related to but distinct from [Infrastructure as Code](#infrastructure-as-code-iac), which provisions resources rather than configuring existing ones.

- **Tags:** `#automation` `#server`
- **See also:** [Configuration Management](../automation/configuration-management/index.md)

## Container

A container is a lightweight, isolated environment that packages an application with its dependencies, sharing the host kernel. Containers are lighter than [Virtualization](#virtualization) (VMs) and are the standard unit of modern application deployment.

- **Tags:** `#containerization` `#runtime`
- **See also:** [Container Engines](../containers/container-engines/index.md), [Container Runtimes](../containers/container-runtimes/index.md)

## Firewall

A firewall is a security system that filters network traffic based on rules (ports, addresses, protocols). It is the first line of defense between trusted and untrusted networks.

- **Tags:** `#security` `#network`
- **See also:** [Firewalls](../networking/firewalls/index.md)

## Infrastructure as Code (IaC)

Infrastructure as Code is the practice of defining and managing infrastructure (servers, networks, cloud resources) through declarative or procedural code instead of manual configuration. Terraform and Pulumi are the most common tools. It is closely related to [Configuration Management](#configuration-management), which handles the software state on already-provisioned machines.

- **Tags:** `#automation` `#cloud`
- **See also:** [Infrastructure as Code](../automation/iac/index.md)

## Kubernetes

Kubernetes is an open-source platform for [orchestrating](#orchestration) containerized applications: it schedules containers, scales them, and keeps them running. It is the de-facto standard for container [orchestration](#orchestration) in production.

- **Tags:** `#containerization` `#orchestration`
- **See also:** [Kubernetes](../orchestration/schedulers/kubernetes.md), [K3s](../orchestration/schedulers/k3s.md)

## Microservices

Microservices is an architecture where an application is split into small, independently deployable services that communicate over a network. Each service can be scaled and deployed on its own. The opposite is a [Monolith](#monolith). Microservices are typically run in [Containers](#container) and managed by an [orchestrator](#orchestration).

- **Tags:** `#architecture` `#development`
- **See also:** [Cluster Orchestration](../orchestration/index.md)

## Monolith

A monolith is an application built as a single deployable unit: all features and modules run in one process. It is simpler to build and operate at small scale, but harder to scale and evolve than [Microservices](#microservices).

- **Tags:** `#architecture` `#development`

## Observability

Observability is the ability to understand the internal state of a system from its external outputs: [metrics](#observability), logs and traces. It goes beyond monitoring by focusing on actionable insight and fast debugging.

- **Tags:** `#monitoring` `#reliability`
- **See also:** [Observability legacy domain](../observability/index.md)

## Orchestration

Orchestration is the **centralized** coordination of multiple automated tasks or services, driven by a single controller that decides the order and state of every step. The term is used in several contexts:

1. **Container orchestration** — managing containers and microservices at runtime (Kubernetes, Nomad).
2. **Deployment/infrastructure orchestration** — coordinating provisioning and configuration of systems (often overlaps with [IaC](#infrastructure-as-code-iac) and [Configuration Management](#configuration-management)).
3. **Data orchestration** — coordinating data pipelines and ETL steps (Apache Airflow).
4. **Business process orchestration (BPM)** — coordinating people and systems in business workflows (Camunda).

The opposite model is [Choreography](#choreography), where there is no central controller and services react to events.

- **Tags:** `#coordination` `#architecture` `#runtime`
- **See also:** [Cluster Orchestration](../orchestration/index.md), [Automation](../automation/index.md)

## Provisioning

Provisioning is the process of creating and preparing infrastructure resources (servers, VMs, cloud instances, storage) so they can be used. It happens before [Configuration Management](#configuration-management) applies software settings. Packer, Vagrant and Cloud-Init are provisioning tools.

- **Tags:** `#automation` `#infrastructure`
- **See also:** [Provisioning](../automation/provisioning/index.md)

## Replication

Replication is the process of keeping identical copies of data on multiple nodes in real time, for high availability or load distribution. It differs from [Backup](#backup) (a stored recoverable copy) and [Snapshot](#snapshot) (a point-in-time image).

- **Tags:** `#storage` `#data`
- **See also:** [Distributed Storage](../storage/distributed/index.md)

## Snapshot

A snapshot is a point-in-time, low-cost copy of a filesystem or volume state, usually instant and space-efficient (copy-on-write). Snapshots are often used for quick rollback, but are not a substitute for [Backup](#backup) because they typically live on the same storage.

- **Tags:** `#storage` `#resilience`
- **See also:** [ZFS and Btrfs snapshots](../storage/backup/index.md)

## SSO (Single Sign-On)

Single Sign-On is an authentication mechanism that lets a user log in once and access multiple applications without re-entering credentials. It is built on standards such as OAuth 2.0, OIDC and SAML.

- **Tags:** `#security` `#identity`
- **See also:** [Authentication and SSO](../security/authentication/index.md), [Keycloak](../security/authentication/keycloak.md)

## Stateful vs Stateless

A service is **stateless** if it does not store data between requests (each request is independent and can be served by any replica). A **stateful** service keeps data across requests (databases, message queues, caches), which makes scaling and failover harder. The distinction is fundamental for [orchestration](#orchestration) and storage design.

- **Tags:** `#architecture` `#storage`

## Virtualization

Virtualization is the technology that lets multiple operating systems run on one physical machine by emulating hardware (VMs), or by isolating kernel resources (containers). VMs provide full isolation at the cost of overhead; [Containers](#container) share the host kernel and are more lightweight.

- **Tags:** `#virtualization` `#infrastructure`
- **See also:** [Virtualization and Compute](../virtualization/index.md)

## VPN

A VPN (Virtual Private Network) creates an encrypted tunnel that lets a remote user or site securely join a private network over the public internet.

- **Tags:** `#network` `#security`
- **See also:** [VPN](../networking/vpn/index.md)