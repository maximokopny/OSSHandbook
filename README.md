# OSS Handbook

**OSS Handbook** is an open-source encyclopedia of open technologies — a curated reference for system administrators, DevOps engineers and other IT professionals.

The wiki is organized into four sections: **Career** (skills, roles and levels), **Theory** (foundations and knowledge), **Practice** (step-by-step guides for building self-hosted solutions), and **Tools** (the software encyclopedia).

## Contents

### Theory

| # | Section | Description |
|---|---------|-------------|
| 1 | [Foundations](docs/foundations/index.md) | Protocols, standards, licensing, history, people |

### Tools — the software encyclopedia

| # | Domain | Description |
|---|--------|-------------|
| 1 | [Operating Systems](docs/operating-systems/index.md) | Linux, BSD, illumos, Windows Server, RTOS |
| 2 | [Virtualization and Compute](docs/virtualization/index.md) | Hypervisors, containers, cloud virtualization |
| 3 | [Containers and Runtimes](docs/containers/index.md) | Container engines, image builders |
| 4 | [Cluster Orchestration](docs/orchestration/index.md) | Kubernetes, schedulers, GitOps |
| 5 | [Networking](docs/networking/index.md) | Diagnostics, firewalls, VPN |
| 6 | [Security](docs/security/index.md) | WAF, identity, cryptography, hardening |
| 7 | [Storage](docs/storage/index.md) | Block, object, distributed, network filesystems, backup |
| 8 | [Databases](docs/databases/index.md) | Relational, NoSQL, time-series |
| 9 | [Development](docs/development/index.md) | Build systems, debugging, version control |
| 10 | [Communications](docs/communications/index.md) | Web, email, VoIP, messaging |
| 11 | [Observability](docs/observability/index.md) | Monitoring, logging, alerting |
| 12 | [Infrastructure Automation](docs/automation/index.md) | IaC, configuration management |
| 13 | [Engineering Systems](docs/engineering/index.md) | CAD, ERP, CRM, BI/GIS |

### Practice — guides

| Guide | Description |
|-------|-------------|
| [Docker Host with Traefik](docs/guides/docker-host-traefik.md) | The base layer: containers behind a reverse proxy with automatic TLS |
| [Backup with restic and Borg](docs/guides/backup-restic-borg.md) | Encrypted, deduplicated backups with restore verification |
| [Mail Server](docs/guides/mail-server.md) | Postfix, Dovecot, Rspamd, SPF/DKIM/DMARC |
| [Matrix Messenger](docs/guides/matrix-messenger.md) | Synapse + Element + coturn with voice/video calls |
| [XMPP Messenger](docs/guides/xmpp-messenger.md) | ejabberd + Jingle, lightweight fully decentralized chat |
| [Nextcloud and CRM](docs/guides/nextcloud-crm.md) | Corporate file cloud, docs and a self-hosted CRM |
| [IP Telephony](docs/guides/ip-telephony.md) | FreePBX / VitalPBX with WebRTC softphones |
| [Monitoring and Logging](docs/guides/monitoring-logging.md) | Zabbix + Grafana + Loki |
| [Git Server with Gitea](docs/guides/git-server-gitea.md) | Self-hosted Git hosting with CI basics |

## How to use

Browse the sidebar or start at the [table of contents](docs/index.md). Pick a domain that matches your task, open the category, then read the page for a specific tool.

## Hosting

The wiki is built with [MkDocs](https://www.mkdocs.org) and the [Material for MkDocs](https://squidfunk.github.io/mkdocs-material/) theme. The navigation in `mkdocs.yml` is generated from the `parent` field in each page's front matter, so do not edit the `nav:` block by hand.

To build locally:

```bash
pip install mkdocs-material
python scripts/gen_nav.py
mkdocs serve
```

Then open `http://127.0.0.1:8000/`. A build-only check is `mkdocs build --strict`.

The site is published to [GitHub Pages](https://pages.github.com) by `.github/workflows/pages.yml` on every push to `main`.

## License

TBD