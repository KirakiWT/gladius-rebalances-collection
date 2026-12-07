# CHANGELOG — documentation edits

Format: `date | files | change | label/source`. New lines at the end; sources listed below.

2026-11-29…12-03 | all | first version, labels, generator, test results, traps, icons, action order; compaction rounds | `[S]`, `[T]`, `[W]`, `[F]`, user rules
2026-12-04 | all | by user request: whole documentation in English with short labels; code locations, hashes, counts removed; reading split by task (README router, AI_RULES core, ICONS and LOCALIZATION separate); PROJECT_MAP merged into AI_RULES; catalogs 08–13 replaced by generated TAGS.md with described tags only; unverified-only notes dropped; duplicates merged | user instruction
2026-12-04 | ICONS | added concise unit icon styling notes | user-approved icon designs
2026-12-07 | LOCALIZATION | clarified how to remove generated tooltip duplicates and preserve hidden mechanics | `[T]` user-provided in-game tooltips; user instruction

## Sources

`[W]`:
- https://gladiusrelicsofwar.fandom.com/wiki/Modding:Modifiers — effects, rank pairs, condition logic (2026-11-30, from search excerpts)
- https://gladiusrelicsofwar.fandom.com/wiki/Modding — mod location, error log, debug panel, new match
- https://www.gogdb.org/product/1604634952/releasenotes — `set` → `base`, `match="Any"`, extensions without base, `webwayGate`, `startingCity`
- https://steamcommunity.com/app/489630/discussions/0/2259060348498125383/ — update 1.5.4: `.ext`

`[F]`:
- https://steamcommunity.com/app/489630/discussions/0/568165241142182136/ — conflict of two `.ext` with one unit
- https://steamcommunity.com/sharedfiles/filedetails/?id=3129734749 — `.ext` with only the needed block
