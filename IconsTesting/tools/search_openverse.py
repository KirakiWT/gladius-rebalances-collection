"""Search Openverse for CC-licensed reference images.
Usage: python search_openverse.py OUTDIR "query one" "query two" ...
"""
from __future__ import annotations
import json, sys, time, urllib.parse, urllib.request
from pathlib import Path

UA = "GladiusIconTesting/1.0 (local research)"
API = "https://api.openverse.org/v1/images/"


def get(url: str) -> bytes:
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=40) as r:
        return r.read()


def main():
    outdir = Path(sys.argv[1]); outdir.mkdir(parents=True, exist_ok=True)
    queries = sys.argv[2:]
    meta_path = outdir / "candidates.json"
    existing = json.loads(meta_path.read_text(encoding="utf-8")) if meta_path.exists() else []
    seen = {m.get("title") for m in existing}
    for q in queries:
        params = {"q": q, "license": "cc0,by,by-sa,pdm", "page_size": "12", "mature": "false"}
        try:
            data = json.loads(get(API + "?" + urllib.parse.urlencode(params)).decode("utf-8"))
        except Exception as exc:
            print("ERR", q, exc); continue
        results = data.get("results", [])
        print(f"\n## {q} ({data.get('result_count')})")
        for i, r in enumerate(results):
            print(f"  [{r.get('license')}{r.get('license_version') or ''}] {r.get('width')}x{r.get('height')} {r.get('title','')[:70]} | {r.get('creator','')[:30]} | {r.get('source')}")
        for i, r in enumerate(results):
            title = r.get("title") or r.get("id")
            if title in seen or not r.get("thumbnail"):
                continue
            slug = "".join(c if c.isalnum() else "_" for c in q)[:26]
            fn = f"ov_{slug}_{i:02d}.jpg"
            try:
                # prefer the original small enough or thumbnail
                url = r.get("thumbnail")
                (outdir / fn).write_bytes(get(url))
                r["thumb_file"] = fn; r["title"] = title; r["query"] = q
                existing.append(r); seen.add(title)
                time.sleep(0.2)
            except Exception as exc:
                print("  dl fail", fn, exc)
        time.sleep(0.4)
    meta_path.write_text(json.dumps(existing, ensure_ascii=False, indent=2), encoding="utf-8")
    print("total candidates", len(existing))


if __name__ == "__main__":
    main()
