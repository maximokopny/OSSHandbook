---
title: HashiCorp Vault
parent: Secrets Management
license: BUSL-1.1
status: source-available
repo: https://github.com/hashicorp/vault
docs: https://developer.hashicorp.com/vault/docs
alternatives: [openbao, sops]
last_verified: 2026-12-05
---

# HashiCorp Vault

HashiCorp Vault is a source-available platform for centralized secret management, providing secure storage, dynamic generation, and controlled access to secrets such as passwords, API keys, and certificates. It focuses on strong encryption of data at rest, fine-grained access policies, audit logging, and secret rotation, making it a de facto standard for managing secrets in production environments.

## Key features

- Encrypted key-value storage with automatic secret versioning and lease management
- Dynamic secrets for databases, cloud providers, and services
- Multiple authentication backends including tokens, LDAP, OpenID Connect, and Kubernetes
- Fine-grained access policies and comprehensive audit logging
- Encryption-as-a-service through a transit secrets engine

## Licence

BUSL-1.1 — source-available, not OSI-approved. Verified from the upstream `LICENSE` file on 2026-12-05.

HashiCorp moved Vault from MPL-2.0 to the Business Source Licence in 2023. The BUSL permits most uses but restricts offering the software as a competing managed service; each release converts to MPL-2.0 four years after publication. The open fork is [OpenBao](openbao.md) under MPL-2.0.

## Resources

- [Official documentation](https://www.vaultproject.io)
- [Repository](https://github.com/hashicorp/vault)
