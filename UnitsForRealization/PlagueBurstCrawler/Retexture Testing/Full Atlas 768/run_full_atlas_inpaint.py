"""Whole-atlas 768x768 MOSS-Image inpaint passes (local ComfyUI, no upscale).

Each pass reads the previous working atlas, uploads it plus one material mask, runs a
768x768 SetLatentNoiseMask inpaint, color-matches the masked interior to the input, and
composites only inside the mask. Outside the mask pixels stay exact.
"""
import argparse
import json
import os
import sys
import time
from pathlib import Path

import numpy as np
from PIL import Image

FULL = Path(__file__).resolve().parent
TOOLS = Path(os.environ.get("TOOLS_ROOT", r"D:\AI\ToolsForUse"))
sys.path.insert(0, str(TOOLS / "Texturing"))
import texture_studio as ts  # noqa: E402

BASE = "http://127.0.0.1:8188"
RUNS = FULL / "_work" / "passes"
RUNS.mkdir(parents=True, exist_ok=True)

COMMON_NEG = (
    "changed silhouettes, moved objects, warped layout, extra objects, extra plates, "
    "text, letters, numbers, runes, watermark, signature, frame, border, blurry, low detail, "
    "smooth plastic, flat untextured color, uniform noise, oversaturated neon, cartoon, anime, "
    "artifacts, smeared edges, ugly deformed shapes"
)

PASSES = [
    {
        "name": "armor_painted",
        "mask": "armor_painted",
        "denoise": 0.66, "steps": 26, "cfg": 3.6, "seed": 921001,
        "positive": (
            "Battle-damaged Nurgle plague tank armor: weathered olive-green, mustard-yellow and dirty "
            "ivory painted steel plates with flaking chipped paint, deep orange-brown rust, corrosion "
            "pitting, scratches, dried mud, green-brown slime streaks, patches of pale moss and "
            "disgusting organic rot creeping over metal edges and rivets. Keep the exact plate shapes, "
            "panel layout, seams, rivets, markings and dark gaps; detail the surface materials in place "
            "only. Clear contrast between matte painted armor and exposed corroded metal. Grimdark "
            "hand-painted miniature texture, sharp focus, high detail, top-down flat texture map."
        ),
        "negative": COMMON_NEG + ", clean pristine paint, subtle change, barely changed, black holes",
    },
    {
        "name": "weapons_metal",
        "mask": "weapons_metal",
        "denoise": 0.64, "steps": 26, "cfg": 3.6, "seed": 921002,
        "positive": (
            "Battle-worn Nurgle war machine guns and machinery: blackened gunmetal cannon barrels, "
            "gears, iron brackets and dark corroded steel, cracked soot-black and dirty olive paint, "
            "heavy orange-brown rust, greasy oil stains, green slime and diseased organic residue in "
            "recesses and joints. Keep all mechanical shapes, edges, rivets, seams and layout; crisp "
            "contrast between bare scratched metal and grime. Grimdark hand-painted miniature texture, "
            "sharp focus, high detail, top-down flat texture map."
        ),
        "negative": COMMON_NEG + ", clean shiny chrome, subtle change, barely changed, melted parts",
    },
    {
        "name": "brass_gold",
        "mask": "brass_gold",
        "denoise": 0.60, "steps": 26, "cfg": 3.6, "seed": 921003,
        "positive": (
            "Tarnished ornate brass and gold Nurgle trim: aged dull bronze, pitted brass, dark patina "
            "and verdigris, rust in crevices, green-brown grime, worn metallic edges and sickly organic "
            "residue. Preserve exact shapes, borders and layout; rich aged metal detail in place only. "
            "Grimdark hand-painted miniature metallic texture, sharp detail, top-down flat texture map."
        ),
        "negative": COMMON_NEG + ", clean bright gold, subtle change, barely changed, plastic",
    },
    {
        "name": "bone_cloth",
        "mask": "bone_cloth",
        "denoise": 0.58, "steps": 26, "cfg": 3.8, "seed": 921004,
        "positive": (
            "Weathered bone trophies and ancient yellowed human skulls of Nurgle: clearly readable "
            "skull faces with deep dark eye sockets, dark nasal cavities and rows of teeth, cracked "
            "ivory bone, yellow-brown stains, grime and dried blood; pale rotting cloth beside them. "
            "Preserve every bone shape, skull orientation and exact layout; the skulls on the plow must "
            "remain obvious skulls. Grimdark hand-painted miniature texture, sharp focus, high detail, "
            "top-down flat texture map."
        ),
        "negative": COMMON_NEG + ", melted bones, deformed skulls, missing eye sockets, blank faces, plain cloth, smooth plastic",
    },
    {
        "name": "flesh_pink",
        "mask": "flesh_pink",
        "denoise": 0.66, "steps": 26, "cfg": 3.6, "seed": 921005,
        "positive": (
            "Diseased Nurgle flesh growths: raw pink and purple rotting flesh, swollen pustules, bulging "
            "veins, wet slime, bile-yellow sores, exposed sinew and sickly organic growths. Preserve "
            "exact silhouettes, folds and layout; rich wet organic detail in place only. Grimdark "
            "hand-painted miniature texture, sharp focus, top-down flat texture map."
        ),
        "negative": COMMON_NEG + ", subtle change, barely changed, clean skin, smooth plastic, cute",
    },
    {
        "name": "tracks",
        "mask": "tracks",
        "denoise": 0.64, "steps": 26, "cfg": 3.6, "seed": 921006,
        "positive": (
            "Nurgle plague tank caterpillar tracks: rusted dark iron track links, heavy mud, dried blood, "
            "orange-brown rust, oily grime, patches of green slime and organic rot between links; strong "
            "track-link definition and wear. Preserve the exact track strip pattern, holes and layout; "
            "detail in place only. Grimdark hand-painted miniature texture, sharp focus, high detail, "
            "top-down flat texture map."
        ),
        "negative": COMMON_NEG + ", subtle change, barely changed, clean metal, melted links",
    },
]


def build_graph(input_ref: str, mask_ref: str, prefix: str, p: dict) -> dict:
    return {
        "1": {"class_type": "UNETLoader", "inputs": {
            "unet_name": "moss_image_sft_int8_convrot.safetensors", "weight_dtype": "default"}},
        "2": {"class_type": "CLIPLoader", "inputs": {
            "clip_name": "qwen3.5_9b_int8_convrot.safetensors", "type": "moss_image"}},
        "3": {"class_type": "VAELoader", "inputs": {"vae_name": "flux2-vae.safetensors"}},
        "4": {"class_type": "LoadImage", "inputs": {"image": input_ref}},
        "5": {"class_type": "LoadImage", "inputs": {"image": mask_ref}},
        "6": {"class_type": "ImageToMask", "inputs": {"image": ["5", 0], "channel": "red"}},
        "7": {"class_type": "CLIPTextEncode", "inputs": {"text": p["positive"], "clip": ["2", 0]}},
        "8": {"class_type": "CLIPTextEncode", "inputs": {"text": p["negative"], "clip": ["2", 0]}},
        "9": {"class_type": "VAEEncodeTiled", "inputs": {
            "pixels": ["4", 0], "vae": ["3", 0], "tile_size": 512, "overlap": 64,
            "temporal_size": 16, "temporal_overlap": 4}},
        "10": {"class_type": "SetLatentNoiseMask", "inputs": {"samples": ["9", 0], "mask": ["6", 0]}},
        "11": {"class_type": "KSampler", "inputs": {
            "model": ["1", 0], "seed": p["seed"], "steps": p["steps"], "cfg": p["cfg"],
            "sampler_name": "er_sde", "scheduler": "simple",
            "positive": ["7", 0], "negative": ["8", 0], "latent_image": ["10", 0],
            "denoise": p["denoise"]}},
        "12": {"class_type": "VAEDecodeTiled", "inputs": {
            "samples": ["11", 0], "vae": ["3", 0], "tile_size": 256, "overlap": 64,
            "temporal_size": 16, "temporal_overlap": 4}},
        "13": {"class_type": "SaveImage", "inputs": {
            "images": ["12", 0], "filename_prefix": prefix}},
    }


def composite_masked(inp: Path, raw: Path, mask: Path, out: Path):
    a_im = Image.open(inp).convert("RGB")
    r_im = Image.open(raw).convert("RGB")
    m_im = Image.open(mask).convert("L")
    assert a_im.size == r_im.size == m_im.size == (768, 768)
    s = np.asarray(a_im, dtype=np.float32) / 255.0
    r = np.asarray(r_im, dtype=np.float32) / 255.0
    alpha = np.asarray(m_im, dtype=np.float32) / 255.0
    core = alpha > 0.5
    corr = r.copy()
    if core.any():
        for c in range(3):
            om, rm = float(r[..., c][core].mean()), float(s[..., c][core].mean())
            os_, rs = float(r[..., c][core].std()), float(s[..., c][core].std())
            if os_ < 0.004:
                corr[..., c] = r[..., c] + (rm - om)
            else:
                g = float(np.clip(rs / os_, 0.5, 2.0))
                corr[..., c] = (r[..., c] - om) * g + rm
        corr = np.clip(corr, 0.0, 1.0)
    out_arr = s * (1.0 - alpha[..., None]) + corr * alpha[..., None]
    out_arr[alpha == 0] = s[alpha == 0]
    out_img = Image.fromarray(np.rint(np.clip(out_arr, 0.0, 1.0) * 255.0).astype(np.uint8), "RGB")
    out_img.save(out)
    diff = np.abs(out_arr - s) * 255.0
    return {
        "mae_all": round(float(diff.mean()), 4),
        "mae_core": round(float(diff[core].mean()), 4) if core.any() else 0.0,
        "outside_max_diff": round(float(diff[alpha == 0].max()), 4),
        "changed_ge8_percent": round(float((diff.max(axis=2)[core] >= 8).mean() * 100.0), 2) if core.any() else 0.0,
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--only", default="", help="comma-separated pass names")
    ap.add_argument("--force", action="store_true")
    ap.add_argument("--start", default=str(FULL / "source_atlas_768.png"))
    args = ap.parse_args()
    only = [x.strip() for x in args.only.split(",") if x.strip()]
    selected = [p for p in PASSES if not only or p["name"] in only]
    # If starting from an existing previous pass, locate its output.
    prev_path = Path(args.start)
    cur = Image.open(prev_path).convert("RGB")
    if cur.size != (768, 768):
        raise RuntimeError(cur.size)

    for i, p in enumerate(selected):
        idx = PASSES.index(p) + 1
        name = p["name"]
        out_path = RUNS / f"{idx:02d}_{name}.png"
        raw_path = RUNS / f"raw_{idx:02d}_{name}.png"
        wf_path = RUNS / f"{idx:02d}_{name}.workflow.json"
        meta_path = RUNS / f"{idx:02d}_{name}.meta.json"
        if out_path.exists() and not args.force:
            print(f"[skip] {name}: {out_path.name} exists (use --force to rerun)")
            cur = Image.open(out_path).convert("RGB")
            continue
        inp_path = RUNS / f"in_{idx:02d}_{name}.png"
        cur.save(inp_path)
        mask_path = FULL / "masks" / f"{p['mask']}.png"
        input_ref = ts.upload_image(BASE, inp_path, inp_path.name, "full_atlas_768")
        mask_ref = ts.upload_image(BASE, mask_path, mask_path.name, "full_atlas_768")
        graph = build_graph(input_ref, mask_ref, f"full_atlas_768/{idx:02d}_{name}", p)
        wf_path.write_text(json.dumps(graph, ensure_ascii=False, indent=2), encoding="utf-8")
        t0 = time.time()
        pid, seconds, entry = ts.submit_and_wait(BASE, graph, name, timeout=600.0)
        ts.download_history_image(BASE, entry, raw_path)
        stats = composite_masked(inp_path, raw_path, mask_path, out_path)
        meta = {
            "index": idx, "name": name, "mask": str(mask_path),
            "params": {k: p[k] for k in ("denoise", "steps", "cfg", "seed")},
            "prompt_id": pid, "seconds": round(float(seconds), 2),
            "wall_seconds": round(time.time() - t0, 2),
            "raw": str(raw_path), "output": str(out_path), "workflow": str(wf_path),
            "composite": stats,
        }
        meta_path.write_text(json.dumps(meta, ensure_ascii=False, indent=2), encoding="utf-8")
        with open(RUNS / "pass_log.jsonl", "a", encoding="utf-8") as f:
            f.write(json.dumps(meta, ensure_ascii=False) + "\n")
        print(f"[{name}] done {seconds:.1f}s pid={pid} composite={stats}", flush=True)
        cur = Image.open(out_path).convert("RGB")

    final_path = FULL / "atlas_work_768.png"
    cur.save(final_path)
    print("WORKING_ATLAS", final_path, flush=True)


if __name__ == "__main__":
    main()
