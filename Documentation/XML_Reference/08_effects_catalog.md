# Каталог эффектов (`<effects>`)

> Сгенерировано `tools/build_catalogs.py`, вручную не править. Легенда и пути слоёв — `README.md` этой папки.

Прямые дети `<effects>`; группы условные. Атрибуты значений — `02_modifiers_effects.md`.

## Действие

| Тег | Атрибуты | Где | Назначение |
|---|---|---|---|
| `removeFeature` | name | VAD | Удаляет Feature `name` с клетки [ОБРАЗЕЦ]; пара с `addFeature` — `14` |
| `addTrait` | name, duration, durationMax, durationMin, removeOnSourceDeath | VAD | Добавляет цели трейт `name`; `duration` — срок в ходах, без него — постоянно [ОБРАЗЕЦ] |
| `addFeature` | name, duration | VAD | Создаёт Feature `name` на клетке; `duration` — срок в ходах [ОБРАЗЕЦ] |
| `hitpoints` | add, addMax, addMin, mul, mulMax, mulMin, name | VAD | — |
| `addUnit` | name, consumedAction, consumedMovement, levelMin, levelMax, level | VAD | — |
| `removeTrait` | name | VAD | — |
| `reveal` | — | VA· | — |
| `effect` | blueprint, bone, position, rotation, name, portraitRenderQueue, renderQueue | VAD | — |
| `removeUnit` | — | VAD | Удаляет юнита; в трейте-призыве срабатывает при снятии трейта [ОБРАЗЕЦ] |
| `changePlayer` | — | VAD | — |
| `foundCity` | — | VA· | — |
| `addRandomBoonOfChaos` | — | VA· | — |
| `processUse` | action | V·D | `action` — имя способности, которую запускает эффект [ОБРАЗЕЦ] |
| `consumeResources` | — | VA· | — |

## Боевые и прочие параметры

| Тег | Атрибуты | Где | Назначение |
|---|---|---|---|
| `strengthDamage` | base, mul, add, set | VAD | — |
| `movementMax` | base, add, max, set, mul, addMax, addMin, mulMax, mulMin | VAD | — |
| `armor` | base, add, set, addMax, addMin, mul, max | VAD | — |
| `rangedAccuracy` | base, add, min, max, mul, set, addMax, addMin, mulMax, +1 | VAD | — |
| `hitpointsMax` | base, mul, set, add, mulMax, mulMin | VAD | — |
| `moraleMax` | base, set, add, max, mul | VAD | — |
| `attacks` | add, mul, mulMax, mulMin, addMax, addMin, base, max | VAD | — |
| `rangedDamage` | add, mul, addMax, addMin | VAD | — |
| `rangedArmorPenetration` | add, addMax, addMin | VAD | — |
| `meleeAttacks` | base, set, mul, add, max, mulMax, mulMin | VAD | — |
| `meleeAccuracy` | base, add, set, min, addMax, addMin, mul, mulMax, mulMin, +1 | VAD | — |
| `consumedActionPoints` | max | VAD | Запись `max="0"` — самый частый вид; фактическое действие в игре не проверялось [НЕ ПРОВЕРЕНО] |
| `consumedMovement` | max | VAD | Запись `max="0"` — самый частый вид; фактическое действие в игре не проверялось [НЕ ПРОВЕРЕНО] |
| `damage` | mul, mulMax, mulMin, add, addMax, addMin | VAD | — |
| `meleeArmorPenetration` | add, set, base | VAD | — |
| `cooldown` | add, max, mul, addMax, addMin | VAD | Меняет перезарядку способности (`add="-1"` и т.п.) [ВИКИ] |
| `accuracy` | mul, add, min, max, addMax, addMin, mulMax, mulMin, addmax, +1 | VAD | — |
| `hitpointsFactorFromMax` | add, addMax, addMin | VAD | — |
| `cargoSlots` | base | VAD | — |
| `levelMax` | base | VAD | — |
| `itemSlots` | base | VAD | — |
| `invulnerableDamageReduction` | min, add, minMax, minMin, addMax, addMin | VAD | — |
| `armorPenetration` | add, min, addMax, addMin, mul | VAD | — |
| `weaponDamage` | weapon | VAD | — |
| `morale` | add, addMax, addMin, max, mul | VAD | — |
| `feelNoPainDamageReduction` | add, addMax, addMin | VAD | — |
| `rangedDamageReduction` | add, min, addMax, addMin, max, minMax, minMin | VAD | — |
| `movement` | add, mul, min, mulMax, mulMin | VAD | — |
| `meleeDamage` | add, set, base, mulMax, mulMin, mul | VAD | — |
| `moraleLossFactor` | add, addMax, addMin, mul, mulMax, mulMin, base | VAD | — |
| `sight` | base, add | VAD | — |
| `supportSystemSlots` | add, addMax, addMin | VA· | — |
| `rangedDamageReductionBypass` | add | VA· | — |
| `damageTaken` | mul, mulMax, mulMin, max | VAD | — |
| `lifeStealFactor` | add, addMax, addMin | VAD | — |
| `rangeMax` | add, max, mulMax, mulMin | VA· | — |
| `rangedAttacks` | mul, mulMax, mulMin, add | VAD | — |
| `healingRate` | mul, add, base | VAD | — |
| `meleeDamageReduction` | add, addMax, addMin | VAD | — |
| `additionalMembersHit` | add, addMax, addMin | V·D | — |
| `biomassOnConsume` | add, max | VA· | — |
| `witchfireDamageReduction` | add, min | VAD | — |
| `actionPointsMax` | max, add, base | VAD | — |
| `damageReturnFactor` | add, addMax, addMin | VA· | — |
| `groupSizeMax` | add | ·A· | — |
| `circumstanceMeleeDamage` | mul | VAD | — |
| `actionPoints` | add | VAD | — |
| `moraleRegeneration` | max, mul, base | VAD | — |
| `preventOverwatch` | add | VA· | — |
| `cityDamageReduction` | add | VA· | — |
| `influencePerCombatFromUpkeepFactor` | mul, add | VA· | — |
| `preventEnemyOverwatch` | add | VAD | — |
| `damageSelfFactor` | add, addMax, addMin | V·D | — |
| `ignoreZoneOfControl` | add | VA· | — |
| `monolithicBuildingsBonus` | add | VA· | — |
| `rangedInvulnerableDamageReduction` | min | V·· | — |
| `lifeStealRadius` | add | VAD | — |
| `monolithicBuildingsPenalty` | add | VA· | — |
| `deathExperience` | max | VA· | — |
| `deathMorale` | max | VA· | — |
| `energyFromExperienceValueFactor` | add | VA· | — |
| `heroDamageReduction` | add | VAD | — |
| `ignoreLineOfSight` | add | V·· | — |
| `meleeDamageTaken` | mul | ·AD | — |
| `opponentAccuracy` | mul | VA· | — |
| `radius` | add | VA· | — |
| `damageFromHitpoints` | max | V·· | — |
| `flatResourcesFromFeatures` | mul | V·· | — |
| `groupSize` | add | VA· | — |
| `hitpointsFactorFromMoraleDifference` | addMax, addMin | VA· | — |
| `meleeOverwatch` | add | VA· | — |
| `minDamageFromHitpointsFraction` | add | V·· | — |
| `moraleLossFactorPerAllyInArea` | add, min | V·· | — |
| `opponentDamage` | mul | VA· | — |
| `opponentRangedAccuracy` | add | V·· | — |
| `attacksTaken` | mul | V·· | — |
| `boonOfChaosChance` | mulMax, mulMin | V·· | — |
| `experienceGainRate` | base | V·· | — |
| `level` | add | V·· | — |
| `typeLimit` | add | V·· | — |

## Стоимость/содержание

| Тег | Атрибуты | Где | Назначение |
|---|---|---|---|
| `productionCost` | base, add, set, mul | VAD | — |
| `influenceCost` | base, mul, add | VAD | — |
| `oreCost` | base, add, mul | VAD | — |
| `energyUpkeep` | add, base, mul, mulMax, mulMin, max | VAD | — |
| `energyCost` | base, add | VAD | — |
| `slotsRequired` | base | VAD | — |
| `populationRequired` | base | VAD | — |
| `oreUpkeep` | base, add, mul, mulMax, mulMin, max | VAD | — |
| `foodCost` | base, mul | VAD | — |
| `foodUpkeep` | base, add, mul, mulMax, mulMin, max | VAD | — |
| `requisitionsCost` | base, add | VA· | — |
| `influenceUpkeep` | base, add, mul, max | VAD | — |
| `requisitionsUpkeep` | base, add, max | VA· | — |
| `biomassCost` | base, add, mul | VA· | — |
| `biomassUpkeep` | base, mul, add, max | VA· | — |
| `cargoSlotsRequired` | base, max, min, add | VAD | — |
| `movementCost` | add, max, min | VA· | — |
| `populationCost` | base | V·D | — |
| `duplicateTypeCost` | mul | VA· | Удорожание повторного найма юнита того же типа — по названию; не подтверждено, считает ли только один тип [НЕ ПРОВЕРЕНО] |
| `researchCost` | mul | VA· | — |
| `loyaltyUpkeep` | add | V·· | — |

## Экономика/город

| Тег | Атрибуты | Где | Назначение |
|---|---|---|---|
| `influence` | add, mul | VAD | — |
| `production` | add, mul | VAD | — |
| `ore` | add, mul | VAD | — |
| `energy` | add, mul | VAD | — |
| `research` | add, mul, addMax, addMin | VAD | — |
| `loyalty` | add, mul, addMax, addMin, mulMax, mulMin | VAD | — |
| `food` | add, mul | VAD | — |
| `populationLimit` | add, mul, addMax, addMin | VAD | — |
| `requisitions` | add, mul | VA· | — |
| `cityRadius` | add | VAD | — |
| `growth` | mul, add | VAD | — |
| `biomass` | add, mul | VA· | — |
| `buildingSlots` | max, add | VA· | — |
| `influencePerKillValue` | add, addMax, addMin | VA· | — |
| `loyaltyFromUtopiaType` | add | VA· | — |
| `researchPerExperience` | add, mul, max | VA· | — |
| `orePerKillValue` | add, mul | VA· | — |
| `influencePerExperience` | addMax, addMin, max | V·D | — |
| `loyaltyFromUtopiaDuplicate` | add | VA· | — |
| `loyaltyPerCity` | add, base | VA· | — |
| `researchPerKillValue` | add | VA· | — |
| `loyaltyPerTile` | add, base | V·· | — |
| `population` | add | VA· | — |
| `energyFromAdjacentBuildings` | add | V·· | — |
| `foodFromAdjacentBuildings` | add | V·· | — |
| `influenceFromAdjacentBuildings` | add | V·· | — |
| `influencePerTile` | base | V·· | — |
| `loyaltyFromAdjacentBuildings` | add | V·· | — |
| `oreFromAdjacentBuildings` | add | V·· | — |
| `productionFromAdjacentBuildings` | add | V·· | — |
| `researchFromAdjacentBuildings` | add | V·· | — |

## Оценка ИИ

| Тег | Атрибуты | Где | Назначение |
|---|---|---|---|
| `increaseInfantryScore` | base, set | VAD | — |
| `increaseVehiclesScore` | base | VAD | — |
| `increaseHeroesScore` | base | VAD | — |
| `increaseSupportScore` | base | VAD | — |
| `increaseAircraftScore` | base | VAD | — |
| `increaseLoyaltyScore` | base | VAD | — |
| `increaseVehiclesProductionScore` | base | VAD | — |
| `increaseInfluenceRadiusScore` | base | VAD | — |
| `increaseInfantryProductionScore` | base | VAD | — |
| `increasePopulationLimitScore` | base | VAD | — |
| `increaseEnergyScore` | base | VAD | — |
| `increaseColonizersScore` | base | VAD | — |
| `increaseInfluenceScore` | base | VAD | — |
| `increaseResearchScore` | base | VAD | — |
| `increaseAircraftProductionScore` | base | VA· | — |
| `increaseConstructionScore` | base | VAD | — |
| `increaseHeroesProductionScore` | base | VAD | — |
| `increaseOreScore` | base | VAD | — |
| `increaseFoodScore` | base | VAD | — |
| `increaseColonizersProductionScore` | base | VAD | — |
| `increaseSupportProductionScore` | base | VA· | — |
| `increaseRequisitionsScore` | base | VA· | — |
| `increaseBiomassScore` | base | VA· | — |
| `increaseCitiesScore` | base | V·· | — |
