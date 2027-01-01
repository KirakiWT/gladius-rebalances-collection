"""Audit final ArtistTesting icons against the shipped Gladius format.

Checks 160x160 RGBA PNG (pure white RGB + antialiased alpha) and DXT5 DDS
header/mip-chain parity with vanilla icons, then writes out/audit.json.
"""
from __future__ import annotations

import json
import struct
import subprocess
import tempfile
from pathlib import Path

import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "out"
FINAL = ["RangerHero", "PathfinderEyeRune"]


def audit_one(name: str) -> dict:
    png = OUT / f"{name}.png"
    dds = OUT / f"{name}.dds"
    im = Image.open(png)
    a = np.array(im.convert("RGBA"))
    alpha = a[..., 3]
    rgb = a[..., :3]
    nonzero = alpha > 0
    rgb_unique = np.unique(rgb[nonzero].reshape(-1, 3), axis=0)
    res = {
        "name": name,
        "png": {
            "size": list(im.size),
            "mode": im.mode,
            "alpha_min": int(alpha.min()),
            "alpha_max": int(alpha.max()),
            "coverage_alpha_gt_127": round(float((alpha > 127).mean()), 4),
            "antialiased_pixels": int(((alpha > 0) & (alpha < 255)).sum()),
            "rgb_where_alpha_gt_0": rgb_unique.tolist()[:3],
            "rgb_is_pure_white": bool(len(rgb_unique) == 1 and tuple(rgb_unique[0]) == (255, 255, 255)),
        },
        "dds": {"bytes": dds.stat().st_size},
    }
    b = dds.read_bytes()
    sig, size, flags, h, w, pitch, depth, mips = struct.unpack_from("<4s7I", b, 0)
    fourcc = struct.unpack_from("<4s", b, 84)[0].decode("ascii")
    res["dds"].update(
        {
            "signature": sig.decode("ascii"),
            "header_size": size,
            "flags": hex(flags),
            "width": w,
            "height": h,
            "pitch": pitch,
            "mipmaps": mips,
            "fourcc": fourcc,
        }
    )
    # decode DDS back through ImageMagick and compare alpha planes
    with tempfile.TemporaryDirectory() as td:
        dec = Path(td) / "dec.png"
        r = subprocess.run(["magick", str(dds), f"PNG32:{dec}"], capture_output=True, text=True)
        if r.returncode == 0 and dec.exists():
            da = np.array(Image.open(dec).convert("RGBA"))[..., 3].astype(int)
            diff = np.abs(da - alpha.astype(int))
            res["dds"]["roundtrip_alpha_mean_abs_diff"] = round(float(diff.mean()), 3)
            res["dds"]["roundtrip_alpha_max_abs_diff"] = int(diff.max())
        else:
            res["dds"]["roundtrip_error"] = r.stderr.strip()
    res["pass"] = bool(
        res["png"]["size"] == [160, 160]
        and res["png"]["rgb_is_pure_white"]
        and res["png"]["alpha_min"] == 0
        and res["png"]["alpha_max"] == 255
        and res["dds"]["signature"] == "DDS "
        and res["dds"]["header_size"] == 124
        and res["dds"]["width"] == 160
        and res["dds"]["height"] == 160
        and res["dds"]["mipmaps"] == 8
        and res["dds"]["fourcc"] == "DXT5"
        and res["dds"]["bytes"] == 34368
        and res["dds"].get("roundtrip_alpha_mean_abs_diff", 99) < 3.0
    )
    return res


if __name__ == "__main__":
    report = [audit_one(n) for n in FINAL]
    (OUT / "audit.json").write_text(json.dumps(report, indent=2), encoding="utf-8")
    print(json.dumps(report, indent=2))
