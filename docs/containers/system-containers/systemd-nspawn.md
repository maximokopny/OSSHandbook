---
title: Docker in systemd-nspawn
parent: System Containers
license: LGPL-2.1
status: active
repo: https://github.com/systemd/systemd
last_verified: 2026-12-06
---

# systemd-nspawn

systemd-nspawn is a tool for running a full Linux distribution or command in a light-weight namespace container, using the same kernel and featuring an init system managed by systemd. It can boot an entire OS tree with its own systemd as PID 1, resembling a containerized virtual machine.

It is a native systemd alternative to LXC for running system containers on machines already using systemd.

## Licence

LGPL-2.1 — OSI-approved. Verified from the upstream repository on 2026-12-06. LGPL-2.1, the licence of the systemd project.

## Resources

- [Documentation](https://www.freedesktop.org/software/systemd/man/latest/systemd-nspawn.html)