---
title: Page Standards
parent: Reference
nav_order: 2
---

# Page Standards

This page defines the mandatory structure of a tool page. The purpose is consistency: a reader should find the same facts in the same place on every page, and a reviewer should be able to check a page mechanically.

The standards are written for new pages. Existing pages are brought into compliance during the licence audit described in [Sources and Licensing](sources.md).

## Required front matter

```yaml
---
title: Nginx
parent: Web Servers and Proxies
license: BSD-2-Clause        # SPDX identifier, or "proprietary", or "source-available"
status: active               # active | maintained | stale | deprecated | source-available
repo: https://github.com/nginx/nginx
docs: https://nginx.org/en/docs/
alternatives: [caddy, haproxy, traefik]
last_verified: 2026-12-05
---
```

| Field | Meaning | Rule |
|---|---|---|
| `license` | SPDX identifier of the current release | Never guess; take it from the `LICENSE` file in the upstream repository |
| `status` | Maintenance state of the project | `deprecated` requires a named replacement |
| `repo` | Canonical source repository | Empty for projects without a public repository |
| `docs` | Official documentation | Not a tutorial, not a mirror |
| `alternatives` | Paths or names of comparable tools | Keeps the catalogue navigable |
| `last_verified` | Date the page content was checked | Updated on every review, even if nothing changed |

## Required sections

1. **Overview** — what the tool is and what problem it solves, in plain language.
2. **When to use it / when not to** — the decision boundary. A page without a "when not to" is a brochure.
3. **Licence** — see below.
4. **Installation** — the officially supported route for the current major version.
5. **Configuration** — a minimal working configuration, not a copy of the manual.
6. **Operations** — upgrade, backup, and the two or three failures that actually happen.
7. **Alternatives** — comparison with a sentence each, not a table of checkmarks.

Pages in `guides/` may extend this structure; pages in `roles/` and `career/` use their own templates.

## The Licence section

Every tool page carries an explicit licence statement, because the open/proprietary boundary moves:

```markdown
## Licence

BSD-2-Clause — OSI-approved. Verified from the upstream `LICENSE` file on 2026-12-05.
```

Rules for this section:

- State the identifier and whether the licence is OSI-approved.
- If the project changed licence, say when and what the earlier licence was.
- If the licence restricts offering the software as a managed service (SSPL, BUSL, Elastic License), say so explicitly — this is the obligation most often missed.
- If the project is source-available rather than open source, use that term and link the open fork when one exists.

## Review checklist

A page passes review when:

- [ ] every required front-matter field is present;
- [ ] the licence is taken from the upstream `LICENSE` file and dated;
- [ ] a "when not to use it" section exists;
- [ ] installation instructions match the current major version;
- [ ] alternatives are named;
- [ ] `last_verified` is current;
- [ ] no text is copied from a source with restrictive licensing.
