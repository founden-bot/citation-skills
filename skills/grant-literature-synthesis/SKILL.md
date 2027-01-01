---
name: grant-literature-synthesis
description: Generate a DOI-verified foundational and 2024-2027 grant literature synthesis, gap-in-literature diagnostic, NIH Public Access PMCID check, Crossref retraction screen, and clean BibTeX/RIS/NIH NLM bibliography from one research topic or specific aim via Frontier.
---

# Grant-Deadline Literature Synthesis, Gap Check & NIH PMCID Pack

Use this skill when a PI, postdoc, PhD student, or university grant writer preparing an **NIH R01 (Feb 5)**, **NSF**, **ERC / Horizon Europe**, or fellowship/thesis proposal needs to go from a research topic or specific aim (plus optional draft `.bib`/`.ris` or DOI list) to verified, zero-hallucination literature and grant-ready exports:

1. **Zero-hallucination foundational + 2024-2027 frontier retrieval**: queries OpenAlex (`title_and_abstract.search` ranked by relevance + field-normalized impact), Europe PMC, and Crossref live. Every DOI, PMID, PMCID, author list, and FWCI comes from primary bibliographic records.
2. **NIH Public Access Policy PMCID audit & Crossref retraction screen**: batch-verifies PMIDs, PMCIDs, NIH/HHS grant linkages, retractions, expressions of concern, publisher corrections, and unreviewed preprints.
3. **Gap-in-literature & missing-draft check**: computes 2019-2026 annual publication momentum, maps dense core vs. sparse under-studied sub-themes, and compares the retrieved frontier against the researcher's pasted or uploaded `.bib`/`.ris` draft to flag high-impact 2024-2027 papers their proposal forgot to cite.
4. **DORA-compliant exports (zero Journal Impact Factors)**: previews the top 5 verified papers free with downloadable `.bib`, `.ris`, and NIH NLM samples plus plain-text and LaTeX Rigor of Prior Research statements. Full 28-paper pack ($49 one-time), 5-pack ($199), or 5-seat Lab & Grant Team subscription ($590/yr or $59/mo) with instant Stripe PDF tax invoice.

## Live endpoints

- **Interactive web workflow (no account needed):** https://frontierresearch.co/check/grant-literature
- **JSON API (free 5-paper preview + full KPIs/gaps):** `POST https://frontierresearch.co/api/grant-literature` with `{"topic": "<specific aim>", "funder": "nih|nsf|erc|fellowship", "draftText": "<optional DOIs or BibTeX>"}`
- **Remote MCP tool (v1.29.0):** `grant_literature_synthesis` at `https://frontierresearch.co/api/mcp` (or OAuth 2.1 connect at `https://frontierresearch.co/api/mcp/connect`)
