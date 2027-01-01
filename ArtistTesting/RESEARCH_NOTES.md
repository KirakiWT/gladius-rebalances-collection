# Research notes: sketch-first LLM drawing and pixel-art animation

Date: 2026-12-29. Web research only; no repo files outside ArtistTesting touched.

## 1. What helps LLMs draw better (2025-2026)

- **Render-in-the-loop is the strongest lever.** SVG/vector research converges on
  generating -> rendering -> visual feedback -> structured edit loops:
  - IntroSVG (CVPR 2026): generator-critic loop with rendering feedback.
  - Render-in-the-Loop (ECCV 2026): step-wise generation while observing the
    cumulative canvas; explicit visual feedback matters more than data scale.
  - RefineSVG (ACM MM 2026): Diff-Map residual between render and target fed back
    as a ReAct-style correction signal.
  - RLRF (NeurIPS 2025): rendering-based reward for SVG generation.
  - VectorGym (EMNLP 2026): Sketch2SVG / SVG-edit benchmarks; Gemini 3 Pro best.
  - Caveat: "Evaluating Constrained Iterative Refinement..." (arXiv 2608.28678)
    finds off-the-shelf VLMs are weak at self-correction without structured
    edits / constrained decoding.
  - "See it. Say it. Sorted." (arXiv 2508.15222): critic proposes small
    qualitative edits, multiple candidates generated, judge picks best.
- **Draw like a sketcher / in parts, not one-shot:**
  - SketchAgent (CVPR 2025): sequential stroke-by-stroke drawing with canvas
    feedback, no training.
  - ControlSketch / "Teaching an Agent to Sketch One Part at a Time" (arXiv
    2603.19500): draw a part -> look at canvas -> draw next part; part-level
    editing and process rewards.
  - Painter (ICCVW 2023): generate stroke -> draw -> visual feedback -> next.
- **Practical recipe for our environment:**
  1) reference sheet + grid/landmark table;
  2) block-in sketch (framing, silhouette, gesture) checked as flat shape;
  3) proportion pass (eye line, brow, nose base, mouth, ear, chin) verified by
     overlay/diff against the reference;
  4) big white masses + black cuts (3-5 values);
  5) brush/ink pass (tapered pressure strokes, slight edge irregularity);
  6) detail pass only after 1-5 pass;
  7) checks at 1x, 48/32 px, 3x zoom, and side-by-side with originals.
- **Code/tool options:** drawsvg, skia-python, pycairo, pysvgwriter, rough-py
  (hand-drawn look), ImageMagick RSVG (already used here). No GUI editors in
  PATH on this machine (Aseprite/Krita/Inkscape/GIMP/Blender absent).

## 2. Pixel art and animation with LLM agents

- **PixelBench** (arXiv 2611.20628, Nov 2026): models write Python against a
  drawing API, view the result, edit and re-run. 100 tasks (75 text-to-image,
  25 editing: 13 edits, 10 animations, 2 multiview), canvases 16x16..256x256
  with colour ceilings. Code-driven LLMs beat image generators for true pixel
  grids. DeepSeek V4.1 Flash (high) placed mid-table: judge 75.70, mean human
  rank 6.45 of 12 configs; top GPT-6 Astra 83.76. Animations in the benchmark
  are short (2-3 frames), so longer animation quality still needs craft checks.
- **Agent skills / methods:**
  - junyudev/pixel-art: Grid route up to 32 px (palette + pixel grid written as
    text, renderer checks at 1x); Construct route >32 px (code builds figure,
    agent draws details at full size). Needs Pillow/numpy/scipy.
  - kirupa/pixelperfect: 14-step method, 11 acceptance checks (reads at 1x on
    light/dark, clean outline, clean curves/diagonals, ramps/contrast, identity).
  - blondie-pixelcheck: lint/zoom tool; flags jaggies, AA pixels, orphans,
    palette drift, frame issues; visual judgement still required.
  - Various QA checklists: palette conformance, orphan pixels, semi-transparent
    pixels, edge doubles, empty/identical frames, baseline drift, loop seam jump.
- **Aseprite automation** (not installed here): CLI `-b/--batch`, `--sheet`,
  `--data`, `--format json-array`, `--sheet-type rows/columns/packed`, `--tag`,
  `--frame-range`, `--save-as`; Lua scripting API (`Sprite`, `newFrame`,
  `cel.image`, `drawPixel`, `ExportSpriteSheet`). Good for final `.aseprite`
  packaging and engine sprite sheets + JSON metadata.
- **Animation craft rules:**
  - Key poses first (anticipation, strike, follow-through/recovery); if keys
    read as stills, in-betweens are optional.
  - Few frames: idle 2-6, walk 4-8, run 6-8, attack 3-6, hit 1-3, death 4-8.
  - Uneven timing: idle 150-300 ms/frame, walk 100-150 ms, run 80-100 ms,
    fast attack/impact 40-80 ms, holds/wind-up 200-400 ms.
  - Onion-skin spacing, stable foot baseline, clean loop seam, consistent light
    and palette; one row per animation/direction in the sheet.
- **Proposed local pipeline:** pure Python engine (Pillow/numpy) with indexed
  palette, layers/frames, text-grid mode for <=32 px, Construct mode for larger
  sprites; export PNG + spritesheet + JSON (Aseprite-compatible); lint checks
  (palette, orphans, AA, jaggies, frame diff, baseline drift, loop seam);
  previews (1x, 8x, light/dark, onion-skin filmstrip, GIF); optional Aseprite
  batch export if the app is installed later. A "style card" (palette ramps,
  canvas, outline/dither/lighting rules, reference set) must be fixed before
  animating.
