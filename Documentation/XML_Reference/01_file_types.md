# 01. File types and references

## Roots and folders (`Data/World/<Folder>/`)
`Units` (`unit`), `Weapons` (`weapon`), `Traits` (`trait`), `Upgrades` (`upgrade`, technology), `Buildings` (`building`), `Cities` (`city`, city type), `Factions` (`faction`: resources, music, starting units, quests, actions), `Features` (`feature`: tile object: territory, resource, ruins), `Items` (`item`: hero item, original only), `Blueprints` (managers, shared values).

## Names and references
- Object name = path inside the folder without `.xml`: `Traits/<Faction>/<Name>.xml` → `<Faction>/<Name>`. References by name: `<addTrait name="…"/>`, `<produceUnit unit="…"/>` [S].
- Abilities (`genericUnitAbility`, `useWeapon`, …) have no files: `name` in the unit's `<actions>` is both identity and localization key [S].
- `requiredUpgrade="Name"` on an element: it works once the technology is researched [S].
- A reference to a missing object is a common crash cause.

## Extension `.xml.ext`
- `Name.xml.ext` loads after and together with `Name.xml`; do not copy base values [W]. Without a base file it gives a warning, not an error [W].
- Samples: `*.xml.ext` in D and S [S].
- Write only the needed block in an extension (e.g. `actions` for a building) to avoid conflicts with other mods [F]. Two extensions adding a unit with the same name may prevent launch [F].

## Managers (`World/Blueprints`)
`UnitTypeManager.xml`: `defaultModifiers` = unit defaults. `TraitTypeManager`, `UpgradeManager`: `fallback="Missing"` = fallback object. `FactionManager.xml`: color palettes. `WorldParameters.xml`, `WorldGenerator/`: world parameters [S].

## Mod location and content
- `Documents/Proxy Studios/Gladius/Mods/<mod>/Data/` (Linux: `~/.config/Proxy Studios/Gladius/Mods/<mod>/Data/`); files replacing the original repeat its hierarchy [W].
- `Data`: `Audio`, `Cinematics`, `Core` (texts), `GUI`, `Scene`, `Video` (icons, textures, models, animations), `World` [W].
- `Preview.png`/`.jpg`: thumbnail up to 1 MB; `SteamID.txt` appears after a Workshop upload [W].
