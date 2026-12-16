"""Static audit of final 160x160 RGBA icon masters."""
from __future__ import annotations
import json
from pathlib import Path
import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
out = {}
for group, folder in [("primary", ROOT / "final" / "Icons160"), ("alternates", ROOT / "final" / "Alternates" / "Icons160")]:
    out[group] = {}
    for p in sorted(folder.glob("*.png")):
        im = Image.open(p)
        arr = np.asarray(im.convert("RGBA"))
        rgb = arr[:, :, :3]
        a = arr[:, :, 3]
        rec = {
            "size": [im.width, im.height],
            "mode": im.mode,
            "rgb_is_pure_white": bool((rgb == 255).all()),
            "alpha_min": int(a.min()), "alpha_max": int(a.max()),
            "alpha_coverage": round(float((a > 127).mean()), 4),
            "transparent_fraction": round(float((a == 0).mean()), 4),
            "has_semtransparent_edges": bool(((a > 0) & (a < 255)).any()),
            "corners_alpha": [int(a[0, 0]), int(a[0, -1]), int(a[-1, 0]), int(a[-1, -1])],
        }
        ok = (im.size == (160, 160) and im.mode == "RGBA" and rec["rgb_is_pure_white"] and rec["alpha_min"] == 0 and rec["alpha_max"] == 255 and 0.15 < rec["alpha_coverage"] < 0.8)
        rec["pass"] = bool(ok)
        out[group][p.name] = rec
(ROOT / "final" / "audit.json").write_text(json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8")
for g in out:
    print(g, sum(1 for v in out[g].values() if v["pass"]), "/", len(out[g]), "pass")
    for k, v in out[g].items():
        print(" ", k, "pass" if v["pass"] else "FAIL", v["size"], "cov", v["alpha_coverage"], "edges", v["has_semtransparent_edges"])
