# WORKFLOW

## 1. Parse
Split the request into numbered items; identify the mod and layer. Check the current HEAD and name it in the report; keep previously agreed edits. Name any dependency on unverified behavior before starting.

## 2. Search and trace
- Find active definitions by internal name in all layers, including `*.xml.ext`.
- Follow the chain technology → unit/building → action → weapon/trait/effect → localization: editing one link often requires editing its neighbors.
- For each new construct find a sample (grep V/A; XML_Reference/TAGS.md lists described tags) and check PITFALLS.md and XML_Reference/TESTED.md.

## 3. Edit
Minimal and uniform; list all instances before editing; RU and EN in parallel. In `<actions>` order `produceUnit` and abilities as the buttons should appear; keep similar buttons together and check their order in game.

## 4. Static check
1. XML parses with a strict parser (some original and AIO files fail it; compare with the original state).
2. New references (`name=`, `unit=`, `requiredUpgrade=`, keys) point to existing objects.
3. Localization keys exist in RU and EN; keys of removed objects are removed.
4. All listed instances are handled or named as skipped; no stray changes in the diff.
5. Numbers recomputed from the base (AI_RULES §7).

Icons and DDS: ICONS.md.

## 5. Report
Deviations from the request first. Per item: status (AI_RULES §4), `path:line`, sample, what to check in game.

## 6. Delivery
Commit: per AI_RULES §9; name the commit in the report. Otherwise a `.zip`: only changed and added files with repository paths; deleted ones listed in the report. Name = purpose + date. A new archive of the same task holds the accumulated result unless told otherwise.

## 7. In-game test
- After changing Features, traits, technologies start a new match: part of the world data lives in saves [W].
- Error log: `Documents/Proxy Studios/Gladius/Logs/Gladius.error.log` [W]. On a crash start from the first loader error (resource, file, node) and find the cause in XML; do not substitute a "similar" mechanic without a sample.
- Debug panel (`Ctrl+D`, single player) resets cooldowns, adds and removes Features [W]. `General/TerminateWithDisableMods` in `Game.xml` controls auto-disabling mods after a crash [W].
- The test result is the main fact; after two failures see AI_RULES §8.
