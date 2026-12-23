# Gladius 1.19 engine guide

Source: shipped `Documents/English/Modding/ModdingGuide.md`, `ModdingReference.md` and 1.19.0 patch notes. For edits to existing resources, inspect the active XML to select the right node or XPath. XML configures registered engine behavior and AI.

## Loading and patches

- Mods live under `Documents/Proxy Studios/Gladius/Mods` on Windows or `${XDG_CONFIG_HOME:-~/.config}/Proxy Studios/Gladius/Mods` on Linux. Startup log gives the actual user-data path. Each mod mirrors `Data/`; no manifest. Enable and order in Extras → Mods, top enabled mod highest.
- IDs are paths relative to their manager directory, without extension. Preserve case. Highest-priority ordinary asset or full XML wins. Then process matching overrides low→high priority, extensions before patches at equal priority. Existing repo extensions use `Name.xml.ext`; the guide's illustrative example says `Name.ext`. Preserve the existing repo form and check discovery in the log.
- Full XML adds or replaces a resource. Supported extensions deserialize incrementally. A full replacement still receives matching overrides. Both extensions and patches need a full base; absent base warns and skips. Base and extensions remain separate documents with independent deserializer initialization/finalization. Extension attributes stay attributes; repeated weapon blocks continue slot numbering. GUI base components exist before extensions; `Container` resets `addToContent` between documents.
- `Name.xml.patch` has root `patches`. Each child has `xpath` (XPath 1.0); operations run in order, independently against every document loaded so far. XPath positions/predicates are local to each document; late extensions can supersede earlier edits. Pick stable named selectors. Use a union if both scalar forms matter, e.g. `/unit/@productionWeight | /unit/productionWeight`.
- `set`: text payload updates attribute, text, CDATA or element text, keeping element children. `setAttribute`: text payload sets attribute `name` on selected elements. `append`, `insertBefore`, `insertAfter`: copy element children at each match. `remove`: remove selected attributes/nodes, deepest first, never the root.
- Invalid XPath, op/attribute or target type fails with file/op context; zero matches warns and skips. Language and color loaders are custom; skip XPath patches for language files.

```xml
<patches>
  <set xpath="/unit/modifiers/modifier/effects/hitpointsMax/@base">3</set>
</patches>
```

## Gameplay wiring

- `World/` manager folders and roots: Buildings/`building`, Cities/`city`, Factions/`faction`, Features/`feature`, Items/`item`, Traits/`trait`, Units/`unit`, Upgrades/`upgrade`, Weapons/`weapon`. Blueprint roots include `manager`, `cityTypeManager`, `factionManager`, `traitTypeManager`, `unitTypeManager`, `upgradeManager`, `wildlife`, `worldParameters`. Scalar fields can often be attributes or children; structured fields are elements.
- Units link group, model, weapons, modifiers, traits and actions. Weapon `name` references the definition; unit entries can override per-instance settings/model. Action `weaponSlotName` matches unit weapon `slotName`, while the loader assigns numeric slots. Unlock checks can exist on weapon, action, research and producer. New units need an obtain action and text/assets. New buildings need city construction and research wiring. Follow technology layout, costs, prerequisites and effects independently of the Upgrade file. Faction edits may affect starts, cities, actions, research, text, music and presentation.
- [Actions](XML/Actions.md) may inherit from `World/Blueprints/Actions`. Presentation uses `model/action`. Targets choose tiles; areas select recipients. Shapes `Circle`, `Cone`, `Line`, with optional radius bounds. `affects`: `City` (city owning tile), `Player` (target context), `Tile`, `Unit`, `UnitAction` (unit actions), `Weapon` (unit weapons).
- Modifiers group [conditions](XML/Conditions.md) and [effects](XML/Effects.md). Attribute operations include `base/add/mul/min/max` and supported rank variants. Validate recipient and wrapper. Trait types `Buff/Debuff/None`; trait references use `name` with optional `rank` and `requiredUpgrade`. Matching traits can merge. See [events](XML/Traits.md).
- Features combine terrain/resource behavior with models. Items link traits/actions with inventory. Quests use stages, options, selectors, objectives, conditions, modifiers, rewards and resource references. World-generation blueprints configure the existing generator.
- AI uses supported scoring, `strategyModifiers`, production choices, conditions and effects. Verify access, cost, prerequisites and targets before changing scores; test multiple turns.

## Text and assets

- `Core/Languages/{English,Russian}/<Section>.xml` uses named entries. Match section and keys to nearby objects; preserve placeholders, markup, icon names and references. Escape literal markup delimiters as needed. Verify the actual tooltip. New EN/RU entries and removal of unused keys happen together.
- Every object card already displays its system values automatically (cooldown, range/radius, duration, numeric modifiers, properties and traits). General `...Description` text must not repeat those values or property wording; describe only the general purpose or behavior.
- Under `Data/`: `Core` languages/colors/config, `GUI` component trees/effects/labels, `Input` bindings, `Scene/Blueprints` shared scene XML, `Audio/Blueprints` audio XML, `Cinematics` clips/subtitles/blueprints, `Video/Blueprints` render XML. GUI component names may be bound in C++; preserve them.
- Unit icons use two separate asset paths. The regular UI/production icon is `Video/Textures/Icons/Units/<Faction>/<UnitId>.dds` (and the root `<unit icon="...">` references its icon key). The tactical map marker/overlay above an active unit is a separate `Video/Textures/Icons/Overlay/Units/<Faction>/<UnitId>.dds`; if that file is missing, units on the map show `?` even when the root `icon` is set and production-building icons display correctly. Vanilla overlay icons are 30x30 DXT5 DDS with alpha and five mip levels (1504 bytes); copy them from the source mod's `Icons/Overlay` tree or generate matching overlay textures and verify the map marker in-game.
- When copying a unit under a new ID, set `icon` on the root `<unit>` (e.g. `icon="Units/Drukhari/Venom"` for `VenomCopy`), check the icon path and case under `Video/Textures/Icons/Units/`, and also provide the matching `Video/Textures/Icons/Overlay/Units/` marker. Reusing the mesh alone or providing only the regular icon can leave a `?` above the unit.
- `Video/Textures`: DDS, PNG, texture XML, texture extensions. Match dimensions/alpha and usage. `Video/Materials` XML binds shaders, textures and render state; shared edits affect every user. Shaders use SPIR-V `.spv`, fonts TTF/OTF, clips MKV plus subtitles where needed. Audio uses `Audio/Sounds/Cached/*.wav` and `Audio/Sounds/Streamed/*.ogg`; provide requested numbered variants.
- Export unit PNG textures (including Diffuse and SIC) as 8-bit RGBA (32 bits per pixel). Keep opaque alpha where unused and verify the saved PNG (IHDR color type 6). Gladius rejected 24-bit RGB `KrootShaperDiffuse` at `Texture.cpp:251` with `unsupported format (24 bits uncompressed)`.
- `Video/Meshes` MSH/XML, `Video/Animations` ANM/XML. XML source conversion writes binary in place and deletes input. Use a staging copy; ship supported formats. Scene assets require matching bones, animation ranges, scales and references.
- If a unit T-poses while idle, check `model/unit`. For a single clip, set `idleAnimationCount="1"` explicitly and point `idleAnimation` to the exact clip name without its extension (e.g. `Units/Tau/KrootShaperIdle`).
- Portrait framing: smaller `portraitZoomModifier` gives more space, `portraitFocusHeightModifier` shifts focus. Frame still pose/Idle0 with weapons first. Model child `<portraitIdleZoom animation="…" modifier="…"/>` adjusts one clip, easing at the first/last eighth.

## Engine pitfalls

- Do not put tile-dependent unit conditions (`unitsInRange`, etc.) on attributes evaluated for temporary units (upkeep, costs, production hints). `ProduceUnit::getHint` builds a temporary `Unit` on a placeholder `Tile` without a grid index; a positive-range `UnitsInRangeCondition::matchesUnit` reaches `Tile::buildNeighborsInRange` and crashes with an access violation. Keep such conditions out of static traits read by hints; apply the trait on-map through a hidden passive action (`<genericUnitAbility passive="1" visible="0">` with `<addTrait>`) or use a tile-independent condition. Temporary hints hold the world temporary-entity lock, so `Actions::refreshPassiveTraits` skips passive actions there while real on-map units still receive the trait. Check production and building tooltips in game after adding any map-dependent trait.

## Verify and publish

- 1.19 rejects previously tolerated malformed XML. Check the first relevant line in `<user data>/Logs/Gladius.log` and `Gladius.error.log` when present. Check path/case, priorities, patch matches, missing bases and unknown factory types.
- Reload Modified Resources (Ctrl+R by default) for discovered, supported resources and overrides. Restart after discovery/load-order/world-structure changes. Test world generation and starts in fresh games. Back up saves; multiplayer uses identical mods and priority.
- Developer bundle tooling, where shipped: `Resources/Schemas/Patches.xsd`, `ValidateXMLPatches.py` (lxml), `PatchSchemaTests.py` in `Resources/Scripts`. Schema validates patch shape, not XPath matches or gameplay payloads. No comprehensive World schema in 1.19. Engine-source builds can use CTest with `BUILD_TESTS=ON`; optional `BUILD_GUI_TESTS=ON` needs display/Vulkan and checks loader behavior.
- Upload through Mods UI with title, description and preview. Follow shipped `ModdingTerms.md`; ship distributable assets only. Document dependencies/order and test a clean subscribed installation and update.
