---
title: Expired TLS Certificate
parent: Runbooks
nav_order: 1
---

# Runbook: Expired TLS Certificate

## Symptom

One or more of the following:

- browsers show a certificate warning instead of the site;
- API clients fail with `certificate has expired` or `x509: certificate has expired`;
- monitoring reports a certificate expiry alert;
- a service that calls another service starts failing without code changes.

## Impact

Every client that validates certificates is affected: users, mobile apps, integrations, payment and mail flows. Clients that disable verification keep working, which hides the problem from the team but not from customers.

## First checks

Confirm what is actually expired before changing anything.

```bash
# What the server presents, and when it expires
openssl s_client -connect example.com:443 -servername example.com </dev/null 2>/dev/null \
  | openssl x509 -noout -subject -issuer -dates

# What a client sees, including the chain
curl -vI https://example.com
```

Then answer three questions:

1. **Which certificate expired** — the leaf, an intermediate, or a client certificate?
2. **Who issued it** — a public authority, an internal authority, or self-signed?
3. **Where does it terminate** — a reverse proxy, a load balancer, the application itself, or a service mesh sidecar?

A common mistake is renewing the certificate on the wrong host: the proxy serves an old file while the renewed one sits on the application server.

## Triage

| Observation | Likely cause | Next step |
|---|---|---|
| Leaf expired, issuer is public | Automatic renewal did not run | Check the renewal timer and its logs |
| Leaf valid, chain incomplete | Intermediate certificate missing | Reinstall the full chain |
| Valid in browser, fails in client | Client trust store or SNI mismatch | Test with the client's own CA bundle |
| Expires in hours, renews daily | Renewal succeeds but the service was never reloaded | Reload the proxy after renewal |
| Only one host affected | Per-host certificate, not the shared wildcard | Check the host's own configuration |

## Fix

**If automatic renewal exists but did not run:**

```bash
# Confirm the timer and the last run
systemctl list-timers | grep -i cert
journalctl -u certbot --since "7 days ago"

# Dry run to see the real error without waiting
certbot renew --dry-run
```

Typical causes: the ACME challenge port is blocked, DNS no longer points at the host, or the account credentials expired. Fix the cause, then renew:

```bash
certbot renew
systemctl reload nginx     # or: systemctl reload haproxy / traefik restart
```

**If renewal cannot be fixed quickly**, restore the previous valid certificate from backup, or issue a temporary one from another authority. Restoring a known-good state beats a clever fix during an outage.

**If the certificate is internal**, reissue from the internal authority and distribute the updated chain to every consumer — including those that pinned the old certificate.

## Verification

```bash
# The served certificate is the new one and is valid
openssl s_client -connect example.com:443 -servername example.com </dev/null 2>/dev/null \
  | openssl x509 -noout -dates

# A real client completes the request
curl -sS -o /dev/null -w "%{http_code}\n" https://example.com

# No other host still serves the old certificate
```

Check the monitoring alert clears, and confirm from outside the network — internal checks may use a different path.

## Prevention

1. **Inventory**: every certificate, its owner, its expiry date and where it terminates.
2. **Alert before expiry** at a horizon longer than the renewal interval — 30, 14 and 7 days.
3. **Automate renewal and reload together**; a renewal without a reload is not a renewal.
4. **Monitor the certificate as served**, not the file on disk: the served certificate is what clients see.
5. **Rehearse** the renewal once, on a staging host, so the first attempt is not during an incident.

## Record

Write down: detection time, which certificate and which host, the cause, the fix, the time to recovery, and the prevention item that was missing. If the monitoring did not fire, that is the first action item.

## Related pages

- [SEC-06 · Encryption in Transit and at Rest](../../career/core/encryption.md)
- [SEC-10 · Incident Detection and Escalation](../../career/core/incident-response.md)
- [Self-signed certificates](../recipes/selfsigned-cert.md)
- [Nginx](../../communications/web/nginx.md), [HAProxy](../../communications/web/haproxy.md), [Traefik](../../networking/load-balancing/traefik.md)
