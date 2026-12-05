---
title: Sources and Licensing
parent: Reference
nav_order: 1
---

# Sources and Licensing

This page is the registry of external sources used to write the handbook, and the rules that govern how their material may be reused.

It is an editorial policy, not legal advice. Where a licence is marked *not verified*, check the source page before reusing anything from it.

## Rules

1. **The text we publish is written by us.** External sources are used for facts, terminology, structure and cross-checking — not for copying prose.
2. **Verbatim quotation is allowed only from public-domain or attribution-only (CC BY) sources**, with a link and attribution.
3. **Non-commercial and no-derivatives sources** (CC BY-NC, CC BY-ND, CC BY-NC-ND): facts and structure only, no adapted text.
4. **ShareAlike sources** (CC BY-SA): material incorporated into the handbook would force the same licence on the result, so only facts, checklists and requirement wording are taken.
5. **Vendor training content** (Microsoft Learn, AWS Skill Builder, Cisco, Red Hat): module sequence and topic coverage only. Text, screenshots and lab descriptions are not reused.
6. **Every new source is added to this table before it is used**, with its licence and the exact limits of reuse.

Facts and ideas are not protected by copyright; a particular expression of them is. That is why the rules separate *what we state* from *how a source states it*.

## Sources

| Source | Licence | What we take | What we must not | Verified |
|---|---|---|---|---|
| [NIST SP 800 series](https://csrc.nist.gov/publications) | US Government work; public domain in the US | requirement wording, control baselines | implying NIST endorsement | not verified |
| [CISA advisories and KEV](https://www.cisa.gov/known-exploited-vulnerabilities-catalog) | US Government work | facts, exploited-vulnerability data | implying endorsement | not verified |
| [OWASP Top 10, ASVS, Cheat Sheets](https://owasp.org) | CC BY-SA (commonly stated) | checklists, requirement wording | verbatim reuse without ShareAlike compliance | not verified |
| [Kubernetes documentation](https://kubernetes.io/docs/) | CC BY 4.0 | concepts, command syntax | — | 2026-12-05 |
| [Google SRE books](https://sre.google/books/) | CC BY-NC-ND (commonly stated) | ideas, chapter structure | derivative text, commercial reuse | not verified |
| [Microsoft Learn](https://learn.microsoft.com/training/) | proprietary | module sequence, topic coverage | any text, screenshots, lab descriptions | — |
| [GitLab Handbook](https://handbook.gitlab.com) | public; licence to be checked per page | process examples | copying | not verified |
| [MITRE ATT&CK](https://attack.mitre.org) | to be checked | technique names, mapping | — | not verified |
| [CIS Benchmarks](https://www.cisecurity.org/cis-benchmarks) | free download, redistribution restricted | recommendations as a reference | redistributing benchmark text | not verified |

## Tool licences audited

Verified from the `LICENSE` file in the upstream repository on 2026-12-05:

| Project | Licence | Note |
|---|---|---|
| HashiCorp Terraform | BUSL 1.1 | Source-available, not open source; [OpenTofu](https://opentofu.org) is the MPL-2.0 fork |
| HashiCorp Vault | BUSL 1.1 | Source-available; [OpenBao](../automation/secrets-management/openbao.md) is the MPL-2.0 fork |
| OpenBao | MPL-2.0 | Community fork under the Linux Foundation |
| Redis | AGPL-3.0 | Since Redis 8; the 7.4 line was distributed under RSALv2/SSPL |
| Elasticsearch | AGPL-3.0 / Elastic License 2.0 / SSPL | Triple licence; pick the one that fits your distribution model |
| MongoDB Community | SSPL | Not OSI-approved; check obligations before offering it as a service |

This table exists because the open/proprietary boundary moves. A project that was open source in a tutorial may be source-available today, and a page that does not say so is misleading.

## Adding a source

Before adding a source to a page:

1. Find the licence on the source's own site, not in a third-party summary.
2. Decide which of the rules above apply.
3. Add a row to the table with the limits of reuse.
4. If the licence cannot be established, use the source for orientation only and cite nothing from it.
