"""One-off ComfyUI API texture test for the Slaanesh Subjugator model.

Posts a single 1024x1024 T2I graph to a local ComfyUI server, waits for the
result, and saves the first output PNG into SlaaneshSubjugatorWorkspace/comfy_tests/.
Does not touch approved workflows, models, or system settings.

Usage:
    python -X utf8 SlaaneshSubjugatorWorkspace/scripts/comfy_texture_test.py
"""

import json
import os
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

URL = os.environ.get("COMFY_URL", "http://127.0.0.1:8188")
REPO = Path(__file__).resolve().parents[1]
OUT_DIR = REPO / "comfy_tests"
OUT_DIR.mkdir(parents=True, exist_ok=True)
OUT_FILE = OUT_DIR / "carapace_pink_trim_1024.png"

POSITIVE = (
    "Seamless game texture surface tile, dark charcoal-purple organic daemon "
    "carapace of overlapping chitin plates with fine grain and worn edges, "
    "ornate hot pink Slaanesh trim and glowing sigils etched along the plate "
    "seams, small cyan glass orbs set into dark metal machinery, painterly "
    "high-detail concept art surface, moody rim light, flat material swatch, "
    "no scene, no characters"
)
NEGATIVE = (
    "text, letters, words, logo, watermark, frame, border, characters, "
    "creature, face, hands, full body, scene, background, perspective, "
    "blurry, lowres, jpeg artifacts, noisy speckles"
)

GRAPH = {
    "1": {"class_type": "UNETLoader", "inputs": {
        "unet_name": "moss_image_sft_int8_convrot.safetensors",
        "weight_dtype": "default"}},
    "2": {"class_type": "CLIPLoader", "inputs": {
        "clip_name": "qwen3.5_9b_int8_convrot.safetensors",
        "type": "moss_image"}},
    "3": {"class_type": "VAELoader", "inputs": {
        "vae_name": "flux2-vae.safetensors"}},
    "4": {"class_type": "CLIPTextEncode", "inputs": {"clip": ["2", 0], "text": POSITIVE}},
    "5": {"class_type": "CLIPTextEncode", "inputs": {"clip": ["2", 0], "text": NEGATIVE}},
    "6": {"class_type": "EmptyFlux2LatentImage", "inputs": {
        "width": 1024, "height": 1024, "batch_size": 1}},
    "7": {"class_type": "KSampler", "inputs": {
        "model": ["1", 0], "seed": 424242, "steps": 20, "cfg": 3.2,
        "sampler_name": "er_sde", "scheduler": "simple",
        "positive": ["4", 0], "negative": ["5", 0],
        "latent_image": ["6", 0], "denoise": 1}},
    "8": {"class_type": "VAEDecode", "inputs": {"samples": ["7", 0], "vae": ["3", 0]}},
    "9": {"class_type": "SaveImage", "inputs": {
        "images": ["8", 0], "filename_prefix": "slaanesh_test/carapace_pink_trim"}},
}


def get(path, timeout=15):
    with urllib.request.urlopen(URL + path, timeout=timeout) as r:
        return json.loads(r.read().decode("utf-8"))


def post(path, payload, timeout=30):
    data = json.dumps(payload).encode("utf-8")
    req = urllib.request.Request(
        URL + path, data=data, headers={"Content-Type": "application/json"}
    )
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return json.loads(r.read().decode("utf-8"))


def wait_for_server(limit=60):
    end = time.monotonic() + limit
    while time.monotonic() < end:
        try:
            stats = get("/system_stats", timeout=5)
            return stats
        except (urllib.error.URLError, OSError, TimeoutError):
            time.sleep(2)
    raise RuntimeError("ComfyUI server did not become ready in %ss" % limit)


def main():
    stats = wait_for_server()
    print("server:", stats.get("system", {}).get("comfyui_version", "unknown"))

    started = time.monotonic()
    result = post("/prompt", {"prompt": GRAPH, "client_id": "slaanesh_texture_test"})
    prompt_id = result["prompt_id"]
    print("prompt_id:", prompt_id)

    deadline = started + 240
    while time.monotonic() < deadline:
        history = get("/history/" + prompt_id, timeout=10)
        if prompt_id in history:
            entry = history[prompt_id]
            status = entry.get("status", {})
            if status.get("status_str") == "error":
                print("execution error:", json.dumps(status)[:2000])
                return 2
            node = entry.get("outputs", {}).get("9", {})
            images = node.get("images", [])
            if images:
                img = images[0]
                qs = urllib.parse.urlencode({
                    "filename": img["filename"],
                    "subfolder": img.get("subfolder", ""),
                    "type": img.get("type", "output"),
                })
                with urllib.request.urlopen(URL + "/view?" + qs, timeout=30) as r:
                    blob = r.read()
                OUT_FILE.write_bytes(blob)
                elapsed = time.monotonic() - started
                print("elapsed_seconds: %.1f" % elapsed)
                print("output: %s (%d bytes)" % (OUT_FILE, len(blob)))
                return 0
        time.sleep(2)
    print("TIMEOUT after 240s; prompt_id:", prompt_id)
    return 3


if __name__ == "__main__":
    sys.exit(main())
