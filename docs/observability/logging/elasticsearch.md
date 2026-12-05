---
title: Elasticsearch
parent: Centralized Logging
license: "AGPL-3.0 / Elastic-2.0 / SSPL-1.0"
status: active
repo: https://github.com/elastic/elasticsearch
docs: https://www.elastic.co/guide/index.html
alternatives: [opensearch]
last_verified: 2026-12-05
---

# Elasticsearch

Elasticsearch is a distributed, RESTful search and analytics engine built on Apache Lucene, and the core storage and indexing component of the ELK stack. It stores documents as JSON, provides near-real-time full-text search, aggregations, and scalability across clusters, and serves as the foundation for indexing and querying centralized logs and application data.

Official documentation: <https://www.elastic.co>

## Licence

Triple licence: AGPL-3.0, Elastic License 2.0 or SSPL-1.0, at your choice. Verified from the upstream `LICENSE.txt` file on 2026-12-05.

Elasticsearch was Apache-2.0 until 7.11 (2021), when it moved to SSPL/Elastic License 2.0; AGPL-3.0 was added as an option in 2024. Choose deliberately: the SSPL and the Elastic License impose obligations on offering the product as a managed service, while the AGPL mainly requires source availability for network users.
