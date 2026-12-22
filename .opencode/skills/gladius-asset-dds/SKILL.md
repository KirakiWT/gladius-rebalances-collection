---
name: gladius-asset-dds
description: Detailed procedure for Gladius technical asset inspection or modification (DDS format, compression, scale, icon or path). Load only for technical asset work, not material/texture generation.
metadata:
  opencode/autoinvoke: false
---

# Gladius Asset / DDS Technical Edits

Activation: after project `AGENTS.md` condition applies — requests limited to
technical inspection/modification of asset format/compression (codec), scale,
icon or path, including read-only DDS header/parameter checks. Not for
material/texture redesign, generated images, UV/atlas or upscale workflows
(use `texturing-workflow`). If unsure whether this is technical conversion or
material/texture redesign — or wording such as "compression", "packing" or
"quality" could mean codec vs UV repack/resolution/content redesign — ask one
narrow question via `question` first. Unless requested, do not open Blender or
Texturing UV/material workflows.

## Format and probe

Resolve `TOOLS_ROOT` from the process environment (or follow the global rule if
missing). Read `$env:TOOLS_ROOT\files\README.md` and `$env:TOOLS_ROOT\bin\README.md`
for current tool usage. Probe files before changing them:

```powershell
& $env:COMFY_PYTHON -X utf8 "$env:TOOLS_ROOT\files\asset_probe.py" "<file-or-folder>"
```

- `asset_probe.py` decodes the top image; declared mip counts do not validate
  the mip chain or engine support. Exit `1` means at least one error; `2` means
  no matching files. If required header fields are absent, use a small
  header/parser check — never dump binary content.
- Record actual format, width/height, mip count, alpha/channel behavior and codec.
- Game binaries explicitly recognize **DDS DXT1, DXT3 and DXT5**. Do not assume
  BC7 or other DX10 formats work without runtime evidence. Confirm the target
  codec or ask one narrow question if ambiguous.
- For simple technical operations do only the requested minimal conversion on
  requested files. Preserve originals unless replacement was requested; never
  touch unrelated assets. Do not extrapolate target codec, resize mode or
  content redesign from vague wording.

## Verify preservation

- Verify output format, dimensions, mip count, channels/alpha and decoded-content
  preservation against pre-edit files. Probe changed and unaffected samples with
  `asset_probe.py`; compare hashes/channel statistics as appropriate.
- Constant channels and equal hashes warrant comparison with the source; never
  infer material/image correctness from dimensions alone. For lossy DCT
  recompression state measured differences and expected loss honestly.
- If the task is actually material/texture redesign rather than technical
  conversion, stop and report the distinction instead of running a texture
  generation workflow.

## Validation and reporting

For icon, overlay, path or unit-asset changes, explicitly inspect related
`Overlay` assets and icon references in addition to the primary texture.
`gladius_validate.py` checks XML/references only, not DDS pixels or overlay
completeness: probe DDS files with `asset_probe.py` and verify both icon and
overlay paths exist for affected units and remain intact for unaffected examples.

Pass only changed XML files to `gladius_validate.py`; `.dds` paths passed via
`--files` are reported as unsupported (without `--files`, non-XML changes are
not selected), so validate textures with `asset_probe.py`. Patch XPath matches
are verified only when `lxml` is available; otherwise the validator warns. Use
the same ordered `--root` set as project `AGENTS.md` for the affected scope,
plus `git diff --check` and scoped `git status` review. Ignore unrelated
uncommitted user files such as `AGENTS.md` line-ending warnings when scoping
validation.

```powershell
# Repeat --root in the same ordered scope as project AGENTS.md (vanilla lowest priority).
python -X utf8 "$env:TOOLS_ROOT\bin\gladius_validate.py" --repo "$PWD" `
  --root '<root-1>' --root '<root-2>' --files '<changed XML files only>'
```

Report changed asset paths, format/codec/dimensions/mips/alpha, preservation
evidence (hashes or decoded comparison), affected/unaffected examples checked,
checks run and runtime/game behavior still unverified. Static checks and headers
cannot prove engine runtime support; offer a consent-gated game/runtime check via
`question` when it is the remaining meaningful validation.
