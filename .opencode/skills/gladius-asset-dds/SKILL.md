---
name: gladius-asset-dds
description: Detailed procedure for Gladius technical asset inspection or modification (DDS format, compression, scale, icon or path). Load only for technical asset work, not material/texture generation.
metadata:
  opencode/autoinvoke: false
---

# Gladius Asset / DDS Technical Edits

Load this skill only after the project `AGENTS.md` activation condition applies:
the request is limited to technical inspection or modification of asset file
format/compression, scale, icon or path (including read-only DDS header/parameter
checks).
Do not load it for material/texture redesign, generated images, UV/atlas work or
upscale workflows; those belong to the `texturing-workflow` skill. If unsure
whether the request is a technical conversion/inspection or material/texture
redesign, or if wording such as "compression", "packing" or "quality" could mean
codec vs UV repack/resolution/content redesign, ask one narrow question via
`question` first. Do not open Blender or Texturing UV/material workflows unless
requested.

## Format and probe

Resolve `TOOLS_ROOT` from the process environment (or follow the global rule
if it is missing). Read `TOOLS_ROOT/files/README.md` and
`TOOLS_ROOT/bin/README.md` for current tool usage. Inspect files before changing
them with `asset_probe.py` (read-only JSON lines for supported images, SHA-256,
dimensions, channel extrema, 8-bit means and DDS header metadata):

```powershell
& $env:COMFY_PYTHON -X utf8 "$env:TOOLS_ROOT\files\asset_probe.py" "<file-or-folder>"
```

- It decodes the top image; declared mip counts do not validate the mip chain or
  engine support. Exit `1` means at least one error; exit `2` means no matching
  files. If required header fields are absent, use a small header/parser check,
  never dump binary content.
- Record actual format, width/height, mip count, alpha/channel behavior and codec.
- Game binaries explicitly recognize **DDS DXT1, DXT3 and DXT5**. Do not assume
  BC7 or other DX10 formats work without runtime evidence. Confirm the target
  codec or ask one narrow question if the request is ambiguous.
- For a simple technical operation, perform only the requested minimal conversion
  on the requested files. Preserve original files unless replacement was
  requested; never touch unrelated assets. Do not extrapolate a target codec,
  resize mode or content redesign from vague wording.

## Verify preservation

- Verify output format, dimensions, mip count, channels/alpha and decoded-content
  preservation against the pre-edit files. Use `asset_probe.py` on changed and
  unaffected sample files and compare hashes/channel statistics as appropriate.
- Constant channels and equal hashes warrant comparison with the source; never
  infer material or image correctness from dimensions alone. For lossy DCT
  recompression, state the measured differences and any expected loss honestly.
- If the task is actually a material/texture redesign rather than technical
  conversion, stop and report that distinction instead of running a texture
  generation workflow.

## Validation and reporting

For icon, overlay, path or unit-asset changes, explicitly inspect related
`Overlay` assets and icon references in addition to the primary texture. Remember
that `gladius_validate.py` checks XML and references only, not DDS pixels or
overlay completeness: probe the DDS files with `asset_probe.py` and verify that
both icon and overlay paths exist for affected units and remain intact for
unaffected examples.

Pass only changed XML files to `gladius_validate.py`; it reports `.dds` paths as
unsupported file, so validate textures with `asset_probe.py` instead. Use the same
ordered `--root` set as project `AGENTS.md` says for the affected scope, plus
`git diff --check` and a scoped `git status` review. Ignore unrelated uncommitted
user files such as `AGENTS.md` line-ending warnings when scoping validation.

```powershell
# Repeat --root in the same ordered scope as project AGENTS.md (vanilla lowest priority).
python -X utf8 "$env:TOOLS_ROOT\bin\gladius_validate.py" --repo "$PWD" `
  --root '<root-1>' --root '<root-2>' --files '<changed XML files only>'
```

Report changed asset paths, format/codec/dimensions/mips/alpha, preservation
evidence (hashes or decoded comparison), affected and unaffected examples checked,
checks run and any runtime/game behavior still unverified. Static checks and
headers cannot prove engine runtime support; offer a consent-gated game/runtime
check via `question` when it is the remaining meaningful validation.
