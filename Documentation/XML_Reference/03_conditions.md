# 03. Conditions

## Structure
`<conditions>` sits inside a modifier, `target`, ability or quest. Groups by checked object: `unit`, `tile`, `player`, `building`, `encounter`, `weapon`, `quests` [S].

```xml
<conditions>
  <unit>
    <allied/>
  </unit>
</conditions>
```

## Logic
- Several conditions in a block: all must hold (AND) [W].
- `match="Any"` on the block or a group (`unit`, `tile`, …): one is enough (OR); default `match="All"` [W].
- `noX` tags negate (`noTrait`, `noFeature`, `noUnit`, `noType`, `noFaction`) [S].

## `unitsInRange`
- Form `<unitsInRange count="N" range="R">` with child filters (`enemy`, `allied`, `trait`, `noTrait`, `type`) [S].
- `count="0" range="999"` = "none such on the map" [S].
- Do not use conditions that require a unit on the map in hire cost or upkeep: crash [T]; move them into a trait of the unit on the field.
