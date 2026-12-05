---
title: "NET-01 · Networking Fundamentals for Operators"
parent: Core Competencies
grand_parent: Career
nav_order: 11
competency: NET-01
level: core
---

# NET-01 · Networking Fundamentals for Operators

**Requirement:** an operator can trace the path of a request end to end — name resolution, routing, transport ports, TLS and application response — and can prove where it fails instead of guessing.

This is not a course in network engineering. It is the minimum needed to diagnose without escalating to a specialist for every incident, and to describe a problem precisely when escalation is right.

## Why it matters

- "It's DNS" is the most common guess and the least often verified. Without evidence it wastes hours.
- Most "network problems" are name resolution, firewall policy, MTU or certificate issues — all diagnosable with a handful of commands.
- A precise description ("TCP connects, TLS handshake fails with an expired chain") turns a two-day ticket into a ten-minute fix.
- Operators who cannot read a routing table or a socket list cannot tell an application failure from an infrastructure failure.

## Failure modes

| Pattern | Why it fails |
|---|---|
| Blaming DNS without testing resolution | The real fault is elsewhere and recurs |
| Confusing a reverse proxy with NAT or a load balancer | Wrong component is investigated |
| No idea which port a service listens on | Firewall rules are guessed, not designed |
| Reading only `ping` | ICMP says nothing about TCP services |
| Treating latency as bandwidth | Capacity is added, latency remains |
| No capture when it matters | The evidence exists only during the incident |

## Minimum acceptable level (Core)

1. **Name resolution chain**: stub resolver, configured resolver, authoritative answer; able to query each step.
2. **Ports and protocols**: know the default port and transport of the services you operate, and how to check a listener.
3. **Routing and address translation**: read a routing table, explain which interface a packet leaves through.
4. **Diagnostics**: use `dig`, `curl`, `ss`, `traceroute` and a packet capture purposefully.
5. **TLS handshake**: distinguish a connection failure, a handshake failure and an application error.
6. **HTTP semantics**: status classes and what 4xx versus 5xx implies about the layer at fault.

## What a mature implementation looks like

- A mental model of load balancing, NAT and proxies, and the ability to say which one is in the path.
- Understanding of MTU and fragmentation as a cause of "works for small requests, hangs for large ones".
- Ability to measure latency, retransmissions and packet loss rather than infer them.
- A capture taken before restarting the service, because restarting destroys the evidence.

## Evidence

1. **A traced request**: the command sequence and the output at each stage, from name to response.
2. **A diagnosis note** for a real incident: symptom, checks, conclusion.
3. **A capture file** showing a failing handshake or a refused connection.

## Verification

| Question | Passing answer |
|---|---|
| "This service is unreachable. Walk me through your checks." | Ordered, evidence-based steps from name to port to TLS to HTTP |
| "Which process listens on 8443, and on which interface?" | A command and its output |
| "The certificate is valid in the browser but fails in the client. Why?" | Chain, SNI or trust store explained and tested |
| "The connection works, the request hangs. Where do you look?" | MTU, timeouts, proxy behaviour — with a capture |

## Exercise

1. Choose an HTTPS endpoint and trace it: resolve the name, inspect the TCP connection, complete the handshake, read the HTTP status.
2. Inspect a listening service and identify the process, port and bind address.
3. Capture traffic for one request and locate the handshake in the capture.
4. Break name resolution deliberately (wrong resolver or hosts entry) and document the exact error.
5. Restore it and confirm recovery.

**Acceptance criteria:** each stage is documented with the command and its output; the deliberate failure produces a different, identifiable error; the fix is verified, not assumed.

## Level expectations

| Level | Expectation |
|---|---|
| Junior | Resolves names, checks ports, reads HTTP status codes, reports precise symptoms |
| Middle | Diagnoses TLS, proxy and routing issues, takes and reads captures |
| Senior | Designs network paths, explains failure domains, sets diagnostic standards |

## Related pages

- [DNS](../../networking/dns/index.md)
- [Network Analysis and Diagnostics](../../networking/diagnostics/index.md)
- [Routing](../../networking/routing/index.md)
- [SEC-06 · Encryption in Transit and at Rest](encryption.md)
