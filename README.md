# Research and citation skills for Claude, Gemini, Perplexity and Codex

Twelve skills for comparing research papers and checking citation figures. They read open data (OpenAlex, Crossref with Retraction Watch, Europe PMC, DataCite, Open Library, Semantic Scholar) through [Frontier's](https://frontierresearch.co) free tools. No key, no account.

| Skill | What it does | Ask, for example |
| --- | --- | --- |
| [patent-npl-diligence](skills/patent-npl-diligence/SKILL.md) | Audits non-patent literature (NPL) claims for independent replication vs. contradictions, USPTO PatentsView forward citations, and expert/inventor co-author overlap | "Has this breakthrough paper cited in a patent claim been independently replicated or contradicted, and which external US patents cite it?" |
- **`grant-literature-synthesis`** (`skills/grant-literature-synthesis/SKILL.md`): Enter one research topic or grant specific aim (plus optional draft `.bib`/`.ris` or DOIs) to retrieve 28 DOI-verified foundational and 2024-2027 papers from OpenAlex, Europe PMC, and Crossref, check NIH Public Access PMCIDs and Crossref retractions, detect literature gaps and missing draft papers, and export clean BibTeX, RIS, and NIH NLM bibliographies ([live tool](https://frontierresearch.co/check/grant-literature)).
- **`prior-art-reference-audit`** (`skills/prior-art-reference-audit/SKILL.md`): Audit an entire BibTeX (`.bib`), RIS (`.ris`), Zotero CSL-JSON, Overleaf, or USPTO IDS / patent NPL file (up to 25 papers) for citation independence, cross-file lab concentration, retraction/contradiction risk, preprint published editions, and external granted US patent citations ([live tool](https://frontierresearch.co/check/prior-art-audit)).
| [technology-scouting](skills/technology-scouting/SKILL.md) | Compare papers for R&D or grant review by relevance, evidence and novelty | "Which graphene paper should I read first to understand plasmons in a bilayer?" |
| [grant-readiness](skills/grant-readiness/SKILL.md) | Verifies independent citations, subfield percentiles, DORA-compliant metrics, retractions, and NSF COA collaborators for NIH, NSF, and ERC grants | "Verify my ORCID record and benchmark my citations for an NIH R01 / ERC Consolidator biosketch" |
| [software-citations](skills/software-citations/SKILL.md) | Separates citations of software releases (Zenodo, Bioconductor, CRAN, CITATION.cff) from related papers, deduplicates overlap, and separates documented use from citation-only records | "Separate citations of my Zenodo release from my JOSS paper and show which independent papers document actual use" |
| [citation-impact](skills/citation-impact/SKILL.md) | Compares a paper or a record with its field: FWCI, citation percentile, h-index percentile, citations by strangers | "Is an h-index of 14 good in molecular biology ten years after a first paper?" |
| [check-references](skills/check-references/SKILL.md) | Finds invented, wrong and retracted references in a list or a .bib file | "Check my references.bib before I submit" |
| [eb1a-niw-citation-evidence](skills/eb1a-niw-citation-evidence/SKILL.md) | Citation evidence for a US EB-1A, EB-1B, NIW or O-1A petition, with the Policy Manual word for word and what the 997 appeal decisions of 2026 say | "Draft the original contributions part of my EB-1A letter" |
| [fellow-nomination](skills/fellow-nomination/SKILL.md) | Drafts a nomination for IEEE, AGU, AAAS or APS Fellow, or a letter to another society, from a colleague's papers, with the society's own rules and the 2027 deadline | "Help me nominate a colleague for IEEE Fellow" |
| [expert-witness-vetting](skills/expert-witness-vetting/SKILL.md) | Audits a scientific or medical expert witness for Daubert / Rule 702, FRCP 26 10-year publications, retractions, USPTO patent citations, and co-author overlap | "Vet ORCID 0000-0002-1864-3851 as a scientific expert witness and check co-author overlap with Drew Weissman" |
| [vc-kol-diligence](skills/vc-kol-diligence/SKILL.md) | A scientific founder's or investigator's record for an investor or a company: recent papers, senior authorship, retractions, US patents that cite the work, co-author overlap | "What does this founder's publication record show?" |

## Compare papers for a research decision

Two graphene papers both scored 70. One led on evidence and the other on novelty. Which should you read for a grant proposal? Start with the question the paper can actually answer. [Read the worked example and reproduce all 839 comparisons](benchmarks/tied-papers/README.md).

- **Claude**. Upload [technology-scouting.zip](https://github.com/founden-bot/citation-skills/raw/refs/heads/main/downloads/technology-scouting.zip) in Skills.
- **Perplexity Computer**. Download [SKILL.md](https://github.com/founden-bot/citation-skills/raw/refs/heads/main/skills/technology-scouting/SKILL.md) and upload that file in Skills.
- **Gemini CLI**. Install the extension below. The same skill is included.

Try asking "Compare graphene papers from November and December 2026 for an R&D review. Which addresses bilayer plasmons? If I put evidence first, does my choice change? Show the DOIs." The skill uses a public field query or a supplied export and keeps the text of the proposal out of that query.

[Browse a weekly physics brief](https://frontierresearch.co/teams/briefing/physics?utm_source=citation-skills&utm_medium=agent&utm_campaign=q1_scouting_skill) or [review a researcher's citations for a grant](https://frontierresearch.co/grant-impact?utm_source=citation-skills&utm_medium=agent&utm_campaign=q1_scouting_skill).

## Install

Any agent that reads skills:

```bash
npx skills add founden-bot/citation-skills
```

Claude Code, with the tools connected as an MCP server:

```
/plugin marketplace add founden-bot/citation-skills
/plugin install citation-skills@frontier
```

Gemini CLI, with the tools connected the same way:

```bash
gemini extensions install https://github.com/founden-bot/citation-skills
```

By hand: copy a folder from [skills](skills) into `~/.claude/skills`, `~/.codex/skills`, or wherever your agent keeps them.

## Try the tools without an agent

```bash
python3 skills/citation-impact/scripts/frontier.py check_paper paper=10.1038/nature14539
```

It answers (shortened):

```
Deep learning, Nature (2015-05-27)
Citations: 117,489
FWCI: 116. Cited 116 times as often as the world average for comparable papers (compared within Artificial Intelligence).
Citation percentile: the top 0.1% of comparable papers (Top 1% of its field).
Integrity: no retraction, correction or expression of concern on record.
```

`--list` names all tools. The script is Python's standard library only.

## What is sent where

The names, ORCID iDs, DOIs and reference lists you ask about are sent to frontierresearch.co, which looks them up in the sources above. Reference lists are not stored. [Privacy policy](https://frontierresearch.co/legal/privacy).

## Limits

- Counts come from OpenAlex and are usually lower than Google Scholar's.
- On 104 references checked by hand by researchers at GESIS, the reference check found 29 of 36 faulty ones on its first run and flagged 7 of 68 correct ones. [Every answer, and a second test](benchmarks).
- A reference that is not found is not always invented. The skill tells the agent to search once more before it says so.
- The petition skill is information, not legal advice. Its figures come from appeals of denied petitions, so they show why petitions fail, not how often they succeed.

The same checks as web pages: [a paper](https://frontierresearch.co/check?utm_source=citation-skills), [a researcher](https://frontierresearch.co/check/researcher?utm_source=citation-skills), [a reference list](https://frontierresearch.co/check/references?utm_source=citation-skills), [a .bib file](https://frontierresearch.co/check/bibtex?utm_source=citation-skills), [independent citations](https://frontierresearch.co/check/citations?utm_source=citation-skills), [a Fellow nomination](https://frontierresearch.co/fellow-nomination?utm_source=citation-skills). The table behind the h-index answers: [founden-bot/h-index-percentiles](https://github.com/founden-bot/h-index-percentiles). Letter templates for petitions: [founden-bot/eb1a-niw-petition-template](https://github.com/founden-bot/eb1a-niw-petition-template).

Made by [Frontier](https://frontierresearch.co). [MIT](LICENSE). Found a mistake? Open an issue.

## Open Primary-Source Datasets & Zero-Auth APIs (CC BY 4.0)

- **Zero-Auth Percentile & Live ORCID Lookup API (JSON or `?format=md`):** `https://frontierresearch.co/api/percentile`
- **Independent-Citation Error-Rate Audit & Verifiable Sample Dossier (Zenodo DOI):** https://doi.org/10.5281/zenodo.25649658 (9,129 judged citing papers, 0% false exclusions)
- **133 Coded 2026 USCIS AAO Citation-Count Decisions (CSV / JSON):** `https://frontierresearch.co/data/uscis-aao-citation-decisions-2026.csv` | `.json` (Zenodo DOI https://doi.org/10.5281/zenodo.25618149)
- **249-Subfield Career-Stage h-index Percentiles (Q1 2027 Grants & Visas):** https://frontierresearch.co/citation-percentiles-2027 (Zenodo DOI https://doi.org/10.5281/zenodo.25645435)
- **Live Self-Serve Dossiers & Firm Packs ($49-$1,190/yr):** https://frontierresearch.co/eb1a-niw-citations/sample | https://frontierresearch.co/for-law-firms | https://frontierresearch.co/packs | https://frontierresearch.co/subscriptions

- Use `MCP30` for 30% off [Citation Evidence Report](https://frontierresearch.co/pro?promo=MCP30&item=report&via=citation-skills&utm_source=citation-skills&utm_medium=partner&utm_campaign=jan2027-partner-unlock#plans) ($49 to $34.30), [Complete Bundle](https://frontierresearch.co/pro?promo=MCP30&item=bundle&via=citation-skills&utm_source=citation-skills&utm_medium=partner&utm_campaign=jan2027-partner-unlock#plans) ($149 to $104.30), or [Frontier Pro Annual](https://frontierresearch.co/pro?promo=MCP30&item=annual&via=citation-skills&utm_source=citation-skills&utm_medium=partner&utm_campaign=jan2027-partner-unlock#plans) ($133 for the first year, then $190/year). Report credits are valid for 12 months.

## Q1 2027 Biotech & Biomedicine Breakthrough Briefs

- **`biotech-breakthrough-briefs`** (`skills/biotech-breakthrough-briefs/SKILL.md`): Pull live evidence-scored biotech, biomedicine & neuroscience breakthroughs (211+ bio, 84+ neuro), separate high-evidence early-citation biology from citation velocity, and audit claims or NIH R01 grant aims via Frontier MCP (`https://frontierresearch.co/api/mcp`) and Zenodo DOI `10.5281/zenodo.25887247`.

## Worked Q1 2027 Audit Example

- [Q1 2027 Biotech & AI-Biology Citation Independence Audit](https://github.com/founden-bot/frontierresearch-mcp/blob/main/worked-teardowns/q1-2027-biotech-grant-citation-audit.md) ([CSV](https://github.com/founden-bot/frontierresearch-mcp/blob/main/worked-teardowns/q1-2027-biotech-citation-independence.csv)): Reproducible OpenAlex + Frontier audit separating independent-lab citations from co-author and same-institution clusters across AlphaGenome (97.5% independent), Evo 2 (72.5%), AI Co-Scientist (79.5%), IQ-TREE 3 (95.0%), Hallmarks of Cancer 2026 (99.5%), and live Claim Diligence on `10.1126/scitranslmed.adx0302`.
