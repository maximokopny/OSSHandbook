---
title: Docker Swarm
parent: Cluster Schedulers
license: Apache-2.0
status: active
repo: https://github.com/moby/swarmkit
last_verified: 2026-12-06
---

# Docker Swarm

Docker Swarm is the native, built-in clustering and scheduling feature of Docker Engine. It turns a group of Docker hosts into a single virtual host, letting you deploy services declaratively with built-in load balancing, service discovery and rolling updates.

For teams that already use Docker, Swarm offers a simple path to orchestration without learning a new platform, trading some of the power of Kubernetes for much lower operational complexity.

## Notes for administrators

- Built into Docker Engine, so there is no separate product to install.
- Uses the same Compose-style model, extended with a Swarm service definition.
- Supports rolling updates, scaling and encrypted overlay networks out of the box.

## Licence

Apache-2.0 — OSI-approved. Verified from the upstream repository on 2026-12-06. Apache-2.0 for SwarmKit. Docker Engine itself follows the same licence, while Docker Desktop is proprietary.

## Resources

- [Docker Swarm overview](https://docs.docker.com/engine/swarm/)
- [Docker Swarm mode concepts](https://docs.docker.com/engine/swarm/key-concepts/)
- [Docker on GitHub](https://github.com/docker)