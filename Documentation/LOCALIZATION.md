# LOCALIZATION — game texts

Format `Data/Core/Languages/<Language>/<Section>.xml`:

```xml
<language>
  <entry name="Faction/Object" value="Name"/>
  <entry name="Faction/ObjectDescription" value="…"/>
  <entry name="Faction/ObjectFlavor" value="…"/>
</language>
```

Samples: `ORIGINAL VANILLA FILES/Core/Languages/English/`.

- Key = object name; `Description` = short description, `Flavor` = lore. Section by type: `Actions`, `Traits`, `Upgrades`, `Units`, `Buildings`, `Weapons`, `Features`. The same key in different sections is allowed [S].
- A unit's name in tooltips comes from `Units.xml`, where the key may reference `Buildings.xml` [S]. A new unit-building (HQ) needs both: only `Buildings.xml` gave "?" [T].
- A value may reference a key: `value="<string name='Section/Key'/>"`; a raw tag inside `value` fails the strict parser but the game accepts it [S]. References resolve after all mods' language files load [W].
- Inside `value` only single quotes; `&amp;`, `&quot;` are not used in the original [S].
- Language list: `Languages.xml`.
- A new element without `Description`/`Flavor` crashes in the compendium [W].

## Rules
1. RU and EN as a pair, check keys; add keys for a new object, remove unused keys of a deleted one.
2. Short game-style text: no report wording, implementation notes or calculations. When in doubt, shorten.
3. Do not write or duplicate stats from the overlay's standard auto-cards in `Description` [T]. Numbers the overlay does not show but the player needs: check against XML.
4. Do not carry over lore or names of other factions.
