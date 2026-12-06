---
title: Reverse Proxy
parent: Decisions
nav_order: 1
---

# Decision: Reverse Proxy

Five candidates cover almost every self-hosted case. The choice is decided less by feature lists than by how certificates are obtained and how configuration reaches the proxy.

## Criteria

1. **TLS automation** — does it obtain and renew certificates itself?
2. **Configuration model** — a file you edit, or labels that follow the container?
3. **Dynamic backends** — does it discover services when containers start and stop?
4. **Performance ceiling** — where does it stop being enough?
5. **Operational cost** — how much of it can a single administrator keep in their head?

## Comparison

| | Nginx | Caddy | Traefik | HAProxy | Envoy |
|---|---|---|---|---|---|
| TLS automation | Not built in (needs certbot) | Built in, on by default | Built in (ACME) | Not built in | Not built in |
| Configuration | Files, reload required | Caddyfile, simple | Labels or CRD, dynamic | Files, explicit | xDS API, heavy |
| Dynamic backends | Static upstreams, reload | Basic | Native, container-aware | Runtime API | Native |
| Performance | Very high | High | High | Highest | Very high |
| Licence | BSD-2-Clause | Apache-2.0 | MIT | GPL-2.0 | Apache-2.0 |
| Learning curve | Medium | Low | Medium to high | High | Very high |

## Choose Nginx if

You already know it, the configuration changes rarely, and you want the widest documentation base. Pair it with certbot and a reload hook — the certificate step is the part you add yourself.

## Choose Caddy if

You run a handful of services, want HTTPS without thinking about it, and value a configuration file you can read in one screen. The automatic certificate handling is the reason to pick it; if you already automate certificates elsewhere, that advantage shrinks.

## Choose Traefik if

Services appear and disappear constantly — typically a container host with many compose projects. Labels next to the service definition keep routing and deployment in one place. Expect to spend time understanding routers, middlewares and providers.

## Choose HAProxy if

The proxy is a load balancer in front of a fixed set of backends, health checking matters, and throughput is the constraint. It is the strongest at pure L4/L7 balancing and the least convenient as an application router.

## Choose Envoy if

You are building a service mesh or need xDS-driven configuration at scale. For a single host it is a large amount of machinery for the problem.

## Not included

- **Apache httpd** — capable, but as a reverse proxy it adds no advantage over the five above for a new deployment.
- **Cloud load balancers** — a valid answer, but not an open-source one; the handbook keeps them out of the recommendation.

## Related pages

- [Nginx](../../communications/web/nginx.md), [Caddy](../../communications/web/caddy.md), [HAProxy](../../communications/web/haproxy.md)
- [Traefik](../../networking/load-balancing/traefik.md), [Envoy](../../networking/load-balancing/envoy.md)
- [Docker host with Traefik](../docker-host-traefik.md) — the reference deployment
- [SEC-06 · Encryption](../../career/core/encryption.md) — why certificate automation is part of the choice
