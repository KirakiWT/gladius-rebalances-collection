# Conditions

Wrappers select the object to test. Value comparisons require exactly one of `divisible`, `equal`, `greater`, `less`. These shared operators are omitted from field lists.

Each group lists tags with the same fields. `—` = no extra fields. `*` = developer reference lists no shipped example. Documented tags can be used without a shipped example. For details, see the official reference. Types: `bool`, `str`, `int`, `num`, `xml` (structured child).

## General

`match:str`

building, city*, player, quests, tile, unit, weapon

`opponent:xml, opponentTile:xml, self:xml, weapon:xml`

encounter

`—`

encounterRange, supportingFire

## Building

`—`

energy, food, growth, influence, loyalty, ore, populationLimit, production, requisitions*, research, type

`name:str`

noTrait, trait

## City

`—`

building*

## Player

`—`

aiControlled*, influence, notAIControlled*, outposts

`name:str`

faction, noFaction, noTrait, noUpgrade*, trait, upgrade

## Quests

`—`

completed

## Tile

`—`

affiliatedCity, buildingSlotsRemaining*, explorable*, feature, featureCategory*, food*, land, noEnemyCity,
noEnemyPlayer, noEnemyUnit, noFeature, noFeatureCategory, noUnit, rangedDamageReduction*

## Unit

`—`

action*, actionPoints, affiliate, allied, ally*, attackedThisTurn, attacking*, availableAction*,
cargoMovement*, cargoSlots*, cargoSlotsFree*, cargoSlotsRequired*, cargoSlotsTaken, cooldownAction, damaged,
damagedThisTurn, destroyed, enemy, enemyMajorityInRange, firingMeleeWeapons, hitpointsFraction, level,
missingBoonOfChaos, morale, moraleMax, movedThisTurn, movement, movementMax, noAttacking*, noCooldownAction,
noEnemy*, notAttackedThisTurn, notMovedThisTurn, noType*, overwatching, rangedDamageReduction*,
supportSystemSlots, token, transport, type

`name:str`

faction, noFaction, noTrait, trait

`match:str`

player*

`action:value, actionPoints:value, affiliate:value, allied:value, ally:value, attackedThisTurn:value, attacking:value, availableAction:value, building:value, cargoMovement:value, cargoSlots:value, cargoSlotsFree:value, cargoSlotsRequired:value, cargoSlotsTaken:value, city:value, cooldownAction:value, count:int, damaged:value, damagedThisTurn:value, destroyed:value, encounter:value, encounterRange:value, enemy:value, enemyMajorityInRange:value, faction:value, firingMeleeWeapons:value, hitpointsFraction:value, level:value, match:str, missingBoonOfChaos:value, morale:value, moraleMax:value, movedThisTurn:value, movement:value, movementMax:value, noAttacking:value, noCooldownAction:value, noEnemy:value, noFaction:value, notAttackedThisTurn:value, notMovedThisTurn:value, noTrait:value, noType:value, overwatching:value, player:value, quests:value, range:int, rangedDamageReduction:value, supportingFire:value, supportSystemSlots:value, tile:value, token:value, trait:value, transport:value, type:value, unit:value, unitsInRange:value, weapon:value`

unitsInRange

## Weapon

`—`

additionalMembersHit, type

`name:str`

noTrait, trait
