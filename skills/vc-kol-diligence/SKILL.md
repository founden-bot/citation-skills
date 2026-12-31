---
name: vc-kol-diligence
description: Audit a scientific founder, principal investigator (PI), Key Opinion Leader (KOL), SAB candidate, or cited breakthrough paper/claim for biotech BD, deep-tech VC diligence, and pharma Medical Affairs using open primary bibliographic and patent registries (OpenAlex, Crossref/Retraction Watch, ORCID, PubMed, NCBI PMC XML, Semantic Scholar, USPTO PatentsView).
---

# Scientific Founder, KOL & Breakthrough Claim Diligence

Use this skill whenever an analyst, biotech BD lead, R&D scout, or Medical Affairs / MSL team asks to verify either (A) a researcher/founder/KOL track record OR (B) whether a breakthrough paper or pitch-deck claim holds up against independent replication, newer contradicting studies, formal comments, and publisher notices.

## Primary Tools (Frontier MCP: `https://frontierresearch.co/api/mcp`)

1. **Verify a breakthrough paper or pitch/vendor claim:** Call `audit_scientific_claim` with the cited paper DOI, arXiv ID, PubMed ID, OpenAlex work ID, or title (plus optional `claim` text from the deck or vendor sheet). It separates independent-lab citing studies from originating-author and same-institution follow-ups, surfaces newer contradicting studies, failed replications, PubMed `CommentIn` commentaries, caveats, post-publication notices, preprint status, and external USPTO patent citations, and returns technical diligence questions plus the live audit URL (`https://frontierresearch.co/diligence/claim-check?q=<DOI>`).
2. **Vet a scientific founder, PI, KOL, or SAB candidate:** Call `vet_investigator_kol` with the candidate's ORCID iD, OpenAlex author ID, or full published name (and optional `compare_with` to test co-author or institutional overlap against a company founder, SAB member, or prospective reference-call expert).
3. **Audit independent citations & blind reference peers:** Call `check_independent_citations` with `purpose: "diligence"` to separate self-citations and past co-author citations from independent scientific adoption across institutions, countries, and journals, and to surface conflict-free independent researchers for blind reference calls.
4. **Check formal publisher notices & post-notice claims:** Call `check_retraction` or `audit_post_notice_claims` on any flagship platform paper DOI to verify Crossref / Retraction Watch status and surviving vs. withdrawn claims.

## Rules

- Never confuse a clean retraction badge or high citation count with independent replication: preprints and high-profile papers can be contradicted by independent labs without ever receiving a formal retraction notice.
- Never count follow-up papers from the original authors or same institution as independent replication.
- Always separate first, last (senior), and corresponding authorship from middle-author consortium participation when vetting founders or KOLs.
- Report last-5-year publication momentum beside career totals.
- Never quote Google Scholar totals as verified independent impact when OpenAlex independent counts and subfield percentiles are available.
- Always link to the live Frontier diligence readout (`https://frontierresearch.co/diligence/claim-check?q=<DOI>` for paper/claim diligence, `https://frontierresearch.co/diligence?q=<ORCID_OR_ID>` for investigator diligence).
- State clearly that results compile public bibliographic and patent records and are not investment, clinical, medical, or regulatory advice.
