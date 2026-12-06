---
title: DNS Resolution Failures
parent: Runbooks
nav_order: 2
---

# Runbook: DNS Resolution Failures

## Symptom

- services fail with `name or service not known`, `Temporary failure in name resolution`, or `SERVFAIL`;
- "the site is down" but the IP address answers;
- some hosts resolve and others do not;
- intermittent timeouts that disappear on retry.

## Impact

Everything that resolves names is affected: web clients, mail delivery, package updates, monitoring probes, inter-service calls. A DNS failure looks like many unrelated outages at once.

## First checks

```bash
# Does the name resolve at all, and through which server?
dig example.com +short
dig @1.1.1.1 example.com +short     # bypass the local resolver

# What is configured on this host?
cat /etc/resolv.conf
resolvectl status 2>/dev/null | head -20

# Is the zone itself broken, or only this resolver?
dig example.com NS +short
dig example.com SOA +short
```

The split between `dig example.com` and `dig @1.1.1.1 example.com` is the whole diagnosis: if the second works, the problem is local; if both fail, the problem is upstream or authoritative.

## Triage

| Observation | Likely cause | Next step |
|---|---|---|
| Works via `@1.1.1.1`, fails locally | Broken local resolver or wrong `resolv.conf` | Restart the resolver, check its upstreams |
| Both fail, `SERVFAIL` | Authoritative servers down, or DNSSEC broken | Check the zone at the registrar and the authoritative servers |
| `NXDOMAIN` for a name that should exist | Record deleted, expired domain, wrong zone | Verify at the authoritative server |
| Resolves sometimes, times out otherwise | Packet loss, UDP 53 blocked, resolver overloaded | Test over TCP: `dig +tcp` |
| Only internal names fail | Split-horizon or internal zone missing | Check the internal resolver and search domains |
| Resolves on the host, fails in containers | Container DNS configuration | Check the container's resolver, not the host's |

## Fix

**Local resolver:**

```bash
systemctl restart systemd-resolved   # or unbound / dnsmasq / bind
journalctl -u systemd-resolved --since "15 min ago"
```

If `/etc/resolv.conf` was overwritten by a VPN client or a DHCP lease, restore the intended configuration and make it persistent — otherwise the next reconnect repeats the failure.

**Upstream problem:** switch the forwarder to a second resolver as a temporary measure, and record it. Do not leave a temporary resolver in place silently; it becomes the permanent configuration nobody remembers.

**Authoritative problem:** if the domain expired or nameservers were changed, this is not fixable locally. Escalate to whoever owns the registration and communicate the external dependency.

## Verification

```bash
dig example.com +short
dig @<the configured resolver> example.com +short
curl -sS -o /dev/null -w "%{http_code}\n" https://example.com
```

Verify from the host that reported the problem, not from your workstation — DNS failures are often path-specific.

## Prevention

1. **Two resolvers** configured, so a single failure degrades rather than stops resolution.
2. **Monitor resolution**, not only reachability: a probe that resolves a name and checks the answer catches this class of failure.
3. **Domain and certificate expiry tracked** next to the certificate inventory.
4. **Know the authoritative servers** for your own zones and who can change them.

## Record

Note which resolver was queried, which answer was wrong, when the failure started, and whether it was local, upstream or authoritative. The last distinction determines whether the action item belongs to you.

## Related pages

- [SEC-10 · Incident Detection and Escalation](../../career/core/incident-response.md)
- [NET-01 · Networking Fundamentals](../../career/core/networking.md)
- [DNS](../../networking/dns/index.md) — BIND, Unbound, PowerDNS, CoreDNS, dnsmasq
- [DNS diagnostics recipe](../recipes/dns-diagnostics.md)
