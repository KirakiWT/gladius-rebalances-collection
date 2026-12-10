# Traits and triggers

Triggers take event-specific source and target objects. Prefer `onTraitAdded` / `onTraitRemoved` with `area`; their Modifiers forms are deprecated in 1.19.0. With `affects="Unit"`, these two hooks target the embarked unit over its transport on the same tile.

Groups identify the nested payload. `*` = developer reference lists no shipped example. Documented tags can be used without a shipped example. For details, see the official reference.

`Areas`

onCombatOpponent*, onCombatSelf*, onEnemyKilledOpponent*, onEnemyKilledSelf, onTileEntered*, onTraitAdded,
onTraitRemoved, onTransportDisembarked, onTransportEmbarked, onUnitDisappeared, onUnitDisembarked,
onUnitEmbarked*

`Modifiers`

onCombatOpponentModifiers, onCombatOpponentTileModifiers*, onCombatSelfModifiers, onCombatSelfTileModifiers*,
onEnemyKilledOpponentModifiers*, onEnemyKilledOpponentTileModifiers, onEnemyKilledSelfModifiers,
onEnemyKilledSelfTileModifiers*, onTileEnteredModifiers, onTraitAddedModifiers*, onTraitRemovedModifiers*,
onUnitDisappearedModifiers
