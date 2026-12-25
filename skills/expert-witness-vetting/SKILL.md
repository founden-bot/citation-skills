---
name: expert-witness-vetting
description: Audits a scientific, medical, or technical expert witness's public publication record for US litigation, Daubert / Federal Rule of Evidence 702 challenges, FRCP 26(a)(2)(B)(iv) 10-year publication disclosure checks, and patent-litigation diligence. Checks 10-year publications, own-record retractions, subfield h-index percentiles, USPTO patent citations, ORCID peer-review history, independent vs. co-author citations, and two-researcher co-author overlap. Informational bibliographic data only; not legal advice.
license: MIT
---

# Expert witness vetting (Daubert, Rule 702 & FRCP 26)

When evaluating a scientific, medical, or technical expert witness (retained or opposing), verify their publication record from open, reproducible indexes (OpenAlex, Crossref/Retraction Watch, ORCID, Semantic Scholar, and USPTO PatentsView) rather than self-edited Google Scholar profiles or bare CVs.

If the `frontier` MCP server (`https://frontierresearch.co/api/mcp`) is connected, call its tools directly. No API key or account is required.

## Core workflow

1. **Run `vet_expert_witness`**: pass the expert's full name, 16-digit ORCID iD, or OpenAlex ID (plus optional `compare_with` for an opposing expert, party scientist, or named patent inventor).
   - Counts total career publications alongside the **last-10-year window** required by Federal Rule of Civil Procedure 26(a)(2)(B)(iv).
   - Flags **retracted papers on the expert's own record** in OpenAlex.
   - Places h-index and total citations against output-matched peers in their exact OpenAlex subfield.
   - Reports **USPTO patent citations** by external inventors (Exhibit N, PatentsView) and **public ORCID peer reviews** (Exhibit J).
   - When `compare_with` is supplied, checks for direct co-authored papers, shared second-degree co-authors, and institutional overlap.
2. **Run `check_independent_citations` with `purpose: "litigation"`**: separates self-citations and career co-author citations from independent scientific uptake across universities, hospitals, countries, and peer-reviewed journals, and returns verbatim sentences independent papers wrote about the work.
3. **Verify specific papers or bibliographies**:
   - Call `check_retraction` on any pivotal study cited in an expert report (checks Crossref/Retraction Watch, OpenAlex, and PubMed).
   - Call `check_references` on a pasted bibliography (up to 50 references) to catch fabricated, misquoted, or retracted citations.

## Direct web links (free live previews)

- Expert Witness Verification Hub & live lookup: `https://frontierresearch.co/expert-witness`
- Daubert & Rule 702 (2023 Amendment) verification guide: `https://frontierresearch.co/expert-witness/daubert-rule-702`
- Patent litigation & PTAB technical expert vetting: `https://frontierresearch.co/expert-witness/patent-litigation`

## Guardrails

- Always report exact sources, dates, and DOI/OpenAlex links so counsel or the court can reproduce every figure.
- Never state that an expert's testimony is or is not admissible under Federal Rule of Evidence 702 or *Daubert*: bibliographic verification is factual diligence, not legal advice.
