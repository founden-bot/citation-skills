# How often are the reference checks right?

The [check-references](../skills/check-references/SKILL.md) skill and the pages it uses ([reference checker](https://frontierresearch.co/check/references), [BibTeX checker](https://frontierresearch.co/check/bibtex)) were run on two public test sets on 25 December 2026. We make the checker, so the answers are here one by one for anyone who wants to count again.

## 104 references checked by hand (GESIS)

Data: Badalova and Mayr, [Manual Reference Verification Dataset](https://doi.org/10.5281/zenodo.24762550) 1.3.0, CC BY 4.0. 36 references are faulty, 68 are correct. The other tools' answers are the ones in that data set.

| Tool | Faulty ones found, of 36 | Correct ones flagged, of 68 |
| --- | --- | --- |
| RefChecker | 34 | 34 |
| CheckIfExist | 31 | 34 |
| Hallucinator | 30 | 27 |
| Frontier, first run | 29 | 7 |
| Hallucinated Reference Finder | 27 | 50 |
| HalluCiteChecker | 18 | 20 |
| bibCheck | 15 | 17 |

After we had read our mistakes and corrected their causes, the same list gave 34 and 0. That is no longer a blind result.

Answers: [gesis-104-with-frontier.csv](gesis-104-with-frontier.csv)

## HALLMARK, two random samples of 100 (test_public, v1.2.5)

Data: [HALLMARK](https://github.com/rpatrik96/hallmark), MIT, `test_public.jsonl` with sha256 `40bbd388e362e68e2b72d092adaa5ac3cbe20c7d838abbde29dc0c4288ea79c8`.

| Sample | Hallucinated ones flagged | Valid ones flagged |
| --- | --- | --- |
| First, before the corrections | 49 of 63 | 0 of 37 |
| Second, after them, entries not seen before | 50 of 54 | 0 of 46 |

Flagged means: not found, a detail that differs from the record, or another venue on record. HALLMARK's shared pre-screening was not used.

Answers: [hallmark-samples-frontier.csv](hallmark-samples-frontier.csv)
