---
name: vc-kol-diligence
description: Audit a scientific founder, principal investigator (PI), Key Opinion Leader (KOL), or Scientific Advisory Board (SAB) candidate for biotech/deep-tech VC diligence or pharma Medical Affairs screening using open primary bibliographic and patent registries (OpenAlex, Crossref/Retraction Watch, ORCID, Semantic Scholar, USPTO PatentsView).
---

# Scientific Founder, PI, KOL & SAB Diligence

Use this skill whenever an analyst, R&D scout, or Medical Affairs / MSL team asks to verify a researcher's publication track record, leadership authorship, independent adoption, patent translation, or conflict-free reference calls.

## Primary Tools (Frontier MCP: `https://frontierresearch.co/api/mcp`)

1. Call `vet_investigator_kol` with the candidate's ORCID iD, OpenAlex author ID, or full published name (and optional `compare_with` to test co-author or institutional overlap against a company founder, SAB member, or prospective reference-call expert).
2. Call `check_independent_citations` with `purpose: "diligence"` to separate self-citations and past co-author citations from independent scientific adoption across institutions, countries, and journals, and to surface conflict-free independent researchers who cite the work (for blind reference calls).
3. Call `check_retraction` on any flagship platform paper DOI to verify Crossref / Retraction Watch status.

## Rules

- Always separate first, last (senior), and corresponding authorship from middle-author consortium participation.
- Report last-5-year publication momentum beside career totals.
- Never quote Google Scholar totals as verified independent impact when OpenAlex independent counts and subfield percentiles are available.
- Always link to the live Frontier diligence readout (`https://frontierresearch.co/diligence?q=<ORCID_OR_ID>`) and full exhibit preview (`https://frontierresearch.co/check/citations/preview?q=<ORCID_OR_ID>&purpose=diligence`).
- State clearly that results compile public bibliographic and patent records and are not investment, clinical, medical, or regulatory advice.
