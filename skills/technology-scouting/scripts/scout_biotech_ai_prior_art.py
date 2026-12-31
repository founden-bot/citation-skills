#!/usr/bin/env python3
"""
Screen live scored scientific breakthroughs from the Frontier Index API
for R&D scouting, biotech/AI diligence, and patent/NPL prior-art review.

Zero third-party dependencies (Python 3.9+ stdlib only).
Docs & full interactive shortlists: https://frontierresearch.co/technology-scouting
"""
import argparse
import json
import urllib.parse
import urllib.request


API = "https://frontierresearch.co/api/frontier/breakthroughs"


def fetch_breakthroughs(field: str | None, query: str | None, sort: str, limit: int):
    params = {"sort": sort, "limit": str(limit)}
    if field and field != "all":
        params["field"] = field
    if query:
        params["q"] = query
    url = f"{API}?{urllib.parse.urlencode(params)}"
    req = urllib.request.Request(url, headers={"User-Agent": "frontier-breakthroughs-cli/1.0"})
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.loads(resp.read().decode("utf-8"))


def main():
    p = argparse.ArgumentParser(description="Screen scored scientific breakthroughs from Frontier")
    p.add_argument("--field", default="bio", help="ai|bio|neuro|physics|quantum|materials|climate|space|math|all")
    p.add_argument("--q", default=None, help="Free-text topic filter (e.g. antibody, protein, transformer)")
    p.add_argument("--sort", default="score", choices=["score", "newest"])
    p.add_argument("--min-evidence", type=int, default=0, help="Minimum Evidence pillar score (0-100)")
    p.add_argument("--limit", type=int, default=20)
    args = p.parse_args()

    payload = fetch_breakthroughs(args.field, args.q, args.sort, args.limit)
    rows = [r for r in payload.get("data", []) if (r.get("evidence") or 0) >= args.min_evidence]
    print(f"Frontier Index ({payload.get('meta', {}).get('dateModified', '')[:10]}): {len(rows)} matching breakthroughs")
    for r in rows:
        doi = (r.get("doi") or "").replace("https://doi.org/", "")
        print(f"  [{r.get('frontierScore'):>2}/100 | E:{r.get('evidence')} I:{r.get('impact')} N:{r.get('novelty')}] "
              f"{r.get('publishedDate')} | {r.get('title')}")
        print(f"     Venue: {r.get('journal') or 'Preprint'} | DOI: {doi or 'n/a'}")
        print(f"     Scorecard: {r.get('url')}")
        if doi:
            print(f"     Replication & prior-art audit: https://frontierresearch.co/diligence/claim-check?q={urllib.parse.quote(doi)}")


if __name__ == "__main__":
    main()
