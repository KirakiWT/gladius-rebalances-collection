# 05. Targets and areas

## Target blocks
- `beginTargets`: targets at application: `selfTarget` (bearer), `target` (chosen) [S].
- `endTargets`: targets at the end point (jumps, passages) [S].
- In a weapon, `target` sits directly in `weapon` [S].
- `target` attributes: `rangeMax`, `rangeMin`, `range`, `lineOfSight`, `sighted`; inside: `conditions` (target filter), `areas` [S].

## Areas (`areas/area`)

```xml
<selfTarget>
  <areas>
    <area affects="Tile" radius="1" excludeRadius="0">
      <modifiers><modifier><effects> … </effects></modifier></modifiers>
    </area>
  </areas>
</selfTarget>
```

- `affects`: `Unit`, `Tile`, `City`, `UnitAction`, `Player` [S].
- `radius`: radius in tiles [S]. `excludeRadius`: `0`, `1`, `2` [S]. `radiusMin`/`radiusMax`: rare pair.
- Inside `area`, `modifiers` hold ordinary modifiers; modifier conditions filter who gets the effect [S]. Event blocks (`onUnitDisappeared`, `onEnemyKilledSelf`, `onUnitDisembarked`, `onTransportEmbarked`) contain `area` directly [S].

## Practice
- Unit aura: `affects="Unit"` + `addTrait`; territory: `affects="Tile"` + `addFeature`/`removeFeature` [S].
- An effect that needs a unit must not hit an empty tile: conditions on the unit or `affects="Unit"`; crash: TESTED.md.
