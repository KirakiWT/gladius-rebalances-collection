"""Make contact sheets from folder groups. Usage:
python thumbs_from_folders.py OUT.png COLS CELL WIDTH GROUP [GROUP ...]
GROUP = name=glob-or-folder
"""
from __future__ import annotations

import argparse
import glob
import subprocess
import sys
import tempfile
from pathlib import Path


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("out")
    ap.add_argument("cols", type=int)
    ap.add_argument("cell", type=int)
    ap.add_argument("--width", type=int, default=None)
    ap.add_argument("--label", action="store_true")
    ap.add_argument("groups", nargs="+")
    args = ap.parse_args()

    files: list[str] = []
    for g in args.groups:
        _, pattern = g.split("=", 1)
        p = Path(pattern)
        if p.is_dir():
            matches = sorted(str(x) for x in p.iterdir() if x.suffix.lower() in {".png", ".jpg", ".jpeg", ".webp", ".bmp"})
        else:
            matches = sorted(glob.glob(pattern))
        files.extend(matches)
    here = Path(__file__).with_name("contact_sheet.py")
    cmd = [sys.executable, str(here), args.out, str(args.cols), str(args.cell)]
    if args.width:
        cmd += ["--width", str(args.width)]
    if args.label:
        cmd.append("--label")
    cmd += files
    subprocess.run(cmd, check=True)


if __name__ == "__main__":
    main()
