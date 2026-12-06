---
title: Relational Database
parent: Decisions
nav_order: 3
---

# Decision: Relational Database

For most self-hosted applications the question is not "which database is best" but "which one does the application support, and which one can I operate at three in the morning".

## Criteria

1. **Application support** — does the product officially support it?
2. **Operational model** — single process, replication, or a distributed system?
3. **Licence obligations** — what happens if the database is offered as a service?
4. **Ecosystem** — backup tools, extensions, monitoring, documentation.
5. **Migration cost** — how hard is it to leave later?

## Comparison

| | PostgreSQL | MariaDB | MySQL | SQLite |
|---|---|---|---|---|
| Licence | PostgreSQL License | GPL-2.0 (server), LGPL-2.1 (client) | GPL-2.0 (Community) | Public domain |
| Service-hosting obligations | None | GPL applies to distribution | GPL applies to distribution; commercial licence available | None |
| Replication | Streaming, logical | Built in | Built in | None (single file) |
| Best fit | General purpose, complex queries, extensions | MySQL-compatible workloads | Applications that require MySQL specifically | Single-host apps, embedded, low concurrency |

## Choose PostgreSQL if

There is no hard requirement for MySQL compatibility. It is the default recommendation: permissive licence, strong SQL, mature replication, and the widest set of operational tools.

## Choose MariaDB if

The application expects MySQL, the team already runs it, and the GPL is acceptable for how the software is distributed.

## Choose MySQL if

A vendor states MySQL as the only supported option, or you need its specific ecosystem. For new deployments without that requirement, MariaDB provides the compatible path without the Oracle-owned branch.

## Choose SQLite if

The application is single-host, write concurrency is modest, and a separate database server would be overhead. It is also the right answer for tests and prototypes — but not for several application replicas writing to one file over a network.

## Not included

- **Distributed SQL systems** (CockroachDB and similar) — a different failure model; justified only at a scale that most self-hosted deployments do not reach.
- **Oracle and SQL Server** — proprietary.

## The licence detail that matters

PostgreSQL and SQLite impose no obligations when the database backs your own service. MariaDB and MySQL are GPL-2.0: fine for internal use, but distributing a modified version or offering the database itself as a service changes the picture. Check before building a product on top.

## Related pages

- [PostgreSQL](../../databases/relational/postgresql.md), [MariaDB](../../databases/relational/mariadb.md), [MySQL](../../databases/relational/mysql.md), [SQLite](../../databases/embedded/sqlite.md)
- [Database Migration to PostgreSQL](../database-migration-postgresql.md)
- [Sources and Licensing](../../reference/sources.md)
