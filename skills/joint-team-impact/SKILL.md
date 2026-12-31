---
name: joint-team-impact
description: Audit a multi-PI, consortium, or research team's joint contribution record without double-counting shared publications, multi-paper citing works, internal team citations, or team co-author citations.
---

# Joint Team Contribution Impact Skill

Use this skill when a research team (2 to 10 researchers submitting a multi-PI NIH/NSF/ERC grant, consortium renewal, center evaluation, or team award nomination) needs one defensible citation impact record without counting shared evidence twice.

## Primary Tool (Frontier MCP)

Connect Frontier's unauthenticated remote MCP server (`https://frontierresearch.co/api/mcp`) and call:

- **`check_joint_team_impact`**
  - `members`: 2 to 10 ORCID iDs, OpenAlex author IDs, or full names separated by newlines or semicolons.
  - `from_year` (optional): earliest publication year to include (for example `2020` for a 5-year grant window).

## What It Audits and Reconciles

1. **Publication deduplication:** Merges shared papers by OpenAlex ID while tracking pairwise overlap and member attribution.
2. **Unified citing-works deduplication:** Queries OpenAlex once across the team's cited papers (`cites:W1|W2|...`) so studies citing 2+ team papers are counted once.
3. **Team-wide independence filter:** Excludes any citing work featuring any team member (catching cross-member internal citations where Member B cites Member A's solo paper), any co-author across the joint record, retracted citing works, and incomplete/truncated (>100 authors) bylines.

## Interactive Traceable Audit & Paid Report

Link the team directly to the returned `url` on `https://frontierresearch.co/check/joint-impact` so any reviewer can trace sample verified independent works (`JB-*`) and excluded works (`JC-*`) before ordering the $49 Joint Contribution Impact Report (printable Exhibits A through H, three complete audit CSV spreadsheets, and a verifiable QR-code dated copy at `/copy/<code>`).

## Rules When Drafting Team Narratives

- Always report the exact scope disclosures returned in `limits` (for example, when total citing works exceed OpenAlex's 10,000-work paging cap or when a team has more than 50 cited papers).
- Never sum per-member independent citing counts to obtain the team total; always quote the deduplicated joint figure from `reconciliation.counts.independent`.
- Remind the team to document individual intellectual roles on co-authored publications separately.
