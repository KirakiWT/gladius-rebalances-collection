import json
import os
import sys
import time
from pathlib import Path

import numpy as np
from PIL import Image

TRIAL = Path(__file__).resolve().parent
TOOLS = Path(os.environ.get("TOOLS_ROOT", r"D:\AI\ToolsForUse"))
sys.path.insert(0, str(TOOLS / "Texturing"))
import texture_studio as ts  # noqa: E402

BASE = "http://127.0.0.1:8188"
NAME = "armor_inpaint_d56"
WORK = TRIAL / "_work" / "inpaint_d56"
WORK.mkdir(parents=True, exist_ok=True)

POSITIVE = (
    "Battle-damaged painted tank armor with pronounced surface weathering: thick matte "
    "mustard-yellow and olive enamel paint eroded by extensive orange-brown rust, flaking "
    "paint chips around rivet heads and panel seams, corrosion pitting, worn edges revealing "
    "dark iron and bare scratched gunmetal steel, fine scratches, gouges, soot, oil streaks "
    "and grime. Clear readable contrast between matte chalky paint and bare exposed metal. "
    "Preserve every rivet position, plate border, panel seam and the exact silhouettes and "
    "layout; detail the surface materials in place only. Grimdark hand-painted wargame "
    "miniature texture, sharp focus, top-down flat texture map, high detail, natural balanced contrast."
)
NEGATIVE = (
    "changed plate silhouettes, warped borders, white glowing outlines, thick white lines, "
    "black holes, cutout edges, moved rivets, extra plates, extra objects, text, letters, "
    "runes, watermark, blurry, low detail, smooth plastic, flat plain paint, subtle change, "
    "uniform color, oversaturated neon, cartoon, anime, frame, border, artifacts, smeared edges"
)


def build_graph(input_ref: str, mask_ref: str, prefix: str) -> dict:
    return {
        "1": {"class_type": "UNETLoader", "inputs": {
            "unet_name": "moss_image_sft_int8_convrot.safetensors", "weight_dtype": "default"}},
        "2": {"class_type": "CLIPLoader", "inputs": {
            "clip_name": "qwen3.5_9b_int8_convrot.safetensors", "type": "moss_image"}},
        "3": {"class_type": "VAELoader", "inputs": {"vae_name": "flux2-vae.safetensors"}},
        "4": {"class_type": "LoadImage", "inputs": {"image": input_ref}},
        "5": {"class_type": "LoadImage", "inputs": {"image": mask_ref}},
        "6": {"class_type": "ImageToMask", "inputs": {"image": ["5", 0], "channel": "red"}},
        "7": {"class_type": "CLIPTextEncode", "inputs": {"text": POSITIVE, "clip": ["2", 0]}},
        "8": {"class_type": "CLIPTextEncode", "inputs": {"text": NEGATIVE, "clip": ["2", 0]}},
        "9": {"class_type": "VAEEncodeTiled", "inputs": {
            "pixels": ["4", 0], "vae": ["3", 0], "tile_size": 512, "overlap": 64,
            "temporal_size": 16, "temporal_overlap": 4}},
        "10": {"class_type": "SetLatentNoiseMask", "inputs": {
            "samples": ["9", 0], "mask": ["6", 0]}},
        "11": {"class_type": "KSampler", "inputs": {
            "model": ["1", 0], "seed": 912001, "steps": 26, "cfg": 3.6,
            "sampler_name": "er_sde", "scheduler": "simple",
            "positive": ["7", 0], "negative": ["8", 0], "latent_image": ["10", 0],
            "denoise": 0.56}},
        "12": {"class_type": "VAEDecodeTiled", "inputs": {
            "samples": ["11", 0], "vae": ["3", 0], "tile_size": 256, "overlap": 64,
            "temporal_size": 16, "temporal_overlap": 4}},
        "13": {"class_type": "SaveImage", "inputs": {"images": ["12", 0], "filename_prefix": prefix}},
    }


def main():
    src_path = TRIAL / "source_crop.png"
    mask_path = TRIAL / "mask_armor.png"
    assert src_path.exists() and mask_path.exists()
    input_ref = ts.upload_image(BASE, src_path, "armor_trials_768_source_crop_inpaint.png", "armor_trials_768")
    mask_ref = ts.upload_image(BASE, mask_path, "armor_trials_768_mask_armor_inpaint.png", "armor_trials_768")
    graph = build_graph(input_ref, mask_ref, f"armor_trials_768/{NAME}")
    wf_path = WORK / f"{NAME}.workflow.json"
    wf_path.write_text(json.dumps(graph, ensure_ascii=False, indent=2), encoding="utf-8")
    t0 = time.time()
    pid, seconds, entry = ts.submit_and_wait(BASE, graph, NAME, timeout=600.0)
    raw_path = WORK / f"{NAME}.raw.png"
    ts.download_history_image(BASE, entry, raw_path)

    src = Image.open(src_path).convert("RGB")
    raw = Image.open(raw_path).convert("RGB")
    mask = Image.open(mask_path).convert("L")
    assert src.size == raw.size == mask.size == (768, 768), (src.size, raw.size, mask.size)
    s = np.asarray(src, dtype=np.float32) / 255.0
    r = np.asarray(raw, dtype=np.float32) / 255.0
    a = np.asarray(mask, dtype=np.float32) / 255.0
    core = a > 0.5
    corr = r.copy()
    gains = []
    for c in range(3):
        om = float(r[..., c][core].mean())
        rm = float(s[..., c][core].mean())
        os_ = float(r[..., c][core].std())
        rs = float(s[..., c][core].std())
        if os_ < 0.004:
            corr[..., c] = r[..., c] + (rm - om)
            gains.append({"gain": 1.0, "mean_shift": rm - om})
        else:
            gain = float(np.clip(rs / os_, 0.5, 2.0))
            corr[..., c] = (r[..., c] - om) * gain + rm
            gains.append({"gain": gain, "raw_mean": om, "ref_mean": rm, "raw_std": os_, "ref_std": rs})
    corr = np.clip(corr, 0.0, 1.0)
    # masked composite: exact original outside mask, color-matched generation inside, feathered edge
    alpha3 = a[..., None]
    out = s * (1.0 - alpha3) + corr * alpha3
    out_img = Image.fromarray(np.rint(np.clip(out, 0.0, 1.0) * 255.0).astype(np.uint8), "RGB")
    final_path = TRIAL / "out" / f"{NAME}.png"
    final_path.parent.mkdir(exist_ok=True)
    out_img.save(final_path)
    meta = {
        "name": NAME, "prompt_id": pid, "seconds": round(float(seconds), 2),
        "wall_seconds": round(time.time() - t0, 2), "raw": str(raw_path), "final": str(final_path),
        "workflow": str(wf_path), "input_ref": input_ref, "mask_ref": mask_ref,
        "params": {"seed": 912001, "steps": 26, "cfg": 3.6, "sampler": "er_sde", "scheduler": "simple", "denoise": 0.56},
        "mask_core_px": int(core.sum()), "gains": gains,
    }
    (WORK / "meta.json").write_text(json.dumps(meta, ensure_ascii=False, indent=2), encoding="utf-8")
    diff = np.abs(np.asarray(out_img, dtype=np.float32) - np.asarray(src, dtype=np.float32))
    outside = a == 0
    print(json.dumps({
        "prompt_id": pid, "seconds": meta["seconds"], "final": str(final_path),
        "mae_all": float(diff.mean()), "mae_inside_mask": float(diff[core].mean()),
        "outside_max_abs_diff": float(diff[outside].max()) if outside.any() else None,
        "gains": gains,
    }, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
