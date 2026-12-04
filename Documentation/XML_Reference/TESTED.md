# TESTED — in-game results

Only results, no stories; added by the user or on the user's explicit instruction. "Did not work" = no effect in that specific test; do not repeat the variant without new data.

## Works

| Construct | Result |
|---|---|
| passive `quantumShielding passive="1"`, `perTurnProcessUseConditions`, `cooldown="1"` | fires at end of turn every other turn; no "every turn" way found |
| `beginTargets` + `area radius` + `removeFeature` and `addFeature duration` of the same name | refreshes territory as the bearer moves |
| `dimensionalCorridor` with a destination marked by a trait | teleport works |
| separate ability buttons on the city panel instead of global ones | work |
| separate DDS for menu and map, sized by neighboring icons, slightly smoothed edge in menu, sharper edge on map | production-menu icon and active-unit map marker display correctly |

## Does not work / crash

| Construct | Result |
|---|---|
| `<requirements>` in a technology | crash at launch; `requiredUpgrades` did not repeat it |
| `webwayGate` on a faction for its own unit | crash at match start (no `startTile`); that the attribute is the cause is unconfirmed [?] |
| `unitsInRange` in hire cost | crash while building the hire tooltip |
| `Tile`-level effect that needs a unit, on an empty tile | crash in `tile.getUnit()` twice; cause unconfirmed [?] |
| `daJump` with an effect on the target at the arrival point | crash |
| `genericUnitAbility passive="1"` without `beginTargets`, even for a tooltip only | crash in `Action::getBeginTarget` |
| passive without `cooldown` | fired only on movement |
| "every turn" via `cooldown add="-1"` or `notMovedThisTurn` | did not help; with `cooldown add="-1"` auto-trigger disappeared |
| from a trait's `perTurnModifiers`: territory refresh via `addFeature`; `movement add="1"` in a tile aura | no effect |
| target filter of `warpJumpGenerator` | all visible tiles offered |
| range filters of jumps | engine may ignore them |
| `useWeapon` on an empty tile (placing territory) | only enemies can be selected |
| new city-action `name` without explicit `icon` | `?` instead of the stock icon |
| icon `64 × 64` with mip chain | looked blurry |
| `weaponDamage` in `onTileEnteredModifiers`, weapon with `explosionsBlueprint` | damage without a visible flash |
| tile particles: `rotationAffector` for a full turn; spreading systems via `simpleParticleSystem position` | no orbit (sway only); spread unchanged |
