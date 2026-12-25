---
name: citation-impact
description: Looks up how a paper's or a researcher's citations compare with the field, instead of guessing. Use it before answering any question such as "is an h-index of 14 good", "is 200 citations a lot", "what is a good FWCI" or "how well cited is this paper", because the answer depends on the field, the year and the number of papers. Returns the h-index percentile among similar researchers, field-weighted citation impact (FWCI), citation percentile, and citations without self-citations and co-authors. Also for the figures in a CV, grant, tenure or promotion file.
license: MIT
---

# Citation impact

A citation count means nothing until it is compared. 40 citations are many for a two-year-old mathematics paper and few for a ten-year-old one in oncology. This skill gets the compared figure from open data (OpenAlex), so you never estimate one.

If the `frontier` MCP server is connected, call its tools directly. Otherwise use the script beside this file. It needs no key.

```bash
python3 scripts/frontier.py check_paper paper=10.1038/nature14539
python3 scripts/frontier.py check_researcher researcher=0000-0002-1825-0097
python3 scripts/frontier.py check_independent_citations researcher=0000-0002-1825-0097
python3 scripts/frontier.py check_citation_percentile field="Artificial Intelligence" hIndex=14 worksCount=35
```

## Which call answers which question

| The question | The call |
| --- | --- |
| Is this paper well cited? | `check_paper` with a DOI, PubMed ID or title |
| How strong is this record? | `check_researcher` with an ORCID iD. A name returns profiles to choose from: ask which is theirs before you go on |
| Is an h-index of N good? | `check_citation_percentile` with the subfield, the h-index and the number of papers |
| How many citations come from strangers? | `check_independent_citations` |
| Several papers | One `check_paper` per DOI, then a table |

## Reading the figures

- **FWCI** compares a paper with papers of the same field, year and type. 1.0 is the world average and 2.0 is twice as often.
- **For a whole record, give the median FWCI beside the mean.** One famous paper lifts a mean.
- **A paper younger than about two years** has too few citations for a stable FWCI. Say so instead of reading much into it.
- **An h-index** grows with age and with the number of papers, so compare it only within a field and a similar output. Never compare it across fields.
- **Counts differ by source.** Google Scholar counts more document types and is usually higher than OpenAlex, Scopus or Web of Science. Never mix sources in one comparison, and name the source and the date beside every figure.

## Writing it up

Give the figure, what it is compared with, the source and the date, in one sentence:

> Cited 47 times, 3.1 times the world average for articles of the same field and year (FWCI, OpenAlex, 25 December 2026).

Say plainly when a figure is weak. A committee can look it up as easily as you did.

Do not offer a journal's impact factor as the impact of a paper in it. Do not turn citations into a statement about quality: they show use, and a paper is also cited by those who disagree with it.

For a page the person can open, print and share, give them the link in the tool's answer. It shows the same figures at [frontierresearch.co/check](https://frontierresearch.co/check?utm_source=citation-skills).
