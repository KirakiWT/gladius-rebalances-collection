"""Find/download specific Openverse references. Usage: python fetch_openverse_choice.py OUTDIR query [index]"""
from __future__ import annotations
import json, sys, urllib.parse, urllib.request
from pathlib import Path

UA = "GladiusIconTesting/1.0 (local research)"


def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=60) as r:
        return r.read()


outdir = Path(sys.argv[1]); outdir.mkdir(parents=True, exist_ok=True)
for spec in sys.argv[2:]:
    q = spec
    params = {"q": q, "license": "cc0,by,by-sa,pdm", "page_size": "8", "mature": "false"}
    data = json.loads(get("https://api.openverse.org/v1/images/?" + urllib.parse.urlencode(params)).decode())
    print("\n##", q)
    for i, r in enumerate(data.get("results", [])):
        print(i, "[", r.get("license"), r.get("license_version"), "]", f"{r.get('width')}x{r.get('height')}", "|", r.get("title"), "|", r.get("creator"), "|", r.get("source"), "|", r.get("foreign_landing_url"))
        print("   url:", r.get("url"))
        print("   thumb:", r.get("thumbnail"))
