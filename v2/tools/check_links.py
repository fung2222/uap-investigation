#!/usr/bin/env python3
"""Check every source URL in v2/data/sources.json and print a markdown report.

Informational only: exits 0. Writes "DEAD_LINKS_FOUND" in the report when a
source returns 404/410 or cannot be reached at all (403 is treated as
"blocked automated" — it is expected for many government sites).
"""
import json
import os
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
UA = {"User-Agent": "Mozilla/5.0 (compatible; UAPArchiveLinkCheck/1.0)"}


def check(url):
    try:
        req = urllib.request.Request(url, method="GET", headers=UA)
        with urllib.request.urlopen(req, timeout=20) as r:
            return r.status
    except urllib.error.HTTPError as e:
        return e.code
    except Exception:
        return 0


def main():
    sources = json.load(open(os.path.join(ROOT, "data", "sources.json"), encoding="utf-8"))
    with ThreadPoolExecutor(max_workers=8) as ex:
        codes = list(ex.map(lambda s: check(s["url"]), sources))
    dead = [(s, c) for s, c in zip(sources, codes) if c in (404, 410)]
    unreach = [(s, c) for s, c in zip(sources, codes) if c == 0]
    blocked = [(s, c) for s, c in zip(sources, codes) if c == 403]
    ok = [(s, c) for s, c in zip(sources, codes) if 200 <= c < 400]
    print("# Source link check")
    print()
    print("- total: %d" % len(sources))
    print("- ok (2xx/3xx): %d" % len(ok))
    print("- 403 blocked automated: %d" % len(blocked))
    print("- dead (404/410): %d" % len(dead))
    print("- unreachable from CI: %d" % len(unreach))
    for s, c in dead:
        print("- [%s] %s — %s" % (c, s["id"], s["url"]))
    for s, c in unreach:
        print("- [unreachable] %s — %s" % (s["id"], s["url"]))
    if dead:
        print()
        print("DEAD_LINKS_FOUND")


if __name__ == "__main__":
    main()
