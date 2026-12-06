---
title: Flux CD
parent: GitOps and Delivery
license: Apache-2.0
status: active
repo: https://github.com/fluxcd/flux2
last_verified: 2026-12-06
---

# Flux CD

Flux CD (Flux) is a set of open-source technologies for automated continuous delivery on Kubernetes using the GitOps model. It keeps the cluster state synchronised with a Git repository, applying source-controlled manifests and managing Helm releases declaratively.

Flux is a CNCF graduated project that provides source, Kustomize and Helm controllers, giving a flexible toolkit for delivering applications and infrastructure driven entirely by git.

## Notes for administrators

- Synchronises cluster state from Git and remediates drift automatically.
- Supports both plain YAML manifests and Helm releases via dedicated controllers.
- Integrates with image automation and dependency update workflows.

## Licence

Apache-2.0 — OSI-approved. Verified from the upstream repository on 2026-12-06.

## Resources

- [Flux CD documentation](https://fluxcd.io)
- [Flux2 on GitHub](https://github.com/fluxcd/flux2)
- [Flux getting started](https://fluxcd.io/get-started/)