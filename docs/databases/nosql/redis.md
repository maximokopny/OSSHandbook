---
title: Redis
parent: NoSQL
license: AGPL-3.0
status: active
repo: https://github.com/redis/redis
docs: https://redis.io/docs/
alternatives: [valkey, memcached]
last_verified: 2026-12-05
---

# Redis

Redis is a high-performance, in-memory data structure store that supports strings, hashes, lists, sets, sorted sets, streams and more. It is often used as a cache, message broker and lightweight database, delivering sub-millisecond latency by keeping data in RAM.

Support for persistence, replication, clustering and built-in Lua scripting makes Redis suitable for caching layers, session storage, leaderboards, rate limiting and real-time feature queues in production systems.

## Licence

AGPL-3.0 — OSI-approved. Verified from the upstream `LICENSE.txt` file on 2026-12-05.

The licence history matters here. Redis was BSD-3-Clause until the 7.4 line (2024), which switched to RSALv2/SSPL; the Redis 8 line added AGPL-3.0 as a third option. Under the AGPL, a modified version offered to users over a network must make its source available to those users.

## Resources

- [Official documentation](https://redis.io/docs/)
- [Official website](https://redis.io)
