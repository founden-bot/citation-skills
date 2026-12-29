"""Reproduce the Frontier score-tie audit with Python 3.9+ and an index CSV.

Usage: python3 tied_papers.py frontier-index.csv --out results
No network, packages or credentials. Analysis code released under MIT.
"""
import argparse
import csv
from collections import defaultdict
from datetime import date
from itertools import combinations
from pathlib import Path


def load_index(file, start, end):
    papers, seen = [], set()
    with Path(file).open(encoding="utf-8-sig", newline="") as src:
        for record in csv.DictReader(src):
            when = date.fromisoformat(record["published_date"])
            if not start <= when <= end:
                continue
            doi = record["doi"].strip().lower()
            if not doi.startswith("https://doi.org/10.") or doi in seen:
                raise ValueError(f"Expected one row per DOI, found {doi!r}")
            seen.add(doi)
            field = record["field"].strip()
            if not field.isalpha():
                raise ValueError("Invalid field")
            values = [int(record[k]) for k in ("frontier_score", "evidence", "novelty", "impact")]
            if not all(0 <= n <= 100 for n in values):
                raise ValueError(f"Score outside 0-100 for {doi}")
            papers.append((field, *values, when.isoformat(), doi))
    return papers


def compare(papers):
    # Members of each group share field and integer overall score.
    groups = defaultdict(list)
    for field, score, ev, nov, impact, when, doi in papers:
        groups[(field, score)].append((doi, when, ev, nov, impact))
    for (field, score), items in sorted(groups.items()):
        for a, b in combinations(sorted(items), 2):
            ev_delta, nov_delta = a[2] - b[2], a[3] - b[3]
            if not ev_delta or not nov_delta:
                order = "one_or_both_tied"
            elif (ev_delta > 0) != (nov_delta > 0):
                order = "opposite"
            else:
                order = "same"
            yield (field, score, *a, *b, order, int(a[1][:7] == b[1][:7]),
                   int(order == "opposite" and min(abs(ev_delta), abs(nov_delta)) >= 5))


def write_csv(path, header, rows):
    with path.open("w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file, lineterminator="\n")
        writer.writerow(header)
        writer.writerows(rows)


def run(file, out, start, end):
    if start > end:
        raise ValueError("Start must precede or equal end")
    papers = load_index(file, start, end)
    if not papers:
        raise ValueError("No papers in this range")
    pairs = list(compare(papers))
    out.mkdir(exist_ok=True, parents=True)
    labels = ["doi", "published", "evidence", "novelty", "impact"]
    write_csv(out / "pairs.csv", ["field", "score"] +
              [k + "_" + suffix for suffix in ("a", "b") for k in labels] +
              ["order", "same_month", "opposite_5pt"], pairs)
    results = []
    for field in sorted(set(p[0] for p in papers)) + ["all"]:
        subset = [p for p in papers if field == "all" or p[0] == field]
        matches = [p for p in pairs if field == "all" or p[0] == field]
        disagree = [p for p in matches if p[-3] == "opposite"]
        unique = lambda group: len({doi for p in group for doi in (p[2], p[7])})
        results.append([field, len(subset), unique(matches), unique(disagree),
                        len(matches), len(disagree), sum(p[-3] == "same" for p in matches),
                        sum(p[-3] == "one_or_both_tied" for p in matches),
                        sum(p[-2] for p in matches), sum(p[-2] for p in disagree),
                        sum(p[-1] for p in matches)])
    write_csv(out / "fields.csv", ["field", "papers", "papers_in_pairs", "papers_in_opposite_pairs",
              "pairs", "opposite", "same", "one_or_both_tied", "same_month_pairs",
              "same_month_opposite", "opposite_5pt"], results)
    print(f"{start} to {end}: {len(papers)} papers, {len(pairs)} tied pairs, {results[-1][5]} opposite")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("index", type=Path)
    parser.add_argument("--out", type=Path, default=Path("results"))
    parser.add_argument("--start", type=date.fromisoformat, default=date(2026, 10, 1))
    parser.add_argument("--end", type=date.fromisoformat, default=date(2026, 12, 28))
    args = parser.parse_args()
    run(args.index, args.out, args.start, args.end)
