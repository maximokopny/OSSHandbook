---
title: Valgrind
parent: Debugging and Profiling
license: GPL-3.0
status: active
last_verified: 2026-12-06
---

# Valgrind

Valgrind is a framework of instrumentation tools for dynamically analyzing programs. Its most famous tool, Memcheck, detects memory leaks, invalid memory access, use of uninitialized memory and other common C/C++ memory errors that can otherwise cause undefined behavior.

Beyond memory checking, Valgrind provides tools for cache and branch profiling (Cachegrind), heap profiling (Massif), thread error detection (Helgrind) and call-graph profiling. It is essential for verifying correctness and performance of native applications.

## Licence

GPL-3.0 — OSI-approved. Valgrind states on its site that it is freely available under the GNU General Public License, version 3.

## Resources

- [Official documentation](https://valgrind.org/docs/manual/manual.html)
- [Official website](https://valgrind.org)