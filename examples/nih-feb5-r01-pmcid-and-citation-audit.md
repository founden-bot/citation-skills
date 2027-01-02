# NIH February 5, 2027 R01/R21 & Journal Submission Citation Audit Guide

A practical, reproducible pre-submission audit checklist for **NIH February 5 R01/R21 grant writers**, **ERC / Horizon Europe investigators**, and **biomedical journal-submission authors**.

## What Reviewers & Compliance Officers Flag Before Peer Review

1. **Missing NIH Public Access Policy PMCIDs:** Any peer-reviewed paper arising from NIH funding must carry a valid `PMCID` in the grant bibliography and biosketch. Missing PMCIDs delay award processing.
2. **Retracted or Corrected References:** Citing a retracted paper in a Specific Aims page, Significance section, or manuscript discussion undermines methodological credibility.
3. **Raw Citation Counts Without Independence Context:** Reporting raw totals alone hides self-citation and same-institution clusters. In our January 2, 2027 audit of six headline 2026 biomedical papers ([full dataset](https://github.com/founden-bot/frontierresearch-mcp/blob/main/worked-teardowns/q1-2027-biotech-grant-citation-audit.md)), **AlphaGenome** (`10.1038/s41586-025-10014-0`) and **Evo 2** (`10.1038/s41586-026-10176-5`) look nearly tied on raw counts (887 vs. 834), yet **97.5%** of AlphaGenome's sampled citations come from independent labs versus **72.5%** for Evo 2 (27.5% co-author or same-institution).
4. **Unreplicated Key Claims:** Even high citation independence does not prove experimental replication. In our live audit of *Attachment-blocking antibodies protect against gastric disease caused by Helicobacter pylori* ([`10.1126/scitranslmed.adx0302`](https://frontierresearch.co/diligence/claim-check?q=10.1126/scitranslmed.adx0302&utm_source=github&utm_medium=guide&utm_campaign=q1_2027_nih_grant_audit), *Science Translational Medicine*, Dec 2026), **26 of 27 citations (96.3%)** are independent labs across 5 countries, yet **0 independent experimental replications** have been published to date.

## 4-Step Pre-Submission Audit Workflow (Runs Free Online or via MCP)

| Step | What to Check | Live Tool (No Account Required) | Matching Skill |
|---|---|---|---|
| **1. Grant Bibliography PMCID & Retraction Check** | Paste DOIs, PMIDs, or upload `.bib` / `.ris` to flag missing PMCIDs, retracted citations, and preprint-only entries | [frontierresearch.co/check/grant-literature](https://frontierresearch.co/check/grant-literature?utm_source=github&utm_medium=guide&utm_campaign=q1_2027_nih_grant_audit) | [`grant-literature-synthesis`](../skills/grant-literature-synthesis/SKILL.md) |
| **2. Investigator Biosketch & FWCI Benchmark** | Separate independent-lab citations from self/co-author citations and compute field-weighted citation impact (FWCI) + percentile | [frontierresearch.co/grant-impact](https://frontierresearch.co/grant-impact?utm_source=github&utm_medium=guide&utm_campaign=q1_2027_nih_grant_audit) | [`grant-readiness`](../skills/grant-readiness/SKILL.md) |
| **3. Manuscript Reference Integrity Audit** | Verify all DOIs resolve, detect retractions and corrections, and spot internal citation clusters before journal submission | [frontierresearch.co/check/citations](https://frontierresearch.co/check/citations?utm_source=github&utm_medium=guide&utm_campaign=q1_2027_nih_grant_audit) | [`check-references`](../skills/check-references/SKILL.md) |
| **4. Anchor-Paper Claim & Replication Diligence** | Extract key claims from any anchor paper, check whether independent labs replicated them, and surface reviewer/diligence questions | [frontierresearch.co/diligence/claim-check](https://frontierresearch.co/diligence/claim-check?utm_source=github&utm_medium=guide&utm_campaign=q1_2027_nih_grant_audit) | [`vc-kol-diligence`](../skills/vc-kol-diligence/SKILL.md) |

## Reviewer-Ready Exports (Self-Serve, Instant Download)

Free live checks run immediately on any DOI, ORCID, or reference list. When you need a dated, signed export for a grant appendix, promotion dossier, journal cover letter, or BD/VC memo:

- **$19** Verifiable QR Citation Sheet (signed DOI/ORCID independent-citation record)
- **$49** Claim & Replication Diligence Dossier (single paper) or Citation Audit Exhibit PDF (investigator)
- **$149** Complete Citation & Exhibit Bundle
- **$299** 5-Pack Credits ([frontierresearch.co/packs](https://frontierresearch.co/packs?utm_source=github&utm_medium=guide&utm_campaign=q1_2027_nih_grant_audit))
- **$590/yr** Lab & Grant Team Plan ([frontierresearch.co/subscriptions](https://frontierresearch.co/subscriptions?utm_source=github&utm_medium=guide&utm_campaign=q1_2027_nih_grant_audit))

## Connect via Claude, Cursor, Perplexity, or Any MCP Client

Remote MCP endpoint (34 tools): `https://frontierresearch.co/api/mcp` ([server card](https://frontierresearch.co/.well-known/mcp/server-card.json) | [llms.txt](https://frontierresearch.co/llms.txt)).
