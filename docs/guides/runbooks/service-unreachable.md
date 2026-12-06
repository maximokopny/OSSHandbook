---
title: Service Unreachable
parent: Runbooks
nav_order: 6
---

# Runbook: Service Unreachable

## Symptom

- `502 Bad Gateway` or `504 Gateway Timeout` from the proxy;
- `connection refused` or `connection timed out` from a client;
- monitoring reports the endpoint down;
- the service starts, answers locally, and is unreachable from outside.

## Impact

Depends on the service: from one broken integration to a full outage. The important first distinction is whether the failure is at the network layer, the process, or the application.

## First checks

```bash
# Is the process alive?
systemctl status <service> --no-pager

# Is it listening, and on which address?
ss -lntp | grep <port>

# From the host itself
curl -v --max-time 5 http://127.0.0.1:<port>/health

# From outside the host
curl -v --max-time 5 https://service.example.com/
```

The four commands separate the layers: process → socket → local application → network path.

## Triage

| Observation | Layer | Next step |
|---|---|---|
| Process is not running | Application | Read the last 50 log lines before restarting |
| Running, nothing listening on the port | Configuration | Check the bind address; `127.0.0.1` is not reachable from outside |
| Listening, local `curl` fails | Application | Check the app log; the port is open but the app errors |
| Local works, external fails | Network | Check firewall, security group, DNS, proxy |
| Works from one network only | Path | Compare routing and firewall rules between sources |
| `502` from the proxy only | Proxy or upstream | Check upstream address and health checks in the proxy |
| Intermittent timeouts | Saturation | Check CPU, memory, file descriptors, connection limits |

## Fix

**Bind address.** A service listening on `127.0.0.1` behind a proxy on the same host is correct; the same configuration behind a proxy on another host is an outage. Change the bind address deliberately, and keep the firewall in front of it.

**Firewall or security group.** Verify from the source that fails, not from your workstation:

```bash
nc -vz service.example.com 443
```

**Proxy upstream.** Confirm the upstream address resolves and answers from the proxy host itself; DNS inside a container network is a frequent difference.

**Saturation.** `Too many open files`, connection resets and long response times point at limits, not at the network. Check the process limits before raising them.

**Deploy-related.** If the service stopped after a release, roll back first and investigate afterwards. A working previous version is a better basis for diagnosis than a half-broken current one.

## Verification

```bash
curl -sS -o /dev/null -w "%{http_code} %{time_total}s\n" https://service.example.com/
```

Check from three points: the host itself, the proxy, and an external network. All three must pass; an internal-only success is not recovery.

## Prevention

1. **Health checks that test the application**, not only the socket — a port that accepts connections tells you nothing about correctness.
2. **Alerts on the user-visible symptom** (the endpoint), not only on CPU or process state.
3. **Monitor from outside** the host and the network.
4. **Know the layers** for each service: which proxy, which port, which bind address, which firewall rule. A service diagram that fits on one screen prevents most of this class of incident.

## Record

Note which layer failed, how it was detected, how long the service was unavailable, and whether monitoring caught it before users did. If users reported it first, the alert is the action item.

## Related pages

- [SEC-10 · Incident Detection and Escalation](../../career/core/incident-response.md)
- [NET-01 · Networking Fundamentals](../../career/core/networking.md)
- [Network Analysis and Diagnostics](../../networking/diagnostics/index.md)
- [Decision: Reverse proxy](../decisions/reverse-proxy.md)
