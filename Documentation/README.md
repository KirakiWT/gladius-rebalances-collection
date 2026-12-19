# Gladius 1.19 modding

**Read this file first.** Open [ENGINE](ENGINE.md) or one XML catalog only for the task at hand. Game code (including shipped XML) and the official documentation for the target version are authoritative technical sources. The official guide, reference and patch notes can establish supported syntax and behavior on their own. Current mod XML shows configured behavior, and runtime tests show actual results.

## Repository layers

| Layer | Package root |
|---|---|
| V, read-only vanilla | `ORIGINAL VANILLA FILES` |
| A, all vanilla faction edits (including Chaos Space Marines) | `Faction Reworks All-In-One Continued - Decimation Update` |
| D, Chaos Daemons only, depends on A | `Chaos Demons Faction Rework [FRAIO Integration]` |
| I, item add-on | `Faction Reworks More Items and Artifacts Integration` |
| S, only when requested | `Faction Reworks - Suppressive Neutrals Addon` |

V stores folders directly. Mods use `Data/`. D is a separate faction. `NeutralsPackReference` is read-only reference. Leave legacy daemon packages, imports and other mods outside scope unless named. Inspect art paths and references as needed. Change models, animations, meshes, video or other assets only when requested.

## Edit, verify, deliver

1. Check the revision and local changes. Match the latest intended outcome to the active ID, load order, extensions and patches. If a mistaken premise changes the choice, clarify it before editing.
2. Trace prerequisites → availability → action → recipient → effect. Verify support in the official reference or shipped XML for that context. Check shared consumers before widening scope. Flag unsupported behavior before substituting a different mechanic.
3. For similar edits, verify one representative case before applying the pattern. Recalculate effective values with stacking and unlocks. Check who is affected, who is excluded, duration and expiry. Keep EN/RU descriptions aligned with actual behavior, and do not duplicate values or properties already shown by the object card (see [ENGINE](ENGINE.md#text-and-assets)).
4. Parse changed XML and check references, patch match counts, localization, coverage and diff. Test loading and both affected and unaffected cases in a fresh game where possible. Diagnose the first relevant loader error. Record untested behavior and a short reproduction step.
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
