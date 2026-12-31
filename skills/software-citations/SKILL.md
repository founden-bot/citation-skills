---
name: software-citations
description: Separates verifiable citations of citable research software releases (Zenodo, Bioconductor, CRAN, ASCL, CITATION.cff) from citations of related methods or software papers (such as JOSS), without double-counting. Excludes the union of software contributors and paper co-authors, and distinguishes verbatim documented independent use in open text (NCBI PMC full text and Semantic Scholar) from verified citations where the source supports only a citation. Use when a research software author or RSE is preparing a tenure/promotion dossier, NSF/NIH/ERC grant narrative, or impact record.
license: MIT
---

# Research software citations vs. related paper citations

Paper-only citation reports miss direct citations to software archives (Zenodo, Bioconductor, CRAN, ASCL) or double-count studies that cite both a software release and a companion methods/JOSS paper. Moreover, a bibliographic link alone proves only a citation, not that the citing group ran the software.

If the `frontier` MCP server (`https://frontierresearch.co/api/mcp`) is connected, call `check_software_citations` directly:

- `records`: one or more DOIs, OpenAlex work IDs (`W...`), or a pasted `CITATION.cff` file (up to 12 records).
- `author` (optional): maintainer ORCID iD or OpenAlex author ID to exclude broader career co-authors beyond the listed software/paper contributors.
- `software_name` (optional): software title for the generated impact statement.

Interactive web audit, role toggles, two-period comparison, LaTeX copy, and CSV exports:
`https://frontierresearch.co/check/software-citations`

## Rules for defensible software impact reporting

1. **Keep targets distinct and deduplicated:** always report (a) software release only, (b) both software release and related paper (counted once in the total), and (c) related paper only. Never sum raw counts across a release DOI and a methods paper DOI.
2. **Exclude the union team:** software archive records often list contributors who do not appear on the methods paper byline. Exclude authors across all selected records plus known career co-authors, retractions, and incomplete citing bylines.
3. **Never equate a citation with proven use:** present verbatim methods/operational use quotes from open-access PMC full text or Semantic Scholar separately from mention-only passages and works without open text. Explicitly state when a source supports a verifiable citation only.
4. **State coverage limits verbatim:** if OpenAlex reports more citing works than audited, or if a software record has 100+ contributors or unidentified authors, include those limits beside the figures.
