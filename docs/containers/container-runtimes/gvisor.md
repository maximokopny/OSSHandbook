---
title: gVisor
parent: Container Runtimes
license: Apache-2.0
status: active
repo: https://github.com/google/gvisor
last_verified: 2026-12-06
---

# gVisor

gVisor is a user-space kernel for containers developed by Google. It intercepts system calls made by containerized applications and handles them in an isolated user-space environment, adding an extra security boundary between the workload and the host kernel.

Its enhanced isolation makes it suitable for running untrusted or multi-tenant workloads, at the cost of some compatibility and performance.

## Licence

Apache-2.0 — OSI-approved. Verified from the upstream repository on 2026-12-06.

## Resources

- [Official website](https://gvisor.dev)
- [Repository](https://github.com/google/gvisor)