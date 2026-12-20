# Gladius Project Instructions

## Project scope
- Read [Documentation/README.md](Documentation/README.md) for active packages and workflow. Open other references as needed. Preserve vanilla references and legacy packages unless explicitly requested.
- For stylized text / text-logo requests use the protected ComfyUI generator via `D:\AI\ToolsForUse\ComfyUI\Stylized_Texts.md` (route: `D:\AI\ToolsForUse\README.md` → `ComfyUI\README.md` → `Stylized_Texts.md`); do not rebuild or edit the canonical workflow.
- For ComfyUI workflows read `D:\AI\ToolsForUse\ComfyUI\Approved_Workflows.md` before creating/editing/deleting/reusing workflows and follow its policy (permanent approved workflows cannot be deleted; changes only after user confirmation via `question` + `approved_workflows.py update`; ask via `question` before promoting).
- ToolsForUse: existing verified tools, templates, approved snapshots, tests and docs are stable — do not overwrite, rewrite or restructure them without explicit user permission; new tasks use new files/tools or separate versions. For toolkit extension read `D:\AI\ToolsForUse\STANDARDS.md`, follow the general→specific link tree, update `meta\catalog.json` and run `meta\verify_toolkit.py`; fix an existing tool only after confirming a concrete defect with the user, with tests and a focused regression check.

## Investigation
- Verify the requested outcome against active IDs and effective values. If a mismatch leaves materially different gameplay choices, use `question` before the affected edit. Explain the difference and recommend an option. Ask in chat if the tool is unavailable. Continue independent work.
- For Gladius edits, inspect with `D:\AI\ToolsForUse\bin\gladius_inspect.py` (`unit`, `weapon`, `trait`, `--traits`, `diff`); use `gladius_weapon_clone.py --apply` for unit-specific copies of shared weapons; after edits run `gladius_validate.py` and `gladius_inspect.py diff` (route: `D:\AI\ToolsForUse\bin\README.md`).
- Search relevant directories once per related batch. Reuse valid evidence. Consult official documents and shipped XML before targeted disassembly. Reuse cached symbols instead of reparsing Gladius.pdb.

## Validation
- Check intended and unaffected cases against the latest request. Follow the project verification steps and review the final diff. Separate documented, inferred and in-game results.

## Implementation and delivery
- Preserve unrelated work. Do not deploy intermediate changes. Follow project delivery instructions. Publish changes to `main`.
- For every Gladius change, update both the repository package and its live copy in the game's `Mods` folder (`C:\Users\Tinacia\Documents\Proxy Studios\Gladius\Mods\<package>`); mirror added, modified, and deleted files, verify copied hashes, and leave unrelated or engine-generated files untouched.
