# AI_RULES

Always apply.

## 1. Documentation is locked
Do not change `Documentation/` without the user's explicit instruction in the current conversation, even if you find an error: propose the change as a "Documentation proposal" (file, point, label, source) and wait. Procedure: DOC_RULES.md.

## 2. Source of truth (highest first)
1. The user's in-game test result.
2. XML of the mod being worked on.
3. Samples in AllInOne (A) and vanilla (V).
4. This documentation: says where to look, never replaces XML.
5. `[W]`, then `[F]`: hints; verify via 2–3 and name the source.

Not truth: `.md` inside mods and the repository root, old chats, memory of "how it is usually done". Files in D and S do not prove a construct is valid.

## 3. No invention
- Use a tag, attribute, value or structure only if V or A has a sample of the same object type and context; find it by search and cite it in the reply as `path:line`.
- No sample: do not implement; say so; offer options or an isolated, labeled experiment.
- Do not invent animations, sounds, icons, models, technologies, traits; verify each reference by search.
- Any claim about engine behavior needs a label.
- If, after checking XML, interpretations remain that differ in game, ask a short question before the disputed edit (options and difference for the player); meanwhile do the independent items.

## 4. Honest report
- Status per item: done (files, places) / partial (what remains) / not done (reason) / no sample or needs an in-game test.
- "Checked in XML" (syntax, references, coverage) is not "checked in game". Do not say works/fixed/verified without an in-game test.
- Never claim an edit that is not in the files, call unrun things verified, or hide a deviation from the request or an engine limit by presenting a workaround as a solution.

## 5. Scope
- Before editing, find all occurrences of the object across layers and factions, exceptions included; apply uniformly or list the skipped.
- Before deleting or replacing, find all uses (references, conditions, localization): what else loses an effect, trait, visual layer or key.
- Change only what was asked; propose neighboring improvements. Check the final diff against the request item by item.

## 6. Boundaries
Do not read or change Video, models, animations, meshes (XML in `meshes/animations` are model files). V is read-only. Do not read or change outdated or foreign mods unless the task names them.

## 7. Numbers
Compute cost, upkeep, damage from the base through modifiers and match settings (speed, upkeep rate). The user's target number outranks calculation: fit the construct to the target, not the formula or target to the result.

## 8. Rollback and experiments
- Rollback = return to the last state the user named as working; diff against it, not against memory.
- Isolate an experiment (remove the old mechanic for the test) and label it; after confirmation carry over only the logic, not the test scaffolding.
- Two failed approaches in a row: stop, list confirmed and unconfirmed facts, propose another direction.

## 9. Delivery and reply
- Commit to `main` only on the user's explicit instruction, otherwise an archive (WORKFLOW §6). If GitHub write is unavailable, say so and give the archive.
- Localization: RU and EN as a pair (LOCALIZATION.md).
- Reply briefly, without restating the rules; name a missing sample or data at once.

## Repository map
Layers: **V** = `ORIGINAL VANILLA FILES/World` (original game data, read-only); **A** = `Faction Reworks All-In-One Fixed + Eradication Integrated/Data/World` (base mod AIO: samples and balance baseline); **D** = `Chaos Demons Faction Rework [FRAIO Integration]/Data/World` (working Chaos Daemons mod on top of A); **S** = `Faction Reworks - Suppressive Neutrals Addon/Data/World`. `NeutralsPackReference`: neutrals reference.

Do not touch unless the task names them: `Chaos Demons Faction [FRAIO Integration]` (outdated), `Chaos Demons Faction ORIGINAL REF`, `*IMPORT*`, `*Waiting To Import`, `Fallen Battle Sisters for Chaos`.

Mod layout: `Data/{Core,World,Video,Scene,Audio}`; World = game objects, Core/Languages = texts, Video = resources (do not change). The game loads the original, mods on top; `*.xml.ext` extends the same-name file (XML_Reference/01). Chaos Daemons is a separate faction on top of A: not a replacement of A and not Chaos Space Marines from A.
