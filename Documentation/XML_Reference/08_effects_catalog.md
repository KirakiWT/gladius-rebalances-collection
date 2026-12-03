# Каталог эффектов (`<effects>`)

> Сгенерировано `tools/build_catalogs.py` (HEAD `92df7c0`), вручную не править. Легенда и пути слоёв — `README.md` этой папки.

Прямые дети `<effects>`; группы условные. Атрибуты значений — `02_modifiers_effects.md`.

## Действие

| Тег | Атрибуты | Где | Всего | Назначение | Пример |
|---|---|---|---:|---|---|
| `removeFeature` | name | VAD | 1753 | Удаляет Feature `name` с клетки [ОБРАЗЕЦ]; пара с `addFeature` — `14` | `V:Traits/ClusterMines.xml:29` |
| `addTrait` | name, duration, durationMax, durationMin, removeOnSourceDeath | VAD | 1751 | Добавляет цели трейт `name`; `duration` — срок в ходах, без него — постоянно [ОБРАЗЕЦ] | `V:Cities/AstraMilitarum.xml:19` |
| `addFeature` | name, duration | VAD | 386 | Создаёт Feature `name` на клетке; `duration` — срок в ходах [ОБРАЗЕЦ] | `V:Traits/Orks/CreateOrkoidFungusOnDeath.xml:6` |
| `hitpoints` | add, addMax, addMin, mul, mulMax, mulMin, name | VAD | 201 | — | `V:Factions/SistersOfBattle.xml:610` |
| `addUnit` | name, consumedAction, consumedMovement, levelMin, levelMax, level | VAD | 138 | — | `V:Factions/Drukhari.xml:445` |
| `removeTrait` | name | VAD | 113 | — | `V:Factions/AdeptusMechanicus.xml:223` |
| `reveal` | — | VA· | 37 | — | `V:Factions/SpaceMarines.xml:392` |
| `effect` | blueprint, bone, position, rotation, name, portraitRenderQueue, renderQueue | VAD | 28 | — | `V:Units/AdeptusMechanicus/FulguriteElectroPriest.xml:14` |
| `removeUnit` | — | VAD | 16 | Удаляет юнита; в `V:Traits/Summon.xml` срабатывает при снятии трейта [ОБРАЗЕЦ] | `V:Factions/Drukhari.xml:399` |
| `changePlayer` | — | VAD | 12 | — | `V:Factions/Drukhari.xml:365` |
| `foundCity` | — | VA· | 5 | — | `V:Factions/Drukhari.xml:408` |
| `addRandomBoonOfChaos` | — | VA· | 3 | — | `V:Traits/ChaosSpaceMarines/GiftOfMutation.xml:6` |
| `processUse` | action | V·D | 3 | `action` — имя способности, которую запускает эффект [ОБРАЗЕЦ: `V:Traits/ChaosSpaceMarines/Possession.xml`] | `V:Traits/ChaosSpaceMarines/Possession.xml:33` |
| `consumeResources` | — | VA· | 2 | — | `V:Units/Tyranids/Malanthrope.xml:153` |

## Боевые и прочие параметры

| Тег | Атрибуты | Где | Всего | Назначение | Пример |
|---|---|---|---:|---|---|
| `strengthDamage` | base, mul, add, set | VAD | 1238 | — | `V:Units/AdeptusMechanicus/ArmigerHelverin.xml:36` |
| `movementMax` | base, add, max, set, mul, addMax, addMin, mulMax, mulMin | VAD | 855 | — | `V:Blueprints/UnitTypeManager.xml:20` |
| `armor` | base, add, set, addMax, addMin, mul, max | VAD | 807 | — | `V:Blueprints/UnitTypeManager.xml:7` |
| `rangedAccuracy` | base, add, min, max, mul, set, addMax, addMin, mulMax, +1 | VAD | 796 | — | `V:Blueprints/UnitTypeManager.xml:22` |
| `hitpointsMax` | base, mul, set, add, mulMax, mulMin | VAD | 782 | — | `V:Traits/Artefacts/Hitpoints.xml:11` |
| `moraleMax` | base, set, add, max, mul | VAD | 753 | — | `V:Blueprints/UnitTypeManager.xml:18` |
| `attacks` | add, mul, mulMax, mulMin, addMax, addMin, base, max | VAD | 694 | — | `V:Factions/AdeptusMechanicus.xml:449` |
| `rangedDamage` | add, mul, addMax, addMin | VAD | 622 | — | `V:Weapons/Afflicted.xml:9` |
| `rangedArmorPenetration` | add, addMax, addMin | VAD | 620 | — | `V:Traits/SistersOfBattle/CatechismOfRepugnance.xml:8` |
| `meleeAttacks` | base, set, mul, add, max, mulMax, mulMin | VAD | 587 | — | `V:Blueprints/UnitTypeManager.xml:16` |
| `meleeAccuracy` | base, add, set, min, addMax, addMin, mul, mulMax, mulMin, +1 | VAD | 557 | — | `V:Blueprints/UnitTypeManager.xml:15` |
| `consumedActionPoints` | max | VAD | 358 | Запись `max="0"` — самый частый вид; фактическое действие в игре не проверялось [НЕ ПРОВЕРЕНО] | `V:Units/Drukhari/Archon.xml:118` |
| `consumedMovement` | max | VAD | 247 | Запись `max="0"` — самый частый вид; фактическое действие в игре не проверялось [НЕ ПРОВЕРЕНО] | `V:Traits/AdeptusMechanicus/DartingHunters.xml:6` |
| `damage` | mul, mulMax, mulMin, add, addMax, addMin | VAD | 183 | — | `V:Traits/Bladestorm.xml:6` |
| `cooldown` | add, max, mul, addMax, addMin | VAD | 160 | Меняет перезарядку способности (`add="-1"` и т.п.) [ВИКИ] | `V:Buildings/Tyranids/Aircraft.xml:46` |
| `meleeArmorPenetration` | add, set, base | VAD | 160 | — | `V:Blueprints/UnitTypeManager.xml:8` |
| `accuracy` | mul, add, min, max, addMax, addMin, mulMax, mulMin, addmax, +1 | VAD | 146 | — | `V:Traits/ArmoriumCherub.xml:6` |
| `hitpointsFactorFromMax` | add, addMax, addMin | VAD | 128 | — | `V:Items/RecoveryPackage.xml:23` |
| `cargoSlots` | base | VAD | 98 | — | `V:Blueprints/UnitTypeManager.xml:9` |
| `levelMax` | base | VAD | 96 | — | `V:Blueprints/UnitTypeManager.xml:14` |
| `invulnerableDamageReduction` | min, add, minMax, minMin, addMax, addMin | VAD | 81 | — | `V:Traits/BruteShield.xml:7` |
| `itemSlots` | base | VAD | 81 | — | `V:Blueprints/UnitTypeManager.xml:13` |
| `armorPenetration` | add, min, addMax, addMin, mul | VAD | 77 | — | `V:Traits/Armourbane.xml:6` |
| `weaponDamage` | weapon | VAD | 75 | — | `V:Factions/AdeptusMechanicus.xml:466` |
| `morale` | add, addMax, addMin, max, mul | VAD | 72 | — | `V:Factions/SistersOfBattle.xml:413` |
| `feelNoPainDamageReduction` | add, addMax, addMin | VAD | 60 | — | `V:Traits/FeelNoPain.xml:11` |
| `rangedDamageReduction` | add, min, addMax, addMin, max, minMax, minMin | VAD | 57 | — | `V:Traits/BolsterDefences.xml:6` |
| `movement` | add, mul, min, mulMax, mulMin | VAD | 47 | — | `V:Traits/ChaosSpaceMarines/FireFrenzy.xml:6` |
| `meleeDamage` | add, set, base, mulMax, mulMin, mul | VAD | 41 | — | `V:Traits/Hammerhand.xml:6` |
| `moraleLossFactor` | add, addMax, addMin, mul, mulMax, mulMin, base | VAD | 37 | — | `V:Blueprints/UnitTypeManager.xml:17` |
| `sight` | base, add | VAD | 34 | — | `V:Blueprints/UnitTypeManager.xml:23` |
| `supportSystemSlots` | add, addMax, addMin | VA· | 27 | — | `V:Traits/Tau/AdvancedTargetingSystem.xml:11` |
| `rangedDamageReductionBypass` | add | VA· | 25 | — | `V:Traits/IgnoresCover.xml:6` |
| `damageTaken` | mul, mulMax, mulMin, max | VAD | 20 | — | `V:Traits/AversionToLight.xml:18` |
| `lifeStealFactor` | add, addMax, addMin | VAD | 19 | — | `V:Traits/CurseOfTheWalkingPox.xml:15` |
| `rangeMax` | add, max, mulMax, mulMin | VA· | 19 | — | `V:Traits/SeekerMissile.xml:25` |
| `rangedAttacks` | mul, mulMax, mulMin, add | VAD | 18 | — | `V:Traits/GunnersKillOnSight.xml:6` |
| `healingRate` | mul, add, base | VAD | 17 | — | `V:Blueprints/UnitTypeManager.xml:12` |
| `meleeDamageReduction` | add, addMax, addMin | VAD | 17 | — | `V:Traits/Flail.xml:6` |
| `additionalMembersHit` | add, addMax, addMin | V·D | 14 | — | `V:Traits/ApocalypticBarrage.xml:6` |
| `biomassOnConsume` | add, max | VA· | 12 | — | `V:Features/Arctic.xml:11` |
| `witchfireDamageReduction` | add, min | VAD | 12 | — | `V:Traits/PsychicHood.xml:6` |
| `actionPointsMax` | max, add, base | VAD | 11 | — | `V:Blueprints/UnitTypeManager.xml:6` |
| `damageReturnFactor` | add, addMax, addMin | VA· | 11 | — | `V:Traits/RepulsorGrid.xml:18` |
| `groupSizeMax` | add | ·A· | 11 | — | `A:Traits/AdeptusMechanicus/ElectromancerHighVoltage.xml:7` |
| `circumstanceMeleeDamage` | mul | VAD | 10 | — | `V:Traits/FuriousCharge.xml:6` |
| `actionPoints` | add | VAD | 8 | — | `V:Units/Drukhari/Archon.xml:308` |
| `moraleRegeneration` | max, mul, base | VAD | 8 | — | `V:Blueprints/UnitTypeManager.xml:19` |
| `preventOverwatch` | add | VA· | 7 | — | `V:Traits/Barrage.xml:7` |
| `cityDamageReduction` | add | VA· | 6 | — | `V:Traits/City.xml:11` |
| `influencePerCombatFromUpkeepFactor` | mul, add | VA· | 6 | — | `V:Traits/Orks/MightMakesRight.xml:6` |
| `preventEnemyOverwatch` | add | VAD | 6 | — | `V:Traits/Infiltrate.xml:6` |
| `damageSelfFactor` | add, addMax, addMin | V·D | 5 | — | `V:Traits/GetsHot.xml:11` |
| `ignoreZoneOfControl` | add | VA· | 5 | — | `V:Traits/HitAndRun.xml:6` |
| `monolithicBuildingsBonus` | add | VA· | 5 | — | `V:Traits/AdeptusMechanicus/LucianSpecialisation.xml:20` |
| `rangedInvulnerableDamageReduction` | min | V·· | 5 | — | `V:Traits/TelekineDome.xml:6` |
| `lifeStealRadius` | add | VAD | 4 | — | `V:Traits/LifeSteal.xml:7` |
| `monolithicBuildingsPenalty` | add | VA· | 4 | — | `V:Traits/AdeptusMechanicus/MonolithicBuildings.xml:21` |
| `deathExperience` | max | VA· | 3 | — | `V:Traits/IronWill.xml:6` |
| `deathMorale` | max | VA· | 3 | — | `V:Traits/IronWill.xml:7` |
| `energyFromExperienceValueFactor` | add | VA· | 3 | — | `V:Traits/Eldar/SpiritPreservation.xml:8` |
| `heroDamageReduction` | add | VAD | 3 | — | `V:Traits/Hero.xml:13` |
| `ignoreLineOfSight` | add | V·· | 3 | — | `V:Traits/Barrage.xml:6` |
| `meleeDamageTaken` | mul | ·AD | 3 | — | `A:Traits/ChaosSpaceMarines/MarkOfTzeentch.xml:7` |
| `opponentAccuracy` | mul | VA· | 3 | — | `V:Traits/SistersOfBattle/Quarry.xml:13` |
| `radius` | add | VA· | 3 | — | `V:Units/Tyranids/Headquarters.xml:75` |
| `damageFromHitpoints` | max | V·· | 2 | — | `V:Traits/Gauss.xml:7` |
| `flatResourcesFromFeatures` | mul | V·· | 2 | — | `V:Traits/Drukhari/SoulHungerOutposts.xml:6` |
| `groupSize` | add | VA· | 2 | — | `V:Units/AstraMilitarum/LordCommissar.xml:204` |
| `hitpointsFactorFromMoraleDifference` | addMax, addMin | VA· | 2 | — | `V:Units/Eldar/FarseerSkyrunner.xml:206` |
| `meleeOverwatch` | add | VA· | 2 | — | `V:Traits/Tyranids/ChameleonicSkin.xml:6` |
| `minDamageFromHitpointsFraction` | add | V·· | 2 | — | `V:Traits/Gauss.xml:6` |
| `moraleLossFactorPerAllyInArea` | add, min | V·· | 2 | — | `V:Traits/Bosspole.xml:6` |
| `opponentDamage` | mul | VA· | 2 | — | `V:Traits/Tyranids/SingularPurpose.xml:14` |
| `opponentRangedAccuracy` | add | V·· | 2 | — | `V:Traits/Necrons/TargetRelayed.xml:13` |
| `attacksTaken` | mul | V·· | 1 | — | `V:Traits/Swarms.xml:11` |
| `boonOfChaosChance` | mulMax, mulMin | V·· | 1 | — | `V:Traits/ChaosSpaceMarines/WorthyOffering.xml:12` |
| `experienceGainRate` | base | V·· | 1 | — | `V:Blueprints/UnitTypeManager.xml:11` |
| `level` | add | V·· | 1 | — | `V:Items/ForbiddenKnowledge.xml:18` |
| `typeLimit` | add | V·· | 1 | — | `V:Traits/Unique.xml:6` |

## Стоимость/содержание

| Тег | Атрибуты | Где | Всего | Назначение | Пример |
|---|---|---|---:|---|---|
| `productionCost` | base, add, set, mul | VAD | 1071 | — | `V:Blueprints/UnitTypeManager.xml:21` |
| `influenceCost` | base, mul, add | VAD | 1019 | — | `V:Buildings/AdeptusMechanicus/Construction.xml:41` |
| `oreCost` | base, add, mul | VAD | 696 | — | `V:Buildings/AdeptusMechanicus/Aircraft.xml:7` |
| `energyUpkeep` | add, base, mul, mulMax, mulMin, max | VAD | 478 | — | `V:Buildings/AdeptusMechanicus/Aircraft.xml:10` |
| `energyCost` | base, add | VAD | 379 | — | `V:Buildings/Necrons/Aircraft.xml:7` |
| `slotsRequired` | base | VAD | 329 | — | `V:Buildings/AdeptusMechanicus/Aircraft.xml:9` |
| `populationRequired` | base | VAD | 328 | — | `V:Buildings/AdeptusMechanicus/Aircraft.xml:8` |
| `oreUpkeep` | base, add, mul, mulMax, mulMin, max | VAD | 307 | — | `V:Buildings/AdeptusMechanicus/Energy.xml:10` |
| `foodCost` | base, mul | VAD | 273 | — | `V:Units/AdeptusMechanicus/CyberneticaDatasmith.xml:36` |
| `foodUpkeep` | base, add, mul, mulMax, mulMin, max | VAD | 209 | — | `V:Traits/Summon.xml:7` |
| `requisitionsCost` | base, add | VA· | 171 | — | `V:Buildings/SistersOfBattle/Auxiliaries.xml:7` |
| `influenceUpkeep` | base, add, mul, max | VAD | 144 | — | `V:Buildings/SistersOfBattle/Auxiliaries.xml:10` |
| `requisitionsUpkeep` | base, add, max | VA· | 109 | — | `V:Buildings/SistersOfBattle/Energy.xml:10` |
| `biomassCost` | base, add, mul | VA· | 90 | — | `V:Buildings/Tyranids/Aircraft.xml:7` |
| `biomassUpkeep` | base, mul, add, max | VA· | 67 | — | `V:Buildings/Tyranids/Influence.xml:6` |
| `cargoSlotsRequired` | base, max, min, add | VAD | 26 | — | `V:Blueprints/UnitTypeManager.xml:10` |
| `movementCost` | add, max, min | VA· | 10 | — | `V:Features/Forest.xml:39` |
| `populationCost` | base | V·D | 9 | — | `V:Cities/ChaosSpaceMarines.xml:12` |
| `duplicateTypeCost` | mul | VA· | 3 | Удорожание повторного найма юнита того же типа — по названию; не подтверждено, считает ли только один тип [НЕ ПРОВЕРЕНО] | `V:Traits/Hero.xml:18` |
| `researchCost` | mul | VA· | 3 | — | `V:Traits/AdeptusMechanicus/EnslavedToThePast.xml:6` |
| `loyaltyUpkeep` | add | V·· | 1 | — | `V:Buildings/AstraMilitarum/Psykers.xml:10` |

## Экономика/город

| Тег | Атрибуты | Где | Всего | Назначение | Пример |
|---|---|---|---:|---|---|
| `influence` | add, mul | VAD | 294 | — | `V:Buildings/AdeptusMechanicus/Aircraft.xml:16` |
| `production` | add, mul | VAD | 219 | — | `V:Buildings/AdeptusMechanicus/Aircraft.xml:18` |
| `ore` | add, mul | VAD | 155 | — | `V:Buildings/AdeptusMechanicus/Aircraft.xml:17` |
| `energy` | add, mul | VAD | 138 | — | `V:Buildings/AdeptusMechanicus/Energy.xml:15` |
| `research` | add, mul, addMax, addMin | VAD | 130 | — | `V:Buildings/AdeptusMechanicus/Headquarters.xml:20` |
| `loyalty` | add, mul, addMax, addMin, mulMax, mulMin | VAD | 119 | — | `V:Buildings/AdeptusMechanicus/Headquarters.xml:16` |
| `food` | add, mul | VAD | 117 | — | `V:Buildings/AdeptusMechanicus/Aircraft.xml:15` |
| `populationLimit` | add, mul, addMax, addMin | VAD | 96 | — | `V:Buildings/AdeptusMechanicus/Headquarters.xml:19` |
| `requisitions` | add, mul | VA· | 60 | — | `V:Buildings/SistersOfBattle/Auxiliaries.xml:16` |
| `cityRadius` | add | VAD | 59 | — | `V:Buildings/AdeptusMechanicus/Headquarters.xml:13` |
| `growth` | mul, add | VAD | 56 | — | `V:Buildings/Drukhari/Construction.xml:15` |
| `biomass` | add, mul | VA· | 43 | — | `V:Buildings/Tyranids/Biomass.xml:15` |
| `buildingSlots` | max, add | VA· | 36 | — | `V:Features/Arctic.xml:12` |
| `influencePerKillValue` | add, addMax, addMin | VA· | 6 | — | `V:Traits/Drukhari/SoulHarvest.xml:7` |
| `loyaltyFromUtopiaType` | add | VA· | 6 | — | `V:Buildings/Tau/Headquarters.xml:7` |
| `researchPerExperience` | add, mul, max | VA· | 5 | — | `V:Items/ForbiddenKnowledge.xml:20` |
| `orePerKillValue` | add, mul | VA· | 4 | — | `V:Traits/Orks/Scavenger.xml:6` |
| `influencePerExperience` | addMax, addMin, max | V·D | 3 | — | `V:Items/ForbiddenKnowledge.xml:19` |
| `loyaltyFromUtopiaDuplicate` | add | VA· | 3 | — | `V:Buildings/Tau/Headquarters.xml:6` |
| `loyaltyPerCity` | add, base | VA· | 3 | — | `V:Blueprints/CityTypeManager.xml:7` |
| `researchPerKillValue` | add | VA· | 3 | — | `V:Traits/AdeptusMechanicus/DataBlessedAutosermon.xml:6` |
| `loyaltyPerTile` | add, base | V·· | 2 | — | `V:Cities/SistersOfBattle.xml:6` |
| `population` | add | VA· | 2 | — | `V:Factions/Tau.xml:469` |
| `energyFromAdjacentBuildings` | add | V·· | 1 | — | `V:Traits/AdeptusMechanicus/SolarReflectors.xml:11` |
| `foodFromAdjacentBuildings` | add | V·· | 1 | — | `V:Traits/AdeptusMechanicus/SoylensAcquisitionTeams.xml:11` |
| `influenceFromAdjacentBuildings` | add | V·· | 1 | — | `V:Traits/AdeptusMechanicus/FidorumVossPrime.xml:11` |
| `influencePerTile` | base | V·· | 1 | — | `V:Blueprints/CityTypeManager.xml:6` |
| `loyaltyFromAdjacentBuildings` | add | V·· | 1 | — | `V:Traits/AdeptusMechanicus/IconsOfTheOmnissiah.xml:11` |
| `oreFromAdjacentBuildings` | add | V·· | 1 | — | `V:Traits/AdeptusMechanicus/TriplexNecessity.xml:11` |
| `productionFromAdjacentBuildings` | add | V·· | 1 | — | `V:Traits/AdeptusMechanicus/TerranGeneralism.xml:11` |
| `researchFromAdjacentBuildings` | add | V·· | 1 | — | `V:Traits/AdeptusMechanicus/AdjacencyIntegration.xml:11` |

## Оценка ИИ

| Тег | Атрибуты | Где | Всего | Назначение | Пример |
|---|---|---|---:|---|---|
| `increaseInfantryScore` | base, set | VAD | 371 | — | `V:Units/AdeptusMechanicus/KataphronBreacher.xml:48` |
| `increaseVehiclesScore` | base | VAD | 340 | — | `V:Units/AdeptusMechanicus/ArmigerHelverin.xml:50` |
| `increaseHeroesScore` | base | VAD | 88 | — | `V:Units/AdeptusMechanicus/SkitariiMarshal.xml:51` |
| `increaseSupportScore` | base | VAD | 87 | — | `V:Units/AdeptusMechanicus/CyberneticaDatasmith.xml:53` |
| `increaseAircraftScore` | base | VAD | 82 | — | `V:Units/AdeptusMechanicus/ArchaeopterStratoraptor.xml:63` |
| `increaseLoyaltyScore` | base | VAD | 79 | — | `V:Buildings/AdeptusMechanicus/Loyalty.xml:22` |
| `increaseVehiclesProductionScore` | base | VAD | 54 | — | `V:Buildings/AdeptusMechanicus/Vehicles.xml:32` |
| `increaseInfluenceRadiusScore` | base | VAD | 40 | — | `V:Upgrades/AdeptusMechanicus/CityTier2.xml:6` |
| `increaseInfantryProductionScore` | base | VAD | 39 | — | `V:Buildings/AdeptusMechanicus/Infantry.xml:32` |
| `increasePopulationLimitScore` | base | VAD | 38 | — | `V:Buildings/AdeptusMechanicus/Housing.xml:22` |
| `increaseEnergyScore` | base | VAD | 28 | — | `V:Buildings/AdeptusMechanicus/Energy.xml:22` |
| `increaseColonizersScore` | base | VAD | 27 | — | `V:Units/AdeptusMechanicus/CyberneticaDatasmith.xml:52` |
| `increaseInfluenceScore` | base | VAD | 27 | — | `V:Buildings/AdeptusMechanicus/Influence.xml:22` |
| `increaseResearchScore` | base | VAD | 27 | — | `V:Buildings/AdeptusMechanicus/Research.xml:22` |
| `increaseAircraftProductionScore` | base | VA· | 24 | — | `V:Buildings/AdeptusMechanicus/Aircraft.xml:32` |
| `increaseConstructionScore` | base | VAD | 24 | — | `V:Buildings/AdeptusMechanicus/Construction.xml:32` |
| `increaseHeroesProductionScore` | base | VAD | 22 | — | `V:Buildings/AdeptusMechanicus/Heroes.xml:32` |
| `increaseOreScore` | base | VAD | 22 | — | `V:Buildings/AdeptusMechanicus/Ore.xml:22` |
| `increaseFoodScore` | base | VAD | 17 | — | `V:Buildings/AdeptusMechanicus/Food.xml:22` |
| `increaseColonizersProductionScore` | base | VAD | 16 | — | `V:Buildings/AdeptusMechanicus/Heroes.xml:31` |
| `increaseSupportProductionScore` | base | VA· | 5 | — | `V:Buildings/AstraMilitarum/Psykers.xml:31` |
| `increaseRequisitionsScore` | base | VA· | 3 | — | `V:Buildings/SistersOfBattle/Requisitions.xml:22` |
| `increaseBiomassScore` | base | VA· | 2 | — | `V:Buildings/Tyranids/Biomass.xml:22` |
| `increaseCitiesScore` | base | V·· | 2 | — | `V:Upgrades/Drukhari/RaiderFortress.xml:6` |
