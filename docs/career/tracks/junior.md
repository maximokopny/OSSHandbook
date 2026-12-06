---
title: Junior Track
parent: Tracks (what to build)
nav_order: 1
---

# Junior Track

The first six months of practical work: enough to operate a small environment without breaking it, and enough evidence to prove it.

This track does not assume a job title. Modules 2, 3, 5 and 7 are identical for every role: networking, change discipline, credential hygiene, handover. Modules 1, 4 and 6 differ only in the artefact — what exactly gets built, deployed and restored — see [Role variations](#role-variations). The level the track produces is the same for everyone: see [Junior](../levels/junior.md).

**Duration:** 10 to 14 weeks at 8–10 hours per week. **Rule:** a module counts as finished only when its artefact exists and someone else has seen it.

## Outcomes

By the end of the track a person can:

1. Build and operate a Linux host from installation to a running service.
2. Diagnose a connectivity problem with evidence instead of guesses.
3. Keep credentials out of files, chat and repositories.
4. Restore data from a backup and prove the restore worked.
5. Explain what is running in their environment and who owns it.
6. Hand over a task with a written procedure that another person can follow.

## Modules

### 1. Linux fundamentals — 2 weeks

**Learn:** processes, services, filesystem layout, users and groups, permissions, package management, logs, `systemd` units.

**Produce:** a server built from scratch, with a documented list of installed packages and enabled services.

**Core link:** [SEC-03 · Least privilege](../core/least-privilege.md) — set up a non-root user with `sudo` and prove that root login is refused.

### 2. Networking basics — 2 weeks

**Learn:** addressing, routing, DNS resolution, ports, TCP versus UDP, TLS handshake, HTTP status codes. Use the [DNS](../../networking/dns/index.md) and [diagnostics](../../networking/diagnostics/index.md) sections.

**Produce:** a traced request documented end to end: name resolution, connection, handshake, response. Include the commands and their output.

**Core link:** [NET-01 · Networking fundamentals](../core/networking.md).

### 3. Version control and change discipline — 1 week

**Learn:** [Git](../../development/version-control/git.md) basics: commit, branch, merge, pull request, review. Understand why configuration belongs in version control.

**Produce:** a repository with your server configuration, three commits that show the history of one change, and a pull request reviewed by someone else.

**Core link:** [DOC-01 · Documentation and runbooks](../core/documentation.md).

### 4. One service, end to end — 3 weeks

**Learn:** deploy one real service and keep it running: [Docker host with Traefik](../../guides/docker-host-traefik.md) or a [mail server](../../guides/mail-server.md) are good candidates.

**Produce:** a working service, reachable over TLS, with a runbook: what it does, where it runs, how to start and stop it, how to restore it.

**Core link:** [SEC-06 · Encryption](../core/encryption.md), [DOC-01](../core/documentation.md).

### 5. Security baseline — 2 weeks

**Learn:** password managers, SSH keys, MFA, least privilege, patching.

**Produce:** a credential inventory and a vault in use; an SSH configuration with password authentication disabled; a patch schedule with one completed cycle.

**Core link:** [SEC-01](../core/authentication.md), [SEC-02](../core/secret-management.md), [SEC-04](../core/patch-management.md), [SEC-08](../core/remote-access.md).

### 6. Backup and restore — 1 week

**Learn:** the difference between a backup job and a restore. Use [restic or Borg](../../guides/backup-restic-borg.md).

**Produce:** an encrypted backup, a deliberately deleted source directory, a successful restore and a checksum comparison. Record the restore duration.

**Core link:** [SEC-05 · Backup and verified restore](../core/backup-restore.md).

### 7. Handover — 1 week

**Learn:** how to write for someone who is not you.

**Produce:** a runbook for a service you did not build, tested by having another person follow it without your help. Record where they stopped and correct the text.

**Core link:** [SEC-10](../core/incident-response.md), [DOC-01](../core/documentation.md).

## Role variations

Modules 1, 4 and 6 keep their requirement and change their subject: the artefact must be real, but which artefact depends on what the person will actually operate.

| Role | Module 1 — host | Module 4 — one service | Module 6 — restore |
|---|---|---|---|
| System Administrator | a server built from scratch, with packages and enabled services documented | a self-hosted service (mail or file sharing) behind TLS, with a runbook | the service's data directory restored, checksums compared |
| DevOps Engineer | a server described by committed configuration, rebuilt once from that configuration | a Docker host with Traefik, deployed from a repository | a service volume restored, and the service started from it |
| Site Reliability Engineer | a server with a monitoring agent and the metrics that matter for its SLO | a service on a dashboard, with one alert that fired correctly and one tested for silence | a restore whose actual recovery time is recorded against the target |
| SecOps Engineer | a hardened host: baseline applied, audit rules on, password login refused | a service with TLS and authentication-failure logging that reaches an alert | a restore that also shows the audit trail survived |
| Network Engineer | a resolver or router VM with addressing and routing documented | a service reachable through the path you configured, DNS and TLS termination included | the device configuration restored from backup, resolution verified |
| Backend Developer | a host running your application and its database | your service in production: build, deploy, schema migration, rollback | the database restored, row counts and a checksum verified |
| Frontend Developer | a host serving a static build over TLS | a pipeline that builds, deploys and rolls back to the previous artefact | the previous build artefact restored, the rollback proven |

If your role has no row, take the nearest one by artefact and write down which you took and why. A junior data engineer restoring a warehouse is closer to the backend row than to the mail server; the point is that the artefact exists and someone else has seen it, not that the table is exhaustive.

## Hands-on

The exercises in the core profiles are the practical part of this track. Complete at least these four:

1. [SEC-02 exercise](../core/secret-management.md#exercise) — a vault with policies, audit and rotation.
2. [SEC-05 exercise](../core/backup-restore.md#exercise) — a verified restore.
3. [SEC-08 exercise](../core/remote-access.md#exercise) — key-only SSH through a jump host.
4. the traced request from module 2, kept as the evidence file for [NET-01](../core/networking.md).

## Self-check

Answer without searching:

1. A service is unreachable. What are the first four checks, in order, and what does each rule out?
2. Where are your credentials stored, and who can read them?
3. When did you last restore from backup, and how long did it take?
4. Which ports are open on your host, and why exactly those?
5. What happens to access when an administrator leaves?

If any answer is a guess rather than a reference to an artefact, the corresponding module is not finished.

## Exit criteria

The track is complete when all of the following are true:

- a service you built runs and is reachable over TLS;
- the credential inventory exists and the vault is in use;
- a restore has been performed and recorded;
- one runbook has been executed by another person;
- the self-check is answered from artefacts, not from memory.

## Next

After this track: the role-specific profile for your direction — [System Administrator](../../roles/sysadmin.md), [DevOps Engineer](../../roles/devops.md) or [QA Engineer](../../roles/qa-engineer.md). Then read [Middle](../levels/middle.md) to see what the next level requires; the role-specific middle programme is not written yet.
