# Gladius 1.19 modding

**Read this file first.** Open [ENGINE](ENGINE.md) or one XML catalog only for the task at hand. Technical sources: the game's `Documents/English/Modding/{ModdingGuide,ModdingReference}.md`, the 1.19.0 patch notes, and current shipped XML. The catalog is a lookup index. Check exact object, parent and attributes in shipped data. Current mod XML shows configured behavior, and runtime tests show actual behavior.

## Repository layers

| Layer | Package root |
|---|---|
| V, read-only vanilla | `ORIGINAL VANILLA FILES` |
| A, all vanilla faction edits (including Chaos Space Marines) | `Faction Reworks All-In-One Fixed + Eradication Integrated` |
| D, Chaos Daemons only, depends on A | `Chaos Demons Faction Rework [FRAIO Integration]` |
| S, only when requested | `Faction Reworks - Suppressive Neutrals Addon` |

V stores folders directly. Mods use `Data/`. D is a separate faction. `NeutralsPackReference` is read-only reference. Leave legacy daemon packages, imports and other mods outside scope unless named. Inspect art paths and references as needed. Change models, animations, meshes, video or other assets only when requested.

## Edit, verify, deliver

1. Check current base and preserve existing changes. Find the internal ID in active layers, including full XML, extensions and patches. Trace faction/research → production or construction → object → action/weapon/trait → texts and assets. Search all consumers before deleting or changing shared data.
2. Follow a current vanilla example of the same type and context. If only a catalog entry exists, report the gap. Keep edits minimal. Ask about ambiguous outcomes with material gameplay differences and continue independent work.
3. Recalculate requested effective stats from base, modifiers and relevant settings. Check the exact requested target. Keep EN/RU keys in sync. In descriptions retain purpose and exceptions missing from generated tooltips.
4. Parse changed XML, check references, patch matches, localization keys, coverage and diff. Then test load and the mechanic in a fresh game where possible. Label results as static or in-game. Diagnose the first relevant loader error.
5. Follow the user's delivery instructions. Push to `main` when authorized. Otherwise provide a ZIP of changed/added files with repository paths and list deletions. Report commit or archive, deviations, and checks actually run.

## Load on demand

| Need | Read |
|---|---|
| Loading, XPath, gameplay wiring, text, assets, tests | [ENGINE](ENGINE.md) |
| Action tags | [Actions](XML/Actions.md) |
| Effects by recipient and type | [Effects](XML/Effects.md) |
| Conditions by wrapper | [Conditions](XML/Conditions.md) |
| Trait event hooks | [Traits](XML/Traits.md) |

Edit this documentation on explicit request. Prefer one home for each rule. Record source/version and keep game observations distinct from XML evidence.
