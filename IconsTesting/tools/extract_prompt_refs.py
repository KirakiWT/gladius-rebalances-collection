"""Extract attached reference images from the current OpenCode session (read-only DB).
Writes them to IconsTesting/refs/prompt_*.png. No DB modification.
"""
from __future__ import annotations

import base64
import json
import os
import sqlite3
from pathlib import Path

from PIL import Image
import io

SESSION = os.environ.get("OPENCODE_SESSION_ID", "ses_d823154afffeEYxdemplK49HtC")
OUT = Path(__file__).resolve().parents[1] / "refs"
OUT.mkdir(parents=True, exist_ok=True)
db = Path(os.path.expandvars(r"%USERPROFILE%\.local\share\opencode\opencode.db"))
con = sqlite3.connect(db.as_uri() + "?mode=ro", uri=True)

rows = con.execute(
    "select id, type, data from session_message where session_id=? and type='user' order by seq",
    (SESSION,),
).fetchall()
n = 0
for mid, typ, data in rows:
    d = json.loads(data)
    files = d.get("files") or []
    for f in files:
        raw = f.get("data") or f.get("url") or f.get("dataUrl") or ""
        meta = {k: v for k, v in f.items() if k not in ("data", "url", "dataUrl")}
        print(mid, meta, "keys=", list(f.keys()), "raw_len=", len(raw))
        if raw.startswith("data:"):
            raw = raw.split(",", 1)[1]
        try:
            blob = base64.b64decode(raw)
        except Exception as exc:
            print("  decode failed:", exc)
            continue
        im = Image.open(io.BytesIO(blob))
        name = f"prompt_{n:02d}.png"
        im.save(OUT / name)
        print("  saved", OUT / name, im.size, im.mode)
        n += 1
print("extracted", n)
