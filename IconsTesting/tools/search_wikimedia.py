"""Search Wikimedia Commons for reference images, report license metadata, download thumbs.
Usage: python search_wikimedia.py OUTDIR "query one" "query two" ...
"""
from __future__ import annotations
import json, sys, time, urllib.parse, urllib.request
from pathlib import Path

UA = "GladiusIconTesting/1.0 (local research; contact: none)"
API = "https://commons.wikimedia.org/w/api.php"


def get(url: str) -> bytes:
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.read()


def search(query: str, limit: int = 8):
    params = {
        "action": "query", "format": "json", "generator": "search",
        "gsrsearch": f"filetype:bitmap {query}", "gsrnamespace": "6", "gsrlimit": str(limit),
        "prop": "imageinfo", "iiprop": "url|size|mime|extmetadata",
        "iiurlwidth": "480",
    }
    data = json.loads(get(API + "?" + urllib.parse.urlencode(params)).decode("utf-8"))
    pages = list((data.get("query") or {}).get("pages", {}).values())
    pages.sort(key=lambda p: p.get("index", 99))
    out = []
    for p in pages:
        ii = (p.get("imageinfo") or [{}])[0]
        em = ii.get("extmetadata") or {}
        lic = em.get("LicenseShortName", {}).get("value", "?")
        artist = em.get("Artist", {}).get("value", "?")
        out.append({
            "title": p.get("title"), "pageid": p.get("pageid"),
            "w": ii.get("width"), "h": ii.get("height"),
            "thumb": ii.get("thumburl"), "url": ii.get("url"),
            "descurl": ii.get("descriptionurl"), "license": lic, "artist": artist,
        })
    return out


def main():
    outdir = Path(sys.argv[1]); outdir.mkdir(parents=True, exist_ok=True)
    queries = sys.argv[2:]
    meta_path = outdir / "candidates.json"
    existing = json.loads(meta_path.read_text(encoding="utf-8")) if meta_path.exists() else []
    seen = {m["title"] for m in existing}
    for q in queries:
        try:
            results = search(q)
        except Exception as exc:
            print("ERR", q, exc); continue
        print(f"\n## {q}")
        for i, r in enumerate(results):
            print(f"  [{r['license']}] {r['w']}x{r['h']} {r['title']} | {r['artist'][:60]}")
        for i, r in enumerate(results):
            if r["title"] in seen or not r["thumb"]:
                continue
            slug = "".join(c if c.isalnum() else "_" for c in q)[:28]
            fn = f"{slug}_{i:02d}.jpg"
            try:
                blob = get(r["thumb"])
                (outdir / fn).write_bytes(blob)
                r["thumb_file"] = fn
                r["query"] = q
                existing.append(r); seen.add(r["title"])
                time.sleep(0.3)
            except Exception as exc:
                print("  dl fail", fn, exc)
        time.sleep(0.5)
    meta_path.write_text(json.dumps(existing, ensure_ascii=False, indent=2), encoding="utf-8")
    print("total candidates", len(existing))


if __name__ == "__main__":
    main()
