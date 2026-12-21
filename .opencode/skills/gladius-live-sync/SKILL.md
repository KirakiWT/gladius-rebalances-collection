---
name: gladius-live-sync
description: Detailed procedure for syncing authorized Gladius repository package changes to live Mods with mirror_sync. Load only when live sync is required and authorized.
metadata:
  opencode/autoinvoke: false
---

# Gladius Live Sync

Load this skill only after the project `AGENTS.md` activation condition applies:
a gameplay package change requires preparing/syncing live Mods copies and that
live sync is authorized or requested. No live sync for documentation alone; never
deploy intermediate files. If authorization, package scope, base revision or
`GLADIUS_MODS` target is unclear, ask via `question` and report the sync as
pending rather than guessing.

Resolve `TOOLS_ROOT` from the process environment (or follow the global rule
if it is missing). Read the canonical references before planning:
- project `AGENTS.md` and `Documentation/README.md` for package layers and delivery;
- `TOOLS_ROOT/files/README.md` for `mirror_sync.py` invariants;
- `TOOLS_ROOT/bin/README.md` if validation is also needed.

## Preconditions

1. Confirm the task authorizes live sync and identify the exact package(s) whose
   repository edits are owned by this task. Do not select a whole mixed working
   tree or sync unrelated uncommitted work.
2. Check Git root, branch, revision and working-tree status. Choose the correct
   pre-edit/task base commit for `--since` (default `HEAD`; when a commit already
   exists, use the same documented base consistently). Preserve unrelated work.
3. Resolve the live root explicitly from `GLADIUS_MODS`; verify both source
   package directory and existing target package directory under it. If the
   location, permission or runtime is unavailable, stop and report pending.
4. Preserve generated live assets and unrelated runtime conversions. No pruning
   or deletion of files not owned by the task.

## Dry-run plan

Run from the repository root with absolute package paths:

```powershell
# Use the pre-edit/task base revision recorded before edits; HEAD only if it is that base.
$rev = '<base-rev>'
$pkg = '<package folder name>'
python -X utf8 "$env:TOOLS_ROOT\files\mirror_sync.py" `
  "$PWD\$pkg" "$env:GLADIUS_MODS\$pkg" --since $rev
```

Add `--untracked` only after checking ownership of every new untracked file
(ignored files stay out). Review every row of the JSON plan:
- expected `copy`/`delete` rows only for task-owned paths;
- source and target SHA-256 values and old/new hashes;
- unexpected empty selection, unrelated edits, live-only divergence or running
  writers are stop conditions; inspect both trees and re-plan.

A plan code (`--apply CODE`) only detects drift; it grants no permission and is
not a substitute for authorization. Never apply an old plan code after files or
the base change.

## Backup and apply

Before replacing/removing existing live files, back up the affected live target
files to an authorized temporary location (for example a ZIP under
`D:\Temp\opencode\`) and record the backup path. Verify resolved paths before
writing anything.

After deployment is authorized, repeat the exact reviewed plan command with
`--apply CODE`, keeping the same selection flags (`--untracked` only if used in
the reviewed plan; add `--delete` only when an owned source file was removed and
deletion is part of the plan). Each copy is atomic, but the batch is not
transactional; on any failure inspect both trees, do not prune and re-plan.

```powershell
# Keep --untracked only if the reviewed plan used it; add --delete only for an owned removed file.
python -X utf8 "$env:TOOLS_ROOT\files\mirror_sync.py" `
  "$PWD\$pkg" "$env:GLADIUS_MODS\$pkg" --since $rev --apply <PLAN_CODE>
```

Use `--verify` on a repeat of the plan only when every selected row is expected
to be `same`; combining it with `--apply`, an empty selection or any differing row
fails verification.

## Verify and report

- Compare SHA-256 of every copied/updated source and live file; record any
  mismatch and investigate before reporting.
- Inspect representative changed live values/paths and confirm generated assets
  and unrelated runtime conversions remain untouched.
- Re-run the dry-run with the same selection flags and verify no pending `copy`
  rows remain (`same` for synced paths); inspect unexpected rows rather than
  ignoring them.
- Report package(s), synced paths, source/target hashes (or mismatch evidence),
  backup archive path, repeated-plan result, any pending step and any runtime or
  game validation that was not performed. Offer consent-gated runtime validation
  separately via `question` when it is the remaining meaningful check.
