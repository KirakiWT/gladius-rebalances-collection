# PITFALLS — engine and XML traps

Tested constructs and crashes: XML_Reference/TESTED.md (check before implementing).

## Loading and crashes
- Crash causes: missing elements of `Data/Core` and `Data/World` (at launch), an error in `WorldParameters.xml` ("New game"), bad references in `Upgrades` ("Research"), an XML tag unknown to the engine [W].

## Conditions, effects, abilities
- An action or effect needs a valid target (passive without `beginTargets`, tile effect without a unit), otherwise a crash [T]; check visuals separately from mechanics.
- In an aura check each `modifier`'s conditions separately: `allied`/`enemy` only for effects that depend on player relations; an effect may have its own trait or marker filters [S].
- `<type name="…"/>` matches only the exact type; a class's variants (base and numbered) are covered by the class's shared trait: `<trait name="…"/>` [S].
- Single-rank ability available at once: `rank="0" rankMax="0"` with fixed `add` is untested [?]. With `rank="-1" rankMax="0"` a neutral's button disappeared [T]. `rank="0" rankMax="0"` with an `addMin`/`addMax` pair: do not use [X].

## Names
- A city action without an explicit `icon` keeps its stock `name`; before renaming check the button icon separately from the trait and technology icons [S].
