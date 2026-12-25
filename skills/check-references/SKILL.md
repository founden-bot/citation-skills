---
name: check-references
description: Checks that every reference in a list or a .bib file exists and is right. Finds references a language model invented, wrong authors, titles, years, journals and DOIs, retracted or corrected papers, and preprints that have since been published. Use before a manuscript, a conference paper, thesis, grant proposal, report or literature review goes out, whenever you wrote or suggested citations yourself, and when someone asks whether a reference is real or retracted.
license: MIT
---

# Check references

Language models write references that look right and do not exist. Check every list you produced, and every list you are given to edit.

If the `frontier` MCP server is connected, call `check_references` directly. Otherwise use the script beside this file. It needs no key.

```bash
python3 scripts/frontier.py check_references references=@refs.txt
python3 scripts/frontier.py check_retraction paper=10.1016/S0140-6736(97)11096-0
```

`refs.txt` holds the reference list in any style, BibTeX or RIS, one reference after the other. One call takes up to 50 references and 10 to 40 seconds. Split a longer list, and say how many you checked in all.

Each reference is looked up in OpenAlex, Crossref (which carries the Retraction Watch database), Europe PMC, DataCite and Open Library.

## What to do with each answer

- **Not found.** No index holds it. Invented references look like this, and so do a few real ones: old books, theses, reports, papers in small journals. Search the exact title on the web once. If it is still missing, tell the person it could not be found, and never swap in a similar paper without saying so.
- **Details differ.** Correct them from the record, and list what you changed.
- **Retracted.** Tell the person first, before anything else. A retracted paper may be cited only as a retracted paper, with the notice.
- **Published since.** Offer the journal version in place of the preprint. Check that the passage relied on is still in it.
- **In order.** The reference exists and its details agree. That does not mean it supports the sentence it stands behind. For that, read the paper.

## A .bib file

Pass the file as it is (`references=@refs.bib`, 50 entries a call) and correct the entries in place:

- Keep every citation key. The `\cite` commands in the paper point at them.
- Change only the fields the record contradicts, and leave the author's own notes, macros and capital braces alone.
- Never fill an entry that was not found with a similar paper. Leave it, and say so.
- Conferences print two editions of the same paper with different page numbers (the organiser's and the publisher's). Different pages alone are not an error.
- An author arXiv's list does not name can still stand on the paper's first page. Open the paper before you call a name wrong.

Several conferences turn a paper away over references that do not exist, so run this before the deadline and not after it.

As a web page, with nothing to install: [frontierresearch.co/check/bibtex](https://frontierresearch.co/check/bibtex?utm_source=citation-skills) checks up to 100 entries free, and returns a corrected .bib of up to 500 entries for $9.

## Reporting

Start with the count: how many were checked, how many are in order, how many need a decision. Then the ones that need one, each with the reason and the link. Do not list the ones in order unless asked.

When you add references to a text yourself, take each from a source you have opened in this session, and run this check before you hand the text over.

The same check with the results on a page is free at [frontierresearch.co/check/references](https://frontierresearch.co/check/references?utm_source=citation-skills).

For checking in-text citations against the reference list locally in the browser (uncited references, citations missing from the list, and year mismatches, without uploading the manuscript body): [frontierresearch.co/check/in-text-citations](https://frontierresearch.co/check/in-text-citations?utm_source=citation-skills).

For correcting a reference list from scholarly records and formatting it in APA 7, Harvard, Vancouver, AMA, IEEE, MLA 9 or one of 10,000+ journal styles (Word, RIS and BibTeX export; 30 free, up to 500 for $9): [frontierresearch.co/format-references](https://frontierresearch.co/format-references?utm_source=citation-skills).
