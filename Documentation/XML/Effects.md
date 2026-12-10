# Effects

Validity depends on recipient context. Attribute effects share operations (see the [guide](../ENGINE.md)); imperative effects list only implementation-specific fields.

Each group lists tags with the same fields. `—` = no extra fields. `*` = developer reference lists no shipped example. Documented tags can be used without a shipped example. For details, see the official reference. Types: `bool`, `str`, `int`, `num`, `xml` (structured child).

## Attribute

`set:num`

accuracy, actionPoints, actionPointsMax, additionalMembersHit, armor, armorPenetration, attacks,
attacksPerCharge*, attacksTaken, biomass, biomassCost, biomassOnConsume, biomassUpkeep, boonOfChaosChance,
buildingSlots, cargoSlots, cargoSlotsRequired, circumstanceMeleeDamage, cityDamageReduction, cityRadius,
consumedActionPoints, consumedMovement, cooldown, damage, damageFromHitpoints, damageReturnFactor,
damageSelfFactor, damageSelfFromHitpointsFactor*, damageTaken, deathExperience, deathMorale,
duplicateTypeCost, energy, energyCost, energyFromAdjacentBuildings, energyFromExperienceValueFactor,
energyUpkeep, experienceGainRate, feelNoPainDamageReduction, flatResourcesFromFeatures, food, foodCost,
foodFromAdjacentBuildings, foodUpkeep, groupSize, groupSizeMax*, growth, healingRate, heroDamageReduction,
hitpoints, hitpointsFactorFromMax, hitpointsFactorFromMoraleDifference, hitpointsMax, hitpointsPerMoraleLoss*,
hitpointsSquadCapped*, ignoreLineOfSight, ignoreZoneOfControl, increaseAircraftProductionScore,
increaseAircraftScore, increaseBiomassScore, increaseCitiesScore, increaseColonizersProductionScore,
increaseColonizersScore, increaseConstructionScore, increaseEnergyScore, increaseFoodScore,
increaseHeroesProductionScore, increaseHeroesScore, increaseInfantryProductionScore, increaseInfantryScore,
increaseInfluenceRadiusScore, increaseInfluenceScore, increaseLoyaltyScore, increaseOreScore,
increasePopulationLimitScore, increaseRequisitionsScore, increaseResearchScore,
increaseSupportProductionScore, increaseSupportScore, increaseVehiclesProductionScore, increaseVehiclesScore,
influence, influenceCost, influenceFromAdjacentBuildings, influencePerCombat*,
influencePerCombatFromUpkeepFactor, influencePerDamage*, influencePerExperience, influencePerKillValue,
influencePerTile, influenceUpkeep, invulnerableDamageReduction, itemSlots, level, levelMax, lifeSteal*,
lifeStealFactor, lifeStealRadius, loyalty, loyaltyFromAdjacentBuildings, loyaltyFromUtopiaDuplicate,
loyaltyFromUtopiaType, loyaltyPerCity, loyaltyPerTile, loyaltyUpkeep, meleeAccuracy, meleeArmorPenetration,
meleeAttacks, meleeDamage, meleeDamageReduction, meleeDamageTaken*, meleeOverwatch,
minDamageFromHitpointsFraction, monolithicBuildingsBonus, monolithicBuildingsPenalty, morale,
moraleLossFactor, moraleLossFactorPerAllyInArea, moraleMax, moraleRegeneration, movement, movementCost,
movementMax, opponentAccuracy, opponentDamage, opponentRangedAccuracy, ore, oreCost, oreFromAdjacentBuildings,
orePerKillValue, oreUpkeep, population, populationCost, populationLimit, populationRequired,
preventEnemyOverwatch, preventOverwatch, production, productionCost, productionFromAdjacentBuildings, radius,
rangedAccuracy, rangedArmorPenetration, rangedAttacks, rangedDamage, rangedDamageReduction,
rangedDamageReductionBypass, rangedDamageTaken*, rangedInvulnerableDamageReduction, rangeMax, rangeMin*,
requiredActionPoints*, requisitions, requisitionsCost, requisitionsUpkeep, research, researchCost,
researchFromAdjacentBuildings, researchPerExperience, researchPerKillValue, researchUpkeep*,
resourcesFromFeatures*, sight, slotsRequired, strengthDamage, supportSystemSlots, typeLimit,
witchfireDamageReduction

## Player

`—`

lose*, win*

## Tile

`duration:num, name:str`

addBuilding*, addFeature, removeFeature

`consumedAction:bool, consumedMovement:bool, duration:num, levelMax:int, levelMin:int, name:str`

addUnit

`duration:num`

consumeResources, foundCity, reveal

## Trait

`duration:num, durationMax:num, durationMin:num, name:str, removeOnSourceDeath:bool`

addRandomBoonOfChaos, addTrait, removeTrait

## Unit

`—`

changePlayer, refreshMoraleTraits*, removeUnit

`action:str`

processUse

`weapon:str`

weaponDamage
