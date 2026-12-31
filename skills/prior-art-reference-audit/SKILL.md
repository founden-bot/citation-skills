---
name: prior-art-reference-audit
description: Audit a BibTeX (.bib), RIS (.ris), Zotero CSL-JSON (.json), Overleaf bibliography, or USPTO IDS / patent Non-Patent Literature (NPL) file for citation independence, retraction and contradiction risk, preprint editions, and external granted US patent citations via Frontier.
---

# Reference-File Prior-Art, Citation Independence & Risk Audit

Use this skill when a university tech-transfer office (TTO), corporate IP / patent-landscape analyst, or biomedical/AI R&D or grant team hands you a reference export (`.bib`, `.ris`, Zotero `.json`, Overleaf `.bib` + `.tex`, or a pasted USPTO IDS / NPL citation list) and needs to verify:

1. **Citation independence and cross-file concentration**: separate papers from an originating inventor or institution (`origin` filter) from external prior art, flag repeated author/lab clusters across the file, and check the independent vs. originating-group citing ratio on foundational works.
2. **Retraction, correction, and contradiction risk**: screen every resolved work against Crossref (including Retraction Watch), OpenAlex, Europe PMC `CommentIn` linkages, and targeted contradicting/failed-replication citing studies, and check whether preprints have a published peer-reviewed journal edition.
3. **External granted US patent citations**: query USPTO PatentsView (CC BY 4.0) for non-inventor granted US patents and corporate assignees citing the works in the file.

## Via Frontier MCP (`https://frontierresearch.co/api/mcp`)

Call the read-only MCP tool `audit_reference_file_prior_art`:

- `references`: raw `.bib`, `.ris`, Zotero CSL-JSON, or newline-separated DOIs, PMIDs, arXiv IDs, or patent NPL lines (up to 25 works).
- `track`: `"tto"` (tech-transfer / invention disclosure), `"patent"` (corporate IP / IDS prior art), or `"grant"` (biomedical & AI R&D / grant teams).
- `origin` (optional): originating inventor name, ORCID iD, or institution to separate originating-group references from external prior art.
- `context` (optional): invention disclosure, patent claim, or grant scope label.

## Interactive Web Workflow & Shareable Dossiers

- Direct browser tool (local `.bib`/`.ris`/`.json` parsing + optional Overleaf `.tex` cited-key filter, zero server storage of manuscripts): https://frontierresearch.co/check/prior-art-audit
- Free live proof on screen, with optional self-serve export to a $49 shareable dossier (Exhibits A through G, 3 audit CSVs, and 10 QR-verifiable dated links) or a $199 5-dossier office pack on one institutional Stripe PDF tax invoice.
- For deep single-paper passage-level replication vs. contradiction analysis, pair with https://frontierresearch.co/diligence/claim-check.
