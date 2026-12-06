---
parent: Practice
title: Runbooks
nav_order: 2
has_children: true
---

# Runbooks

A guide explains how to build something. A runbook explains what to do when it breaks, at the moment it breaks, without inventing a procedure under pressure.

Each runbook follows the same shape:

1. **Symptom** — what a person or a monitor observes.
2. **Impact** — what stops working, and for whom.
3. **First checks** — commands that separate the likely causes in a few minutes.
4. **Fix** — the shortest safe path, with a rollback.
5. **Verification** — how to prove the service is healthy again.
6. **Prevention** — what would have caught it earlier.
7. **Record** — what to write down afterwards.

## Available runbooks

- [Expired TLS certificate](expired-certificates.md)
- [DNS resolution failures](dns-failures.md)
- [Disk full](disk-full.md)
- [Mail delivery failures](mail-delivery.md)
- [Backup job failed](backup-failure.md)
- [Service unreachable](service-unreachable.md)
