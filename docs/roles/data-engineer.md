---
title: Data Engineer
parent: IT Roles
---

# Data Engineer

The Data Engineer builds and operates the data flows: extracting data from sources, transforming it, loading it into warehouses or analytical stores, and keeping the pipelines observable and correct. The role sits between the operational databases a DBA runs and the analysis a data analyst performs. This page maps the role into its responsibility domains and the concrete technologies that belong to each one.

A profile has two layers: the **core**, mandatory for everyone with production access, and the **role-specific** scope described below.

## Core requirements (mandatory)

See [Core Competencies](../career/core/index.md) for the full requirements. The third column states whether the role owns the competency or only has to respect it.

| ID | Competency | Position in this role |
|---|---|---|
| [SEC-01](../career/core/authentication.md) | Authentication and accounts | Owns pipeline identities |
| [SEC-02](../career/core/secret-management.md) | Secrets and credentials | Owns pipeline credentials |
| [SEC-03](../career/core/least-privilege.md) | Least privilege | Applies: scoped service accounts for pipelines |
| [SEC-04](../career/core/patch-management.md) | Patch and vulnerability lifecycle | Applies: runtime and dependency patching |
| [SEC-05](../career/core/backup-restore.md) | Backup and verified restore | Applies: pipeline state and data recoverability |
| [SEC-06](../career/core/encryption.md) | Encryption in transit and at rest | Applies: TLS to sources and encryption of stored data |
| [SEC-07](../career/core/auditing.md) | Auditing and activity logging | Owns lineage and audit of data movement |
| [SEC-08](../career/core/remote-access.md) | Remote administrative access | Understands: access via approved paths |
| [SEC-09](../career/core/data-classification.md) | Data classification and retention | Owns classification and retention inside pipelines |
| [SEC-10](../career/core/incident-response.md) | Incident detection and escalation | Applies: pipeline failure alerting |
| [NET-01](../career/core/networking.md) | Networking fundamentals | Applies: diagnosing source connectivity |
| [DOC-01](../career/core/documentation.md) | Documentation and runbooks | Owns pipeline documentation |

## Job duties

1. Build and operate extraction pipelines from source systems ([Extraction and pipelines](#extraction-and-pipelines)).
2. Transform and process data into analytical shapes (ETL/ELT) ([Transformation and processing (ETL/ELT)](#transformation-and-processing-etl-elt)).
3. Maintain warehouses and analytical or object storage ([Storage and warehouses](#storage-and-warehouses)).
4. Manage data catalogs and lineage ([Data catalogs and governance](#data-catalogs-and-governance)).
5. Enforce data quality and pipeline observability ([Data quality and observability](#data-quality-and-observability)).

## Responsibility domains

### Extraction and pipelines

- Batch and streaming orchestration: Apache Airflow, Apache Spark (referenced as text; see [workflow definition](../engineering/bi-gis/apache-superset.md) for the analytics side).
- Log/event shipping into processing: [Vector](../observability/logging/vector.md), [Fluentd](../observability/logging/fluentd.md).

### Transformation and processing (ETL/ELT)

- SQL transformations atop warehouses: [dbt](../engineering/bi-gis/index.md) as a discipline (referenced as text).
- Ingest and transform engines for analytical workloads (Spark, Flink referenced as text).

### Storage and warehouses

- Columnar analytical store: [ClickHouse](../databases/time-series/clickhouse.md).
- Relational warehouse/DWH: [PostgreSQL](../databases/relational/postgresql.md).
- Time-series source stores: [InfluxDB](../databases/time-series/influxdb.md).
- Object storage for raw/parquet data: [MinIO](../storage/distributed/minio.md), [Ceph (RGW/object)](../storage/distributed/ceph.md).

### Data catalogs and governance

- Column-level lineage and catalog tooling: DataHub, Amundsen (referenced as text).
- Documentation and catalog managed in version control: [MkDocs](../development/documentation/mkdocs.md), [Git](../development/version-control/git.md).

### Data quality and observability

- Validation and schema checks (dbt tests, Great Expectations referenced as text).
- Pipeline metrics and dashboards: [Grafana](../observability/alerting/grafana.md), [Prometheus](../observability/monitoring/prometheus.md).

## Out of scope

- Running end-user analytics dashboards and reports (BI analyst).
- Feature/business application code (developer).
- Operating the databases as a service (DBA - overlapping).
- Machine-learning model training (data scientist).

## Career path

- **DBA → Data Engineer** — broaden from operating stores to building data movement and modeling.
- **Data Engineer → Data Scientist** — when the focus shifts from pipelines to models and analysis.
- **Data Engineer → Platform Engineer** — when you build the shared data platform for the whole company.

## Related

- [Database Administrator (DBA)](dba.md)
- [Platform Engineer](platform-engineer.md)
- [DevOps Engineer](devops.md)