---
title: QEMU
parent: Hypervisors
license: GPL-2.0
status: active
repo: https://github.com/qemu/qemu
last_verified: 2026-12-06
---

# QEMU

QEMU is a generic, open-source machine emulator and virtualiser. It can run unmodified guest operating systems by emulating a full computer, and with KVM acceleration on Linux it provides near-native performance as a hypervisor.

QEMU is the most common user-space front end for KVM virtual machines and also drives emulation in development and testing environments where real hardware is not available.

## Notes for administrators

- Can act as a pure software emulator or as an accelerator alongside KVM/HVF/Xen.
- Supports a very wide range of guest architectures and hardware.
- Frequently combined with libvirt and management platforms such as Proxmox and OpenStack.

## Licence

GPL-2.0 — OSI-approved. Verified from the upstream repository on 2026-12-06.

## Resources

- [QEMU — qemu.org](https://www.qemu.org)
- [QEMU documentation](https://www.qemu.org/docs/)
- [QEMU on GitLab](https://gitlab.com/qemu-project/qemu)