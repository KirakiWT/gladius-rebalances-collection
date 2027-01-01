# Future plan: SDXL + LoRA + ControlNet for Gladius icons (8 GB VRAM)

Status: planning note only. Nothing downloaded, installed or generated yet.
Target machine: RTX 4060 8 GB (from IconsTesting logs), ComfyUI installed,
Windows, ImageMagick + Pillow/numpy available. Keep repository read-only
outside `ArtistTesting/`; downloads/installs into ComfyUI or system locations
require explicit user approval.

## 1. Goal and why this stack

Produce Gladius-style icons (white pictogram + alpha, 160x160, finally
`.png` + DXT5 `.dds` with 8 mips) with:
- consistent series style (LoRA trained on shipped/mod icons);
- reliable silhouette/pose control (ControlNet Canny/Lineart/Depth/OpenPose),
  unlike FLUX.2 Klein which has no real ControlNet;
- feasible local inference and LoRA training on 8 GB VRAM.

SDXL fits 8 GB in fp16/fp8 with ComfyUI offloading (~5-6.5 GB weights);
SDXL LoRA training on 8 GB is possible with gradient checkpointing + cached
latents/text-encoder outputs (verify on this machine before committing).
LoRA gives style consistency; ControlNet gives composition. Generation only
produces a high-res base; the final two-tone 160x160 icon is post-processed
and manually/vector refined in `ArtistTesting/tools/inkdraw.py` pipeline.

## 2. Hardware / environment budget (8 GB)

- SDXL base 1.0 fp16/fp8 (`sd_xl_base_1.0.safetensors` or fp8/GGUF Q8);
  fixed VAE (sdxl_vae) + tiled VAE decoding for 1024.
- One ControlNet at a time in fp16 (~2.5 GB) with ComfyUI offloading, or fp8
  ControlNet; avoid stacking multiple ControlNets on 8 GB.
- Batch size 1, 1024x1024 max (portraits 896x1152 if needed); launch ComfyUI
  with `--lowvram` (or `--medvram`) if OOM; 32 GB system RAM recommended.
- LoRA inference: rank 16-32, weight 0.6-1.0.
- Text encoders CLIP-L + OpenCLIP-G run first, then are offloaded by ComfyUI.
- Check first: `nvidia-smi`, ComfyUI version, available RAM, free disk
  (~15-25 GB for base + ControlNets + LoRA training cache).

## 3. Directory layout (inside ArtistTesting, future `sdxl/`)

```
ArtistTesting/sdxl/
  README.md              # decisions, versions, exact files
  models.md              # download list (names, URLs, licenses, hashes)
  prompts.md             # prompt/negative templates per icon type
  dataset/               # LoRA dataset (cards later)
  lora/                  # trained .safetensors + training configs/logs
  control/               # control images per unit (canny/lineart/depth)
  workflows/             # ComfyUI API JSON graphs
  outputs/               # raw 1024 candidates
  shortlist/             # selected candidates before icon conversion
  final/                 # 160x160 PNG/DDS + previews (via render.py/audit)
```

## 4. Models and licenses to verify before download (with user approval)

- Base: **SDXL 1.0** base (`stabilityai/stable-diffusion-xl-base-1.0`),
  OpenRAIL++ with use restrictions; avoid exotic community checkpoints until
  base pipeline works.
- ControlNet SDXL (xinsir / lllyasviel family, verify exact repo):
  - `controlnet-canny-sdxl-1.0` (sketch/silhouette contours)
  - `controlnet-lineart-sdxl-1.0` (clean line art / old icons)
  - `controlnet-depth-sdxl-1.0` (3D model render structure)
  - `controlnet-openpose-sdxl-1.0` (only if full-body poses needed)
  - Optional: `controlnet-sdxl-union` promax if single-file union works on 8 GB.
- Preprocessors: ComfyUI built-in Canny/Lineart; Depth via Blender render
  (preferred, deterministic) or local DepthAnything/MiDaS node.
- Optional pixel-art LoRAs for non-icon work (`nerijs/pixel-art-xl`,
  `pixel-icon-lora-sdxl`) — separate task, not mixed into icon LoRA.
- License note: check whether distributing LoRA weights trained on proprietary
  game icons is acceptable for the intended (local/private) use; record
  decision in `sdxl/README.md`.

## 5. LoRA plan (style of Gladius icons)

### 5.1 Dataset
- Source: `Icons/` (413 vanilla PNGs, white RGB + alpha, 160x160), mod custom
  icons (`Factions Redux/Data/Video/Textures/Icons/...`), selected vanilla
  icon DDS converted to PNG. Use 80-85 % train / 15-20 % holdout split by
  unit/faction; never train and validate on the same icon.
- Preprocess each icon to a 1024x1024 training card: dark tile background
  (#1b1a16) with the icon placed as in-game (160->1024 LANCZOS or nearest+AA;
  ensure white pure + clean edges, no card borders/tiles from UI).
- Balance classes: unit portraits (heads), vehicles, upgrades/emblems,
  buildings/hex badge; avoid over-representing one subject; 100-300 cards is
  enough for a style LoRA; first test with ~80.
- Captions: deterministic template with trigger token `gladiusicon` + subject
  descriptors, e.g.
  `gladiusicon, aeldari ranger hero portrait profile, red hair topknot, pointed ear, long side lock, high collar, white pictogram on solid black background, bold cut-paper silhouette, two-tone stencil, no greys`
  (for training cards on dark background; captions describe what is present,
  not "style words" only). Keep a caption CSV for reproducibility.
- Holdout set includes icons similar to planned units (Eldar/Drukhari heads)
  plus vehicles/emblems to measure generalization.

### 5.2 Training on 8 GB (candidate route)
- Trainer: kohya_ss `sd-scripts` (`sdxl_train_network.py`) or ComfyUI LoRA
  trainer node; verify VRAM first. Suggested starting config:
  - network rank 16, alpha 8-16, UNet only (text encoder optional, skip first
    to save VRAM), train on 1024 buckets (or 768 if OOM);
  - `--gradient_checkpointing --cache_latents --cache_text_encoder_outputs
    --optimizer_type AdamW8bit --mixed_precision fp16 --save_precision fp16
    --max_bucket_reso 1024 --min_bucket_reso 768 --batch_size 1`;
  - learning rate 1e-4 (UNet), ~10-20 epochs over ~100 images, save every
    epoch; expected tens of minutes to a few hours on 4060 8 GB (measure).
- Evaluate each checkpoint on holdout with a fixed seed/prompt grid and
  ControlNet; keep best by: silhouette read at 48 px, two-tone extraction
  cleanliness, likeness to subject, style match to vanilla icons.
- Risk: overfitting to specific icons/faces; mitigate with dropout/repeats
  balancing and holdout. Fallback if SDXL training is too tight: train SD1.5
  LoRA (4 GB comfortable) or use SDXL LoRA inference from community models.

## 6. ControlNet + sketch-first workflow

Stages (do not skip sketch/block-in):
1. Reference sheet: aligned render or old icon, grid, landmarks (eye line,
   brow, nose base, mouth, ear, chin, collar), target crop.
2. Block-in sketch: flat silhouette + big shapes at 1024 (SVG via inkdraw or
   quick raster sketch); verify framing/readability as a black shape.
3. Control image:
   - for portrait/icon: Lineart or Canny of the contour/interior lines from
     the sketch or clean old icon; alternatively Canny of a Blender render;
   - for model-accurate units: Blender render -> Depth (preferred) or Canny;
   - preprocess to 1024x1024; keep edges clean (no JPEG noise).
4. Generate candidates in ComfyUI:
   - base SDXL + `gladiusicon` LoRA (weight 0.7-0.9) + one ControlNet
     (strength 0.6-1.0, start 0.0, end 0.8-0.9);
   - steps 26-32, CFG 5-7, sampler DPM++ 2M Karras (or Euler a), batch 1,
     4-8 seeds per pose; negative: `photo, 3d render, greyscale shading,
     text, frame, watermark, blurry, color, anti-aliasing` (tune).
   - size 1024x1024 (icons are square).
5. Select against checklist: likeness/mood/detail, single readable silhouette,
   no anatomy drift, clean negative space, fits square crop.
6. Optional refine: img2img low denoise (0.25-0.4) with same LoRA +
   ControlNet, or mask inpaint specific area.
7. Icon conversion (existing pipeline):
   - extract subject from dark/flat bg -> luminance/alpha, threshold/curve,
     force pure white RGB + AA alpha (match shipped PNG/DDS);
   - cleanup specks/holes; if needed redraw/clean lines with `inkdraw.py`;
   - downsample to 160x160 LANCZOS (or native vector re-render), compare at
     1x/48/32/3x vs originals; export PNG + DDS (8 mips, flags 0xA1007, 34368
     bytes) via `tools/render.py` / custom DDS encoder;
   - run `tools/audit_outputs.py`, regenerate comparison sheets; log seed,
     model, LoRA version, ControlNet, prompt, strength in `sdxl/README.md`.

## 7. Work packages & acceptance

- **P0 Verification (no downloads):** check GPU/RAM/ComfyUI, available disk,
  current custom nodes; record versions in `sdxl/README.md`.
- **P1 Dataset:** build 1024 cards + captions + split; inspect 10 samples;
  acceptance: no UI/watermark, pure white shape on dark tile, holdout closed.
- **P2 Baseline (no training):** SDXL + ControlNet from sketch of known icon
  (e.g. RangerHero / old Pathfinder) with generic prompt; acceptance: renders
  1024 on 8 GB without OOM, ControlNet visibly follows silhouette; record
  time/VRAM and verdict.
- **P3 LoRA:** train first style LoRA; acceptance: on 5 holdout prompts
  `gladiusicon` improves style match vs base in blind side-by-side (>=4/5),
  no collapse on unseen factions; keep best checkpoint + config.
- **P4 Production test:** produce 2-3 real icons (e.g. Aeldari Ranger hero
  from `AeldariRangerHero/RangerPreview.jpg` depth/canny; a Drukhari unit;
  one upgrade emblem) through full pipeline to 160x160 DDS; acceptance:
  pass audit + readable at 32-48 px + side-by-side better than previous
  MOSS attempts / old mod icons.
- **P5 Handoff:** document exact workflow JSON, prompts, seeds, LoRA/model
  paths and limitations; update `ArtistTesting/REPORT.md`/plan as needed.

## 8. Known limits / watch-outs

- SDXL is not natively pixel art: do not use this stack for true-pixel sprites
  (use RD Flow 64 / Solstice or code-derived pixel grid separately).
- ControlNet cannot guarantee exact anatomy/identity; multi-reference fidelity
  is weaker than FLUX.2 Klein/Edit models; expect iteration + manual cleanup.
- Generated white-on-dark vs required white-on-alpha: conversion can fuse
  lines or create halos; inspect AA, avoid grey values in RGB.
- LoRA training on 8 GB may need 768 buckets or smaller rank; do not start
  mass downloads/training before P0/P1 checks and user approval.
- Do not modify game/mod files; only `ArtistTesting/` and ComfyUI model dirs
  after approval.
