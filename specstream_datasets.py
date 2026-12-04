#!/usr/bin/env python3
"""Search SpecStream's ready lists and read the dataset catalog. Standard library only.

  python3 specstream_datasets.py search "starbucks"                 # lists that match, with rows and price
  python3 specstream_datasets.py search "eu tenders" --limit 10 --csv out.csv
  python3 specstream_datasets.py families [--section "Government money"]
  python3 specstream_datasets.py preview /data/tenders              # the page's Markdown twin (first rows)

The list search (https://api.specstream.ai/v1/data/lists/search) needs no key and costs nothing.
"""
from __future__ import annotations

import argparse
import csv
import json
import sys
import urllib.parse
import urllib.request
from pathlib import Path

API = "https://api.specstream.ai/v1/data/lists/search"
SITE = "https://specstream.ai"
UA = "specstream-datasets-cli/1.0 (+https://github.com/Specstreamai/open-b2b-datasets-directory)"
CATALOG = Path(__file__).with_name("catalog.json")


def get(url: str) -> bytes:
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "application/json, text/markdown"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.read()


def search(query: str, limit: int) -> list[dict]:
    out, cursor = [], None
    while len(out) < limit:
        params = {"q": query, "limit": str(min(10, limit - len(out)))}
        if cursor:
            params["cursor"] = cursor
        data = json.loads(get(f"{API}?{urllib.parse.urlencode(params)}"))
        out += data.get("lists", [])
        cursor = data.get("next_cursor")
        if not cursor:
            break
    return out[:limit]


def cmd_search(a: argparse.Namespace) -> None:
    rows = search(a.query, a.limit)
    if not rows:
        print("No ready list matches. Describe the list at https://specstream.ai and SpecStream builds it.")
        return
    for r in rows:
        price = f"${r['price_usd']:,.2f}" if r.get("price_usd") is not None else ""
        print(f"{r['rows']:>9,} rows  {price:>10}  {r['title']}\n{'':>22}{SITE}{r['page']}")
    if a.csv:
        with open(a.csv, "w", newline="") as fh:
            w = csv.writer(fh)
            w.writerow(["title", "family", "rows", "price_usd", "url"])
            for r in rows:
                w.writerow([r["title"], r.get("family"), r["rows"], r.get("price_usd"), SITE + r["page"]])
        print(f"\nWrote {len(rows)} lists to {a.csv}")


def cmd_families(a: argparse.Namespace) -> None:
    fams = json.loads(CATALOG.read_text())["families"]
    for f in fams:
        if a.section and f["section"].lower() != a.section.lower():
            continue
        lists = f"{f['lists']:,} lists" if f["lists"] else ""
        print(f"{f['name']:<48} {lists:>14}  {f['url']}")


def cmd_preview(a: argparse.Namespace) -> None:
    path = a.page if a.page.startswith("/") else "/" + a.page
    sys.stdout.write(get(f"{SITE}{path.rstrip('/')}.md").decode("utf-8", "replace"))


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("search", help="search every ready list in plain words")
    s.add_argument("query")
    s.add_argument("--limit", type=int, default=10)
    s.add_argument("--csv", help="also write the matches to this CSV file")
    s.set_defaults(fn=cmd_search)
    f = sub.add_parser("families", help="print the dataset families in catalog.json")
    f.add_argument("--section")
    f.set_defaults(fn=cmd_families)
    v = sub.add_parser("preview", help="print a data page's Markdown twin")
    v.add_argument("page", help="a page path such as /data/tenders")
    v.set_defaults(fn=cmd_preview)
    a = p.parse_args()
    a.fn(a)


if __name__ == "__main__":
    main()
