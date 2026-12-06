---
title: CRI-O
parent: Container Runtimes
license: Apache-2.0
status: active
repo: https://github.com/cri-o/cri-o
last_verified: 2026-12-06
---

# CRI-O

CRI-O is a lightweight container runtime designed specifically for Kubernetes. It implements the Kubernetes Container Runtime Interface (CRI) and uses runc (or other OCI runtimes) to execute containers, eliminating the need for a separate engine layer.

Its minimal design and focus on standards make it a common choice for Kubernetes clusters that want to avoid Docker's overhead while staying OCI-compliant.

## Licence

Apache-2.0 — OSI-approved. Verified from the upstream repository on 2026-12-06.

## Resources

- [Official website](https://cri-o.io)
- [Repository](https://github.com/cri-o/cri-o)