# 04. Actions (`<actions>`)

## General
- The tag is the action type (`attack`, `produceUnit`, `genericUnitAbility`, …); type logic is in the engine, XML sets parameters and blocks [S][W].
- Common ability attributes: `name` (localization key), `icon`, `cooldown`, `consumedActionPoints`, `consumedMovement`, `requiredUpgrade`, `passive`, `rank`/`rankMax`, `weaponSlotName` [S].
- Unit service actions `attack`, `move`, `die`, `idle` set animations and sounds in `<model><action/>` [S]. Take paths only from existing samples; do not create resources in `Video`.
- In a unit, `<actions>` follows `<modifiers>`, `<strategyModifiers>` and the model [S].

## Passive abilities
- `passive="1"` applies without a click [S]: `genericUnitAbility` → `beginTargets/selfTarget/areas/area` → `addTrait`.
- A passive without effects keeps `beginTargets/selfTarget` with an empty `areas` [S].
- Per-turn trigger: `quantumShielding` with `perTurnProcessUseConditions` [S]. "Every turn" was not found: do not promise it (TESTED.md).

## Cooldown
`cooldown="N"`; `sharedCooldowns` = shared group cooldown [S]; effect `cooldown` (`add`, `mul`, `max`) changes it [W]; conditions `cooldownAction`/`noCooldownAction`: grep.

## Engine types
- `jumpPack`, `daJump`, `webwayTravel`, `dimensionalCorridor`, `warpJumpGenerator` are built-in movements; the engine may ignore target and range filters [T].
- `target sighted="0"`: the target needs no visibility [W].
- `genericUnitAbility` is not found in buildings, cities, factions of V/A [S].
