---
title: Database Migration to PostgreSQL
parent: Guides
grand_parent: Practice
---

# Database Migration to PostgreSQL

## Goal

Migrate a production database from a commercial or legacy system (Oracle, Microsoft SQL Server, MySQL) to **PostgreSQL**, with minimal downtime, data integrity preserved and applications switched over cleanly. This guide is a complete roadmap for a realistic migration project.

## Scope and out of scope

**In scope:**
- Assessment of the source database (schema, data types, size).
- Schema conversion and data export/import strategies.
- Application compatibility check (SQL dialect, drivers, ORM).
- Migration options: logical (dump/restore, pg_dump), streaming (logical replication), downtime vs minimal-downtime.
- Testing and verification of migrated data.
- Rollback plan.

**Out of scope:**
- Full cloud lift-and-shift (that goes through AWS/Azure tooling).
- Building a new application from scratch on PostgreSQL.
- Detailed security hardening of the target (see [Storage](../storage/index.md) and [Security](../security/index.md)).

## Prerequisites

- Access to the source DB (read-only at first).
- A target PostgreSQL instance (version 16+ recommended; see [PostgreSQL page](../databases/relational/postgresql.md)).
- Enough disk on target for at least the data volume plus temporary space.
- Application/team that can do a test cutover.

## Architecture

```
  Source DB                     Target
  (Oracle/MSSQL/MySQL)    -->   PostgreSQL 16+
        |                            ^
        |  (schema + data)           |  test, verify, switch
        v                            |
   pg_dump / Ora2Pg / logical       |
   replication / ETL                |
```

Tools often used:
- **Ora2Pg** — schema/data conversion Oracle → PostgreSQL.
- **pgloader** — general data migration (MySQL, SQLite, CSV) → PostgreSQL.
- **Continuous logical streaming** — e.g. Debezium + Kafka to replicate live changes during cutover.
- **pg_dump / pg_restore** — native PostgreSQL export/import.
- **pgAdmin / psql** — administration and verification.

## Roadmap

### Stage 1 — Assessment

- [ ] Inventory all source schemas, tables, indexes, constraints, sequences.
- [ ] Estimate data volume and identify large tables, LOBs (BLOB/CLOB), partitions.
- [ ] List unsupported types/features: `NUMBER` → `numeric`, `VARCHAR2` → `varchar`, `CLOB` → `text`, `SEQUENCE` → `serial/identity`, `ROWNUM` → `LIMIT`, `(+)` joins → standard, `MERGE` → `INSERT ... ON CONFLICT`, `ROWID` → primary key.
- [ ] Identify triggers, stored procedures, packages, views that need rewriting.
- [ ] Choose migration approach: **big-bang** (short downtime, dump/restore) vs **minimal-downtime** (logical replication/streaming).

Output: assessment document listing every incompatibility.

### Stage 2 — Schema conversion

- [ ] Convert schema with **Ora2Pg** (Oracle) or automatically, then fix manually.
- [ ] Create the target database, schemas, users, and set proper permissions.
- [ ] Convert data types manually where tool output is wrong (check precision, numerics, text).
- [ ] Convert stored procedures/triggers: PL/SQL → PL/pgSQL (most logic is portable with effort).
- [ ] Convert sequences → `GENERATED AS IDENTITY` (modern) or `serial`.
- [ ] Rework SQL queries in the application: LIMIT/OFFSET, `ON CONFLICT`, standard joins, no `FROM DUAL`.

### Stage 3 — Data copy

- [ ] Create a frozen export of source data (consistent snapshot) for **big-bang**:
  - Oracle: `expdp`/`Ora2Pg`; MySQL: `mysqldump --single-transaction`; MSSQL: `bcp`.
- [ ] Load into PostgreSQL with `pg_restore`/COPY, or **pgloader** for MySQL/MSSQL direct.
- [ ] For **minimal-downtime**: start initial full load, then set up logical replication (e.g. Debezium → Kafka → Postgres) to stream changes.
- [ ] Recreate indexes **after** data load (faster than before), or use `CREATE INDEX CONCURRENTLY` on production.
- [ ] Recheck numeric/data type correctness, null handling, collations.

### Stage 4 — Application and schema compatibility

- [ ] Point a **staging** copy of the application at PostgreSQL.
- [ ] Run the automated test suite; fix SQL incompatibilities.
- [ ] Update connection strings/ORM config (JDBC, SQLAlchemy, Entity Framework, etc.).
- [ ] Verify sequences/identity values are correct (no duplicate keys).
- [ ] Validate all stored procedures/functions with representative inputs.

### Stage 5 — Cutover (switch)

- [ ] Freeze the application (maintenance window).
- [ ] Stop writes to source; capture final delta (streaming replay or final incremental).
- [ ] Run last incremental load.
- [ ] Switch the application to PostgreSQL.
- [ ] Validate key workflows end-to-end (logins, transactions, reports).
- [ ] Announce cutover; monitor.

### Stage 6 — Verification

- [ ] Data integrity: compare row counts per table (source vs target).
- [ ] Checksum sample rows; compare sums of key numeric columns.
- [ ] Run the application smoke tests and key user paths.
- [ ] Verify backups from PostgreSQL work (see [Backup guide](backup-restic-borg.md), `pg_dump`, PITR).

### Stage 7 — Rollback plan (if anything fails)

- [ ] Keep the source DB read-only for a defined period (e.g. 1–2 weeks).
- [ ] Document exactly how to switch back (point application back, re-import final dump).
- [ ] Have a verified restore of the target at the point of cutover.

## Verification

- [ ] Row-count and checksum comparison passes for every table.
- [ ] No `could not apply` / conversion errors in migration logs.
- [ ] Application test suite passes against PostgreSQL.
- [ ] Key reports match between source and target.
- [ ] Fresh backup taken and restore verified on a scratch instance.

## Troubleshooting

| Symptom | Likely cause | Fix |
|---|---|---|
| Numbers lose precision | `NUMBER` mapped to wrong `numeric` scale/precision | Fix schema; re-check column types |
| Text truncated | `VARCHAR2(n)` vs `varchar(n)` mismatch | Convert to `text`/`varchar(n)` correctly |
| Slow query after migration | Missing indexes or bad plan | `ANALYZE`; re-create indexes; check with `EXPLAIN` |
| Logical replication gap grows | Network/CPU bottleneck | Increase WAL size, workers, batch size |
| Stored procedure errors | PL/SQL syntax not portable | Rewrite in PL/pgSQL; test in staging |
| Duplicate keys after switch | Sequences/identity reset | Re-align sequences: `setval(...)` to max(id) |

## Related pages

- [PostgreSQL](../databases/relational/postgresql.md)
- [MariaDB/MySQL (as source)](../databases/relational/mariadb.md)
- [Backup with restic and Borg](backup-restic-borg.md)
- [Docker Host with Traefik](docker-host-traefik.md) (if moving to containers)
- [Monitoring and Logging](monitoring-logging.md)