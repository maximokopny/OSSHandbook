---
title: Mail Delivery Failures
parent: Runbooks
nav_order: 4
---

# Runbook: Mail Delivery Failures

## Symptom

- messages stay in the queue and are retried;
- senders receive `550`, `554`, `451` or "message rejected";
- outgoing mail lands in spam or is rejected by large providers;
- users report "mail is not arriving" while the server looks healthy.

## Impact

Outgoing mail affects password resets, notifications, invoices and support. Incoming mail loss is worse: it is often discovered days later, by a customer.

## First checks

```bash
# Is anything queued, and why?
mailq | tail -30            # or: postqueue -p

# What does the log say about the last attempt?
tail -100 /var/log/mail.log | grep -Ei 'reject|defer|status='
journalctl -u postfix --since "30 min ago" | tail -50

# Can this server talk SMTP to the destination?
openssl s_client -connect mx.example.com:25 -starttls smtp -servername mx.example.com </dev/null
```

Then check the three records that decide reputation:

```bash
dig TXT example.com +short            # SPF
dig TXT default._domainkey.example.com +short   # DKIM
dig TXT _dmarc.example.com +short     # DMARC
```

## Triage

| Observation | Likely cause | Next step |
|---|---|---|
| Queue grows, `status=deferred` with timeouts | Outbound port 25 blocked by the provider | Check with the hosting provider; use a relay if blocked |
| `550 5.7.1 rejected` from one provider | Blocklist, missing PTR, or SPF failure | Check the IP on blocklists; verify PTR and SPF |
| Messages delivered but marked spam | DKIM missing or broken; DMARC policy too weak | Verify DKIM signing and alignment |
| `certificate verify failed` | TLS mismatch or expired certificate on either side | Check both directions with `openssl s_client` |
| Queue empty, nothing delivered | Mail is being accepted locally and dropped later by a filter | Check the filter log (Rspamd, Amavis), not only Postfix |
| Incoming mail missing | MX records wrong, or the firewall accepts only some senders | Verify MX and test from an external host |

## Fix

**Blocked outbound port:** the fastest safe path is a smarthost relay provided by the hosting provider. Record the change; a relay is a dependency, not a fix.

**Reputation problem:** verify PTR matches the HELO name, SPF includes every sending source, DKIM signs with the selector published in DNS, and DMARC alignment is correct. Request delisting only after the records are fixed, otherwise the listing returns.

**Queue backed up after an outage:** retry once the cause is fixed:

```bash
postqueue -f        # flush and retry now
```

Large queues after a long outage can trigger rate limits at the destination; pace the flush if needed.

## Verification

1. Send a test message to a checker that returns authentication results (for example a `check-auth` address at a provider you use).
2. Confirm `spf=pass`, `dkim=pass`, `dmarc=pass` in the received headers.
3. Send to a large provider (Gmail or Outlook) and confirm it lands in the inbox, not spam.
4. Confirm the queue is empty and stays empty for 15 minutes.

## Prevention

1. **Monitor queue length** with an alert threshold, not only the service status.
2. **Monitor DNS records**: SPF, DKIM selector, DMARC, MX, PTR — and their expiry.
3. **DMARC reporting enabled**, so authentication failures are visible before a customer reports them.
4. **Know your relay**: whether outbound port 25 is allowed, and what to switch to if it is not.
5. **Test the full path** after every DNS or certificate change.

## Record

Note whether the failure was outbound or inbound, which authentication check failed, and whether the cause was local configuration, DNS or a third-party blocklist. Only the last one requires someone else to act.

## Related pages

- [SEC-06 · Encryption in Transit and at Rest](../../career/core/encryption.md)
- [SEC-10 · Incident Detection and Escalation](../../career/core/incident-response.md)
- [Email Infrastructure](../../communications/email/index.md) — Postfix, Dovecot, Rspamd
- [Mail Server guide](../mail-server.md)
