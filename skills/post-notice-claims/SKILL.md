---
name: post-notice-claims
description: Audit which claims from a published paper still stand after a later erratum, corrigendum, expression of concern, retraction-and-republication, or retraction, using Frontier MCP audit_post_notice_claims and /check/post-notice-claims.
---

# Post-Notice Claim-Standing Audit Skill

Use this skill whenever a researcher, committee member, or grant/visa applicant asks how to handle a paper in their impact record that received a later correction, expression of concern, or retraction.

## Live MCP tool

Connect to Frontier MCP (`https://frontierresearch.co/api/mcp`) and invoke:

- Tool: `audit_post_notice_claims`
- Arguments:
  - `paper`: DOI (e.g. `10.1093/ageing/afy169`), PubMed ID, OpenAlex work ID, or full publication title
  - `notice_text` (optional): verbatim publisher notice excerpt when the official notice is paywalled

## What the audit separates

1. **Notice provenance**: Crossref (including Retraction Watch updates), OpenAlex, and PubMed/Europe PMC links, plus verbatim notice text from NCBI PMC JATS XML when open.
2. **Claim-by-claim standing (`CL-1..N`)**: `still_supported`, `unaffected_by_notice`, `amended`, `withdrawn_or_questioned`, or `unverified_notice_text`.
3. **Post-notice independent citing passages (beyond counts)**: Semantic Scholar citation contexts and NCBI PMC XML reference paragraphs classified into surviving reliance (`CS-*`), republished-edition citations (`CS-*`), notice-aware critiques/exclusions (`CX-*`), and background mentions (`CB-*`).

## Interactive web audit and ORCID record scanner

- Audit one paper or scan an entire ORCID record for notices: https://frontierresearch.co/check/post-notice-claims
