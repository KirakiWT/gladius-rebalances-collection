# Gladius project instructions

Read [Documentation/README.md](Documentation/README.md) once for current packages and delivery. Check Git root, branch, revision and existing changes. Keep the pre-edit revision for validation and sync. Preserve unrelated work, vanilla, reference packages, imports and legacy data.

## Investigation
- Confirm IDs, enabled layers, effective values and exclusions. Ask about ambiguous gameplay or approach choices before the affected edit; when several approaches, formats or scope options are plausible, use `question` instead of guessing. Follow the project reference links selectively. Check shipped examples and official docs before targeted symbol searches. Cache evidence per game build.
- From TOOLS_ROOT read README.md → bin/README.md. Pass --repo explicitly. Compare lib/layers.json with the current project. Use the same ordered --root set for inspection, cloning and validation of a given scope. Include all dependencies and only requested optional packages. Inspect competing definitions, extensions, patch counts and shared consumers. The inspector alone does not simulate the loader.
- Inspect via gladius_inspect.py find/unit/weapon/trait. For one consumer of a shared weapon preview gladius_weapon_clone.py first. Apply only the reviewed plan. Follow production, prerequisites, targeting, stacking and expiry. Check EN/RU and avoid duplicating card statistics. For assets verify references, filenames, actual format and affected plus unaffected examples.

## Asset-only edits
- For requests limited to file format/compression, scale, icon or path changes, do not open Blender or Texturing UV/material workflows unless requested. Inspect DDS headers with files/asset_probe.py or a small header check, convert only the requested files, and verify format, dimensions, mip count, alpha and decoded-content preservation.
- Game binaries explicitly recognize DDS DXT1, DXT3 and DXT5; do not assume BC7 or other DX10 formats work without runtime evidence. Confirm the target codec or ask one narrow question if the request is ambiguous.
- When validating changes that include DDS files, pass only changed XML files to gladius_validate.py (it reports .dds paths as unsupported file); check textures with asset_probe.py. Ignore unrelated uncommitted user files such as AGENTS.md line-ending warnings when scoping validation.

## Verification and delivery
- Run gladius_validate.py and gladius_inspect.py diff against the saved base. Read warnings and skipped checks. Check deletions and new files separately. Review the final Git diff. Report static evidence, inference and fresh-game tests separately.
- For gameplay package changes prepare both repository and live Mods copies. Resolve GLADIUS_MODS explicitly and use files/README.md → mirror_sync.py per package. Scope the plan to owned changes, preserve generated assets and verify hashes after copying. No live sync for documentation alone. If a location, deployment permission or runtime is unavailable report the pending step. Never deploy intermediate files.
- Follow Documentation/README.md for delivery. Publish to main only when authorized. Otherwise provide the changed paths in a ZIP plus a deletion list. Never push unrelated changes.

For recurring gaps, follow the global proposal rule and TOOLS_ROOT/STANDARDS.md → Tool proposals and acceptance. Use `question` before agent-initiated permanent extensions. Keep project details here and reusable rules in the toolkit.
