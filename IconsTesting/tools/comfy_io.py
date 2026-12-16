"""Direct ComfyUI HTTP I/O helpers (local server) used from the IconsTesting workspace.
- upload(path, name): upload a local image into ComfyUI's input folder.
- queue(graph): queue an API-format prompt (optional; MCP submit_workflow is preferred when available).
- history(prompt_id), wait(prompt_id), save_images(result, outdir, prefix)
"""
from __future__ import annotations

import json
import mimetypes
import os
import shutil
import time
import urllib.parse
import urllib.request
import uuid
from pathlib import Path

BASE = os.environ.get("COMFY_URL", "http://127.0.0.1:8188").rstrip("/")


def _request(path: str, data: bytes | None = None, headers: dict | None = None, timeout: int = 120) -> bytes:
    req = urllib.request.Request(BASE + path, data=data, headers=headers or {})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.read()


def upload(path: str | Path, name: str | None = None, subfolder: str = "iconstest") -> dict:
    p = Path(path)
    name = name or p.name
    boundary = "----iconstest" + uuid.uuid4().hex
    mime = mimetypes.guess_type(name)[0] or "application/octet-stream"
    body = bytearray()
    body += f"--{boundary}\r\n".encode()
    body += f'Content-Disposition: form-data; name="image"; filename="{name}"\r\n'.encode()
    body += f"Content-Type: {mime}\r\n\r\n".encode()
    body += p.read_bytes()
    body += f"\r\n--{boundary}\r\n".encode()
    body += b'Content-Disposition: form-data; name="overwrite"\r\n\r\ntrue\r\n'
    body += f"--{boundary}\r\n".encode()
    body += b'Content-Disposition: form-data; name="subfolder"\r\n\r\n' + subfolder.encode() + b"\r\n"
    body += f"--{boundary}--\r\n".encode()
    raw = _request("/upload/image", bytes(body), {"Content-Type": f"multipart/form-data; boundary={boundary}"})
    return json.loads(raw)


def queue(graph: dict) -> dict:
    payload = json.dumps({"prompt": graph, "client_id": "iconstest"}).encode()
    raw = _request("/prompt", payload, {"Content-Type": "application/json"})
    return json.loads(raw)


def history(prompt_id: str) -> dict:
    raw = _request(f"/history/{prompt_id}")
    return json.loads(raw)


def wait(prompt_id: str, timeout: int = 1200, poll: float = 1.0) -> dict:
    t0 = time.time()
    while time.time() - t0 < timeout:
        h = history(prompt_id)
        rec = h.get(prompt_id)
        if rec and rec.get("outputs"):
            return rec
        if rec and rec.get("status", {}).get("status_str") == "error":
            raise RuntimeError(json.dumps(rec.get("status"), ensure_ascii=False)[:2000])
        time.sleep(poll)
    raise TimeoutError(prompt_id)


def fetch_output_images(prompt_id: str, outdir: str | Path, rename_prefix: str | None = None) -> list[Path]:
    """Copy images from ComfyUI output directory for a completed prompt into outdir."""
    rec = wait(prompt_id)
    outdir = Path(outdir)
    outdir.mkdir(parents=True, exist_ok=True)
    out_norm = Path(os.path.normpath(str(outdir))).resolve()
    out = []
    idx = 0
    for node_id, node_out in rec.get("outputs", {}).items():
        for img in node_out.get("images", []):
            fn = img["filename"]
            sub = img.get("subfolder", "")
            typ = img.get("type", "output")
            if typ == "output":
                base = Path(os.path.normpath(r"D:/Comfy-Desktop/ComfyUI-Shared/output"))
            else:
                base = Path(os.path.normpath(r"D:/Comfy-Desktop/ComfyUI-Shared/input"))
            src = base / sub / fn
            dst = outdir / (f"{rename_prefix}_{idx:02d}.png" if rename_prefix else fn)
            shutil.copyfile(src, dst)
            out.append(dst)
            idx += 1
    return out


if __name__ == "__main__":
    import sys
    if len(sys.argv) >= 3 and sys.argv[1] == "upload":
        print(upload(sys.argv[2], sys.argv[3] if len(sys.argv) > 3 else None))
