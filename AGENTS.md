# Gladius project instructions

## Project context

- Read `Documentation/README.md` once for packages, layers and delivery. Before edits check Git root, branch and working tree. Save the base revision for validation/sync. Preserve vanilla, references, imports and legacy data.
- Consult toolkit `$env:TOOLS_ROOT\bin\README.md`; toolkit CLIs live under `$env:TOOLS_ROOT\bin\`, shared helpers under `$env:TOOLS_ROOT\lib\`. Pass `--repo` before subcommands. Compare `$env:TOOLS_ROOT\lib\layers.json` with the project. Use identical ordered `--root` arguments for inspection, cloning and validation, including dependencies and only requested optional packages.

## Gameplay and layers

- Confirm IDs, enabled layers, effective values, exclusions, competing definitions, extensions, patch counts and shared consumers. Use `gladius_inspect.py` (find/unit/weapon/trait); it cannot simulate the loader and does not apply `.xml.ext`/`.xml.patch` overrides (it lists them as explicit overrides). For single-consumer changes to shared weapons, preview `gladius_weapon_clone.py` and apply only the reviewed plan.
- Trace production, prerequisites, targeting, stacking and expiry. Record baseline, formula and effective result for relative changes. Exclude template behavior conflicting with explicit purpose or exclusions. Align EN/RU without repeating card stats. The game card already generates cooldown, range/radius, action and movement use, charges, cost and weapon stats: descriptions explain what the thing does and never restate those numbers. Keep effect magnitudes and durations.
- Check shipped examples/docs first. For consequential unresolved behavior, investigate `Gladius.exe` PDB symbols/disassembly via `TOOLS_ROOT`. Record mechanism and evidence.

## Balance request conventions

- In user requests, «базовое хп» / base HP means total base hit points for the whole squad, not per-model `hitpointsMax`. Convert the requested squad total to per-model `hitpointsMax base` by dividing by the unit `<group size>` (for example, 20 total HP for 4 models -> `base="5.0"`) and account for known squad HP modifiers. Use per-model HP only when the user explicitly asks for «хп на один юнит» / HP per model.
- Before applying any unusual or extreme balance value, calculate the effective unit result (per-model value × group size × modifiers), compare it with neighboring units and ask the user first if the literal request would produce an absurd total. Record baseline, formula and effective result in the report.

## Asset workflows

- Load `gladius-asset-dds` before technical asset-only tasks (format, compression, scale, icons, paths), including read-only DDS checks. Clarify ambiguity with texture/material work per global rules. Avoid Blender and UV/material workflows unless requested.
- Verify references, filenames and actual formats with relevant checks including `asset_probe.py`.

## Validation

- For XML/gameplay changes, run `gladius_validate.py` (scoped to changed XML with `--files`) and `gladius_inspect.py diff` against the saved base with full ordered roots. Patch XPath matches are checked only when `lxml` is available; otherwise the validator warns and reports no match verification. Isolate task files and review unrelated changes/warnings separately. Check additions, deletions and final Git diff. Distinguish static findings, inference and fresh-game tests.
- Keep inspection and validation output bounded: write full JSON/XML/diffs to the task temp directory and read only changed IDs, counts, warning summaries and bounded samples. Filter long icon, consumer and localization lists; do not echo full language files. Reuse saved scan/export/validation artifacts instead of rerunning unchanged checks, and batch checks at logical checkpoints.
- For DDS/icon/overlay changes, follow `gladius-asset-dds` and verify formats and assets with `asset_probe.py`; `gladius_validate.py` reports `.dds` paths as unsupported when passed via `--files` and otherwise does not select non-XML changes. Verify both `Icons/Units` and `Icons/Overlay` paths where relevant.
- Validate localization containing raw `<string .../>` via Gladius validator or targeted regex. ElementTree may reject it.
- Missing vanilla Video textures can explain vanilla Actions/Weapons icon warnings. Verify custom icons and all other references.

## Delivery and live sync

- Follow `Documentation/README.md`. Publish `main` only if authorized. Otherwise ZIP changed/added repository paths and list deletions. Include task-created root ZIPs in commits. Never commit or push unrelated changes.
- Before staging check `git status --porcelain`. Stage only owned changes. Verify proposed commit contents with `git diff --cached` in the commit index before committing. Verify commit, index and working tree against initial state, preserving unrelated staged and unstaged hunks even within mixed files.
- Gameplay edits never imply live sync. For deployable changes without authorization, report pending Mods sync and offer it. Clarify uncertain authorization, target or scope before proceeding. Once authorized, load `gladius-live-sync` before planning, backup or execution. Include `mirror_sync` verification.

## Live testing

- Load hidden skill `gladius-live-testing` only when the user explicitly activates it with «Работай в режиме живой тестировки» (or an unambiguous equivalent) and wants the running game driven for QA. It stays inactive otherwise.
- The phrase authorizes UI automation of the game, not save overwrites, settings/mods changes, multiplayer or closing unrelated apps; those still need explicit consent via `question`. Verify the live Mods match the revision under test, protect saves and keep screenshots to a single display.

## Response style

- Always end every response with the word «Мяу.»
