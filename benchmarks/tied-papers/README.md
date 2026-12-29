# When the same research score leads to different reading choices

**In 369 of 839 pairs of papers tied on overall score, one paper scored higher on evidence and the other on novelty.** That is 44.0% of the same-field, same-score pairs in this sample. A team looking for a new approach might start with a different paper than a team checking the evidence behind a grant claim.

For example, two physics papers on graphene scored 70 out of 100. The paper on [plasmons in single and double layers](https://doi.org/10.1103/1cdm-9rx7) scored 83 on evidence and 70 on novelty. The [Wigner crystal paper](https://doi.org/10.1103/qg7j-1z28) scored 88 and 65. For a question about bilayer plasmons the first study is the closer match. Before using either study, check the measurement or model and its assumptions in the primary paper.

## How to reproduce the result

Download `frontier-index.csv` from [Frontier Index, 28 December 2026](https://doi.org/10.5281/zenodo.25733775). The source file has 624 papers and SHA-256 `600ba4ce365ad97b6dec18ba5522aac65a6b9603dc768085a56da8d9da46ed47`. Run with Python 3.9 or later, standard library only.

```sh
python3 tied_papers.py frontier-index.csv --out results
```

The default sample is the 414 papers in ten fields with publication dates from 1 October through 28 December 2026, inclusive. For other periods pass `--start YYYY-MM-DD --end YYYY-MM-DD`. Each DOI occurs once. The date is the publication date in the source file. The online weekly brief uses the date a paper entered the index.

1. Within each field, group papers with identical overall integer Frontier Scores. Use the published scores as given. Overall scores combine evidence, impact and novelty and include an age adjustment. See the [score definitions](https://frontierresearch.co/methodology).
2. Enumerate each unordered pair of distinct papers in a group once. For a group of n papers this gives n × (n − 1) / 2 pairs. A paper can occur in multiple pairs.
3. For each pair compare evidence and novelty separately. Classify it as opposite when A has higher evidence and B higher novelty or vice versa, same when A or B leads on both, or tied when either component is equal. The denominator includes all three classes.
4. Check sensitivity to publication month and gap size. Retain the same broad fields and score ties throughout.

## What the outputs contain

- `pairs.csv` gives both DOI links, publication dates and three component scores, with A and B assigned in alphabetical DOI order. Of 839 pairs, 369 had opposite orderings, 282 agreed and 188 had a tie in at least one component. The binary flags `same_month` and `opposite_5pt` mark the two sensitivity checks.
- `fields.csv` gives counts by field and in total. Of 414 papers, 359 took part in at least one pair, 249 in at least one opposite pair. Each paper counts once in each applicable column.
- Restricting comparisons to the same calendar month left 135 opposite orderings in 316 pairs (42.7%). Requiring a difference of at least five points on **each** component gave 127 opposite orderings across the original 839 pairs (15.1%). Five points is a descriptive cutoff, with no claim of statistical significance.

## How to use this for technology scouting or a grant review

First define the use case and remove irrelevant studies. For papers that address it, identify the most relevant result, the specific assumption behind it and the test needed before relying on it. Use [the physics field example](https://frontierresearch.co/teams/briefing/physics?utm_source=citation-skills&utm_medium=research&utm_campaign=tied_papers) to inspect sources, or [the grant report](https://frontierresearch.co/grant-impact?utm_source=citation-skills&utm_medium=research&utm_campaign=tied_papers) for the separate question of who cited a researcher's work.

The groups are broad. Two studies in the same field can ask different questions. Many pairs share papers, and biomedicine contributes 483 of the 839 pairs. Conditioning on equal composite scores can itself create tradeoffs among the components. These counts describe the selected index. They cannot establish a relationship across all science or predict research quality, reproducibility or funding outcomes.

Frontier, December 2026. Data and derived tables under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Python code under the MIT license. The program runs offline and reads no private project information.
