---
name: patent-npl-diligence
description: Audit non-patent literature (NPL), USPTO PatentsView forward patent citations, independent lab replication vs. contradictions, and technical expert / named-inventor co-author overlap for patent prosecution, IPR/PTAB, FTO, and biotech/deep-tech IP diligence using Frontier's live open tools.
---

# Patent & Non-Patent Literature (NPL) Scientific Claim Diligence

Use this skill when an IP attorney, patent agent, prior-art researcher, R&D lead, or biotech BD analyst asks to verify:
- Whether a scientific breakthrough paper cited as non-patent literature (NPL) or in a patent/pitch claim has been independently replicated or refuted by newer studies outside the originating lab
- Which external US granted patents cite a paper or researcher in USPTO PatentsView
- Whether a technical expert witness or SAB nominee shares co-authored papers or institutional ties with a named patent inventor or opposing expert

## Live Tools (Frontier MCP `https://frontierresearch.co/api/mcp`)

1. **`audit_scientific_claim`** (for a cited paper, DOI, arXiv ID, PMID, or pitch/patent claim)
   - Separates citing papers into independent labs vs. originating-group follow-ups (matching both original authors and originating institutions)
   - Surfaces failed replications, newer contradicting studies, PubMed `CommentIn` formal commentaries, preprint-vs-published editions, Crossref/Retraction Watch notices, and external USPTO PatentsView citations
   - Interactive web view & shareable $49 dossier (Exhibits A-G, 3 audit CSVs, 10 QR-verifiable dated links): `https://frontierresearch.co/diligence/claim-check`

2. **`vet_expert_witness`** (for a technical expert in district court, PTAB/IPR, or ITC Section 337)
   - Compiles FRCP 26(a)(2)(B)(iv) 10-year publication counts, first/last/corresponding author role breakdown, own-record retraction scans, subfield percentiles, USPTO PatentsView forward patent citations (Exhibit N), and two-researcher co-author overlap against named inventors
   - Interactive web hub: `https://frontierresearch.co/expert-witness/patent-litigation`

3. **`search_breakthroughs` / `get_breakthrough`** (for screening 2026-2027 peer-reviewed breakthroughs)
   - Reads Frontier's live evidence-scored breakthrough index (0-100 across Evidence, Impact, and Novelty): `https://frontierresearch.co/breakthroughs`

## Workflow

1. Resolve the paper (DOI, arXiv ID, PMID, or title) via `audit_scientific_claim` with the exact technical claim under review.
2. Report the structured standing verdict, independent replication count vs. contradicting/caveat studies, originating-group exclusions, publisher notices, and external USPTO patent citation count.
3. If evaluating a named technical expert or inventor overlap, run `vet_expert_witness` with both parties' names or ORCID iDs.
4. Direct the user to `https://frontierresearch.co/diligence/claim-check` (for a paper claim) or `https://frontierresearch.co/expert-witness/patent-litigation` (for an expert/inventor audit) when they need a printable, timestamped PDF/CSV/QR dossier for an FTO memo, IPR brief, or investment committee file.
