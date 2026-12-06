---
title: Network Engineer
parent: IT Roles
---

# Network Engineer

The Network Engineer designs, implements and operates the network: routers, switches, firewalls, VPNs, load balancers and the protocols that move traffic between systems. In small companies this role is usually folded into the sysadmin position until the network grows complex enough to justify a specialist. This page maps the role into its responsibility domains and the concrete technologies that belong to each one.

A profile has two layers: the **core**, mandatory for everyone with production access, and the **role-specific** scope described below.

## Core requirements (mandatory)

See [Core Competencies](../career/core/index.md) for the full requirements. The third column states whether the role owns the competency or only has to respect it.

| ID | Competency | Position in this role |
|---|---|---|
| [SEC-01](../career/core/authentication.md) | Authentication and accounts | Owns network device accounts |
| [SEC-02](../career/core/secret-management.md) | Secrets and credentials | Owns device credentials and keys |
| [SEC-03](../career/core/least-privilege.md) | Least privilege | Owns privilege levels on devices |
| [SEC-04](../career/core/patch-management.md) | Patch and vulnerability lifecycle | Owns firmware and OS patching |
| [SEC-05](../career/core/backup-restore.md) | Backup and verified restore | Applies: configuration backups and restore |
| [SEC-06](../career/core/encryption.md) | Encryption in transit and at rest | Owns TLS, IPsec and VPN cryptography |
| [SEC-07](../career/core/auditing.md) | Auditing and activity logging | Owns device syslog and flow logs |
| [SEC-08](../career/core/remote-access.md) | Remote administrative access | Owns the remote management path |
| [SEC-09](../career/core/data-classification.md) | Data classification and retention | Understands: classification of traffic data |
| [SEC-10](../career/core/incident-response.md) | Incident detection and escalation | Owns network incident escalation |
| [NET-01](../career/core/networking.md) | Networking fundamentals | Owns end-to-end network diagnosis |
| [DOC-01](../career/core/documentation.md) | Documentation and runbooks | Owns network diagrams and change records |

## Job duties

1. Design and operate routing and switching for LAN/WAN ([Routing and switching](#routing-and-switching)).
2. Configure and manage firewalls and network access control ([Firewalls](#firewalls)).
3. Run site-to-site and remote-access VPNs ([VPN and remote access](#vpn-and-remote-access)).
4. Balance traffic across services ([Load balancing](#load-balancing)).
5. Operate DNS and DHCP infrastructure ([DHCP and DNS infrastructure](#dhcp-and-dns-infrastructure)).
6. Diagnose and troubleshoot network issues ([Diagnostics and troubleshooting](#diagnostics-and-troubleshooting)).
7. Maintain IPAM and network observability ([Network observability and IPAM](#network-observability-and-ipam)).

## Responsibility domains

### Routing and switching

- Routing suites: [FRRouting](../networking/routing/frr.md), [VyOS](../networking/routing/vyos.md), [BIRD](../networking/routing/bird.md).
- Software-defined switching: [Open vSwitch](../networking/routing/openvswitch.md), [ONOS](../networking/switching/onos.md), [Faucet](../networking/switching/faucet.md).
- Protocols: [OSPF, BGP, VLANs, STP](../foundations/protocols/index.md).

### Firewalls

- Host firewalls: [nftables](../networking/firewalls/nftables.md), [iptables](../networking/firewalls/iptables.md), [pf](../networking/firewalls/pf.md).
- Appliance/software firewalls: [pfSense/OPNsense](../networking/firewalls/index.md).

### VPN and remote access

- WireGuard: [WireGuard](../networking/vpn/wireguard.md).
- TLS VPN: [OpenVPN](../networking/vpn/openvpn.md).
- Mesh overlays: [Tailscale](../networking/vpn/tailscale.md), [ZeroTier](../networking/vpn/zerotier.md).

### Load balancing

- Layer 4: [HAProxy](../communications/web/haproxy.md), [Keepalived/VIP](../networking/load-balancing/keepalived.md).
- Layer 7: [Envoy](../networking/load-balancing/envoy.md), [Traefik](../networking/load-balancing/traefik.md), [Varnish](../networking/load-balancing/varnish.md).

### DHCP and DNS infrastructure

- DNS: [BIND](../networking/dns/bind.md), [dnsmasq](../networking/dns/dnsmasq.md), [CoreDNS](../networking/dns/coredns.md), [Unbound](../networking/dns/unbound.md), [PowerDNS](../networking/dns/powerdns.md).
- DHCP: [Kea](../networking/dhcp/kea.md), [ISC DHCP](../networking/dhcp/isc-dhcp.md).

### Diagnostics and troubleshooting

- Packet analysis: [Wireshark](../networking/diagnostics/wireshark.md), [tcpdump](../networking/diagnostics/tcpdump.md), [netcat](../networking/diagnostics/netcat.md).
- Path tracing: [MTR](../networking/diagnostics/mtr.md).

### Network observability and IPAM

- Network monitoring and asset registry: [NetBox](../engineering/eam/netbox.md), [GLPI](../engineering/eam/glpi.md).
- Protocol-level metrics: [Prometheus via SNMP exporters](../observability/monitoring/prometheus.md).

## Out of scope

- Server operating systems and applications (sysadmin).
- Application security scanning (SecOps/DevSecOps).
- Developing software (developer).
- Content-level WAF rules and DDoS application hardening (often shared with SecOps).

## Career path

- **SysAdmin → Network Engineer** — sysadmins who specialize in the network layer.
- **Network Engineer → Cloud Engineer** — when the network moves into cloud VPCs, load balancers and Cloud WAN.
- **Network Engineer ↔ SecOps** — firewalls and segmentation boundaries are shared territory.

## Related

- [System Administrator](sysadmin.md)
- [Cloud Engineer](cloud-engineer.md)
- [SecOps / Security Engineer](secops.md)