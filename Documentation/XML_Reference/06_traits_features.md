# 06. Traits and Features

## Trait (`Traits/<Faction>/<Name>.xml`)

```xml
<trait category="Buff" rankMax="2" icon="…" alwaysVisible="1" stacking="1">
  <modifiers> … </modifiers>
  <perTurnModifiers endure="0"> … </perTurnModifiers>
  <onTraitRemovedModifiers> … </onTraitRemovedModifiers>
</trait>
```

- Root attributes: `category` (`Buff`/`Debuff`), `icon`, `alwaysVisible`, `visibilityCategory`, `rankMax`, `visible`, `alwaysColored`, `stacking` [S].
- A trait is granted by effect `addTrait` or listed in `<traits>` of a unit, weapon, building, Feature, item, city; `requiredUpgrade` in the list limits the trait to a technology [S].
- An empty marker trait is valid and serves as a flag for conditions (`unit/trait`) [S]; Steam guide: traits are the modder's main "language" [F].
- `stacking="1"` allows stacking [S].
- A status on attack is applied by an explicit `addTrait` in `onCombatOpponentModifiers` [S]; a direct `weaponDamage` of a surface did not apply the weapon's status by itself [T].
- `perTurnModifiers endure="0"` = periodic effects on the bearer [S]; not all effects fire from here (TESTED.md).
- `onTraitRemovedModifiers`: `removeUnit` on removal [S].

## Feature (`Features/<Name>.xml`)

```xml
<feature category="Resource" explorable="1">
  <model><simpleModel mesh="…" material="…"/></model>
  <areas><area affects="Tile" radius="1"> … </area></areas>
  <modifiers> … </modifiers>
  <traits> … </traits>
</feature>
```

- A Feature is placed by effect `addFeature name duration`; check with conditions `tile/feature`, `tile/noFeature` [S].
- Feature `modifiers` set tile effects, `areas` the surroundings [S].
- For new Features use only existing `model` resources.
