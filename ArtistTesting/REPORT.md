# ArtistTesting — hand-drawn Gladius icons without generation

Date: 2026-12-29
Scope: read-only use of the repository, game installation and mod assets; all
output, references and helper code live inside `ArtistTesting/`. Nothing
outside this folder was modified.

## 1. Deliverables

| File | What it is | Format |
|---|---|---|
| `out/RangerHero.png` / `.dds` | Aeldari Ranger (hero) unit portrait, clean-sheet vector redraw | 160x160 RGBA (pure white + alpha), DDS DXT5, 8 mips |
| `out/PathfinderEyeRune.png` / `.dds` | Original Aeldari Pathfinder upgrade emblem ("eye rune") | same |
| `out/audit.json` | Machine-checked format audit (both icons pass) | JSON |
| `previews/RangerHero_preview.png` | 3x zoom, 1x and 48/32 px tile check | PNG |
| `previews/PathfinderEyeRune_preview.png` | same for the emblem | PNG |
| `previews/compare_RangerHero_vs_originals.png` | our icon next to the previous mod Pathfinder icon and shipped vanilla Drukhari/Eldar icons | PNG |
| `previews/compare_PathfinderEyeRune_vs_originals.png` | our emblem next to shipped Eldar upgrade glyphs | PNG |
| `previews/ui_scale_mock.png` | 64/48/32 px downscale strip on Gladius-like dark tiles | PNG |
| `src/`, `tools/` | Reproducible vector sources and scripts | Python/SVG |
| `history/` | All rejected drafts (previews, SVGs, old DDS) for transparency | mixed |

The previous `IconsTesting/` ComfyUI workspace was not reused or modified.

## 2. What the shipped icons actually are (measured, not guessed)

Analysed PNG/DDS pairs for vanilla `Units/Drukhari`, `Units/Eldar`,
`Upgrades/Eldar` and the mod's `Units/Eldar/{Pathfinder,Bonesinger}`:

- **Format:** 160x160, RGBA PNG = pure RGB `(255,255,255)` everywhere alpha > 0
  plus an antialiased alpha mask. Equivalent DDS: 34,368 bytes, header flags
  `0xA1007`, `pitch=25600`, `mips=8`, fourCC `DXT5` (mips: 160, 80, 40, 20, 10,
  5, 2, 1 -> 25,728 + 8,512 + 128 = 34,368 bytes exactly).
- **Tone:** strictly two visual tones. "Black" details are *holes in alpha*, not
  grey ink. Interior drawing is white mass + transparent negative-space cuts.
- **Portrait composition:** a single cropped head/bust fills the frame, usually
  touching 2-3 borders; the face occupies roughly the right/centre half.
- **Line language:** few, bold cuts (typically 2-5 px at 160) with deep channels
  that sometimes run from the silhouette edge inward. Shipped icons are *not*
  thin outline drawings: white masses dominate; black shapes are wedges,
  channels, ovals and notches.
- **Coverage:** portrait icons fill about 40-45 % of pixels with alpha > 127;
  the old mod Pathfinder icon and our final RangerHero both measure ~0.44.
- **Readability target:** the silhouette must read at 32-48 px; secondary cuts
  are allowed to disappear until 64 px.

## 3. Drawing-path research: simplest workable route

Evaluated options for "draw by hand, no generation, no ComfyUI":

| Path | Verdict |
|---|---|
| **Vector source (SVG / Python ink DSL) -> ImageMagick RSVG raster -> 160 px -> custom DXT5** | **Chosen.** ImageMagick 7.1.2 is installed with librsvg 2.40.20. Supersampled 640 -> 160 LANCZOS gives clean AA; explicit curves are easy to iterate, diff and inspect. |
| Pillow/numpy raster drawing only | Rejected as primary: polygons/ellipses are fine, but smooth variable-width ink strokes and clean antialiasing are far easier in vector. |
| Desktop paint apps (Inkscape, Krita, GIMP, paint.net) | None installed on this machine; GUI automation would be slower, unrepeatable and requires app control consent. |
| Blender render / projection | Not requested, heavier, and would still need 2D ink treatment. |
| ComfyUI / any generative model | Explicitly excluded by the task. |

Implemented toolkit (`tools/`):

- `inkdraw.py` — tiny authoring DSL: smooth closed blobs through control points
  (Catmull-Rom -> cubic Bezier) and **variable-width ink strokes** (smooth
  centre line + width profile -> filled polygon). Everything is explicit
  geometry typed in the icon script.
- `render.py` — writes SVG, rasterises white-on-black at 640x640 via
  `magick`, downsamples to 160 with LANCZOS, uses luminance as alpha with pure
  white RGB, and encodes **BC3/DXT5 ourselves** (header identical to vanilla,
  full 8-level mip chain) because ImageMagick's DDS writer emits only 1 mip.
- `audit_outputs.py` — validates PNG purity/alpha and DDS header/round-trip.
- `build_sheets.py` — regenerates comparison sheets and UI-scale mock-up.

Only final rendering needs ImageMagick + Pillow + numpy. (OpenCV was installed
into a temp folder only for silhouette-extraction experiments; it is not needed
to reproduce the final files.)

## 4. Process and what failed

1. **v1-v6: freehand vector portrait from the 3D render landmarks**
   (`history/src/ranger_hero.py`, `RangerHero_v1..v6`). Geometrically inspired
   by `AeldariRangerHero/RangerPreview.jpg`, but hand-placed anatomy was off:
   face too narrow, ear/wing read wrong, 25+ thin cuts looked like scratches.
   Even a cleaned contour traced from the render (`src/ranger_silhouette.json`)
   stayed cluttered because the face profile is small inside the frame.
2. **Classical threshold/posterise experiments** (not kept as finals): mapping
   the coloured render through luminance thresholds gave a woodcut-like
   texture at 160 px, but results were blobby, noisy and derivative; rejected
   as not clean enough for a professional icon.
3. **Clean-sheet redraw of the proven portrait composition** (final
   `src/ranger_remaster.py`, `history/src/...` v1-v4): kept the readable layout
   of the existing mod `Units/Eldar/Pathfinder` icon (topknot, swept cap, side
   lock, pointed ear, right-facing profile) and rebuilt every curve from
   scratch with smooth ink strokes: 2-4 px channels, a real eye construction
   (lash mask, sclera wedge, slit iris, catch-light), lips, rune-stone,
   ear with dark backing rim, layered gorget/pauldron seams. v4 is the final
   `RangerHero`.
4. **Pathfinder helmet drafts v1-v5** (`history/`): attempted a second unit
   icon. All five read as a cute creature/robot rather than a Gladius Eldar
   helmet (round silhouette + circle/visor pair). Rejected; not shipped.
5. **Upgrade emblem v1-v2** (`src/upgrade_emblem.py`, final
   `PathfinderEyeRune`): geometric symbol design in the language of the shipped
   Eldar upgrade glyphs (ring, split spear-point rune, incised tail fang, sharp
   eye with iris). v2 fused the tail into the ring and cleaned the cuts.

## 5. Honest quality assessment

**RangerHero** (see `previews/compare_RangerHero_vs_originals.png` and
`previews/ui_scale_mock.png`):

- Strengths: matches the format and two-tone cut-paper language; silhouette
  reads at 32-48 px (bun, pointed ear, lock, profile, eye); cleaner curves and
  more deliberate negative shapes than the old mod Pathfinder icon; includes
  Aeldari identity details from the actual model render (topknot, side lock,
  pointed ear, forehead rune-stone, cheek paint, high collar).
- Weaknesses: still more regular/geometric than the shipped artists' slightly
  irregular hand-inked contours; collar/lock area is denser than vanilla
  portraits; the eye is a little more "illustrative" than the harsher mask-like
  eyes of vanilla Drukhari icons. It is a credible custom icon, not a claim of
  pixel-level parity with Studio/Proxy Studios' originals.
- Compared to the previous mod Pathfinder icon, the face, eye, hair channels
  and armour are markedly more controlled and readable.

**PathfinderEyeRune** (see `previews/compare_PathfinderEyeRune_vs_originals.png`):
strongest match to the originals' geometric glyph style: uniform bold white
shapes, clean negative-space cuts, readable at 32 px. It is a new symbolic
upgrade emblem, not a unit portrait.

## 6. Checks actually run

- `python ArtistTesting/src/ranger_remaster.py` and `.../upgrade_emblem.py` — regenerated finals.
- `python ArtistTesting/tools/audit_outputs.py` — both finals `pass: true`:
  - RangerHero: 160x160 RGBA, alpha 0..255, RGB pure white, 5166 AA pixels,
    coverage 0.4361; DDS 34,368 bytes, flags `0xa1007`, 8 mips, DXT5,
    round-trip alpha mean abs diff 1.059 / max 18.
  - PathfinderEyeRune: coverage 0.1943; DDS identical format; round-trip alpha
    diff 0.492 / max 18.
- `python ArtistTesting/tools/build_sheets.py` — contact sheets and UI mock regenerated and visually inspected.
- DDS header compared field-by-field with vanilla `Eldar/Ranger.dds` — identical structure and byte count.

Not run: in-game loading, live Mods sync, or visual QA inside `Gladius.exe`
(out of scope; no live-sync authorization). No repository files outside
`ArtistTesting/` were changed.

## 7. Practical recommendation for future icons

- Use `ArtistTesting/tools/inkdraw.py` + `render.py` as the base; author on a
  160-unit grid.
- For a character portrait, start from a proven composition (existing icon or
  render) and trace only the silhouette; add **few bold cuts** (one to two full
  hair channels, one eye mask, one jaw line, two plate seams), not thin
  parallel lines.
- Iterate with the 3x preview plus the 48/32 px row; judge at 160 px, not only
  zoomed.
- For tightly modelled units, use the actual model render for landmarks
  (`src/ranger_silhouette.json` was produced by background segmentation at
  660 px, cleaned/morphologically closed, then contour-traced and mapped to
  160). For geometric glyphs/emblems, pure vector authoring is fastest and
  gives the cleanest results.
