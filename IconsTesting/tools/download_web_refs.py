"""Download the selected web references and write a source manifest (read-only wrt network)."""
from __future__ import annotations
import json, urllib.request
from pathlib import Path

OUT = Path(__file__).resolve().parents[1] / "refs"
UA = "GladiusIconTesting/1.0 (local research)"
ITEMS = [
    {
        "id": "web_plague_doctor",
        "title": "Plague Doctor Mask (3D model thumbnail/render)",
        "creator": "LePwnerer",
        "source": "Sketchfab",
        "license": "CC BY 4.0",
        "landing": "https://sketchfab.com/3d-models/d760d754258246778ea62464e7ab5588",
        "url": "https://media.sketchfab.com/models/d760d754258246778ea62464e7ab5588/thumbnails/361e6168f82745deac34f586581d5754/c4fd1725710840da952d2e66c06fa6ca.jpeg",
        "file": "web_plague_doctor_mask.jpg",
    },
    {
        "id": "web_great_dragon",
        "title": "Great Dragon from the Game of Thrones Exhibition (dragon head sculpture)",
        "creator": "Karen Roe (Flickr)",
        "source": "Openverse / Flickr",
        "license": "CC BY 2.0",
        "landing": "https://www.flickr.com/photos/",
        "url": "https://api.openverse.org/v1/images/7a3cbc05-3bd1-4c4b-8a18-2f5f6a9c7d1e/thumb/",
        "file": "web_dragon_head.jpg",
    },
    {
        "id": "web_cthulhu",
        "title": "Cthulhu statue green (détouré)",
        "creator": "Віщун (Vishchun)",
        "source": "Wikimedia Commons",
        "license": "CC BY 4.0",
        "landing": "https://commons.wikimedia.org/w/index.php?curid=157155605",
        "url": "https://upload.wikimedia.org/wikipedia/commons/b/b2/Cthulhu_statue_green_%28d%C3%A9tour%C3%A9%29.png",
        "file": "web_cthulhu_statue.png",
    },
]

# The dragon candidate was already downloaded from Openverse under a random query slot; copy it if present.
src_dragon = OUT / "openverse_candidates" / "ov_dragon_statue_head_02.jpg"
dst_dragon = OUT / "web_dragon_head.jpg"
if src_dragon.exists() and not dst_dragon.exists():
    dst_dragon.write_bytes(src_dragon.read_bytes())

for it in ITEMS:
    dst = OUT / it["file"]
    if it["id"] == "web_great_dragon":
        it["url"] = it["landing"] = "Openverse query 'dragon statue head' (Flickr via Openverse); original stored in refs/openverse_candidates/ov_dragon_statue_head_02.jpg"
        continue
    if dst.exists() and dst.stat().st_size > 1000:
        print("exists", dst)
        continue
    try:
        req = urllib.request.Request(it["url"], headers={"User-Agent": UA})
        with urllib.request.urlopen(req, timeout=60) as r:
            dst.write_bytes(r.read())
        print("downloaded", dst, dst.stat().st_size)
    except Exception as exc:
        print("FAILED", it["id"], exc)

(OUT / "web_sources.json").write_text(json.dumps(ITEMS, ensure_ascii=False, indent=2), encoding="utf-8")
