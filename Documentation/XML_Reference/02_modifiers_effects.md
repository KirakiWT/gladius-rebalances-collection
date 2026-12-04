# 02. Modifiers and effects

```xml
<modifiers>
  <modifier visible="0" requiredUpgrade="Faction/Tech">
    <conditions> … </conditions>   <!-- optional -->
    <effects>    … </effects>
  </modifier>
</modifiers>
```

- `visible="0"` is on almost all service modifiers (base stats) [S].
- `requiredUpgrade`: the modifier applies once the technology is researched [S].
- `randomEffects count="N"` instead of `effects`: random choice of N effects [S].
- Containers and events (`modifiers`, `strategyModifiers`, `perTurnModifiers`, `on…`): TAGS.md.

## Value attributes

| Attribute | Meaning |
|---|---|
| `base` | base value; replaced the deprecated `set` [W] |
| `set` | deprecated in favor of `base`; does not override `add` [W]; present in AIO [S] |
| `add` | increment (negative = subtract) [W] |
| `mul` | percent of base; all `mul` sum: `+0.5` and `-0.5` give zero [W] |
| `min` / `max` | lower / upper bound; one may be given [W] |
| `addMin`+`addMax`, `mulMin`+`mulMax`, `minMin`+`minMax` | value depends on rank (hero abilities) [W] |

## Ranks
A trait sets `rankMax`, an effect a Min/Max pair [S]. An ability granting such a trait holds `rank="-1" rankMax="N"` [S]. Min may exceed Max: `addMin="-2" addMax="-6"` [S]; when editing keep the intended direction of change across ranks. `addUnit` accepts `levelMin`/`levelMax` [S].

## Action effects
`addTrait`, `removeTrait`, `addFeature`, `removeFeature`, `addUnit`, `removeUnit`, `changePlayer`, `foundCity`, `processUse`, `consumeResources`, `reveal`, `effect`: see TAGS.md and grep.
- `addTrait duration="N"` = temporary trait, no `duration` = permanent [S].
- `removeFeature` + `addFeature` of different names [S]; a same-name pair: TESTED.md.
- `effect` (`blueprint`, `bone`, `position`) = visual effect [S].
- Cost and upkeep are modified by traits and technologies [W].
