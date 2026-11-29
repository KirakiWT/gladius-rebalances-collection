# Каталог эффектов (`<effects>`)

Колонка «Где»: V — оригинал игры, A — AllInOne, D — Chaos Demons Rework; `·` — нет в этом источнике. Число в скобках у атрибута — сколько раз он встречается. Примеры: `V:`/`A:`/`D:` + путь внутри `World/` соответствующего пакета + номер строки.

Все теги — прямые дети `<effects>`. Группа — условная (для поиска), не из игры. Колонка «Назначение» заполнена только там, где смысл подтверждён примерами или игровыми тестами; пустое («—») значит, что описание следует только из названия, поведение не проверялось.

Атрибуты значения (общие для числовых эффектов): `base`, `add`, `mul`, `set`, `min`, `max`, а также пары `addMin/addMax`, `mulMin/mulMax`, `minMin/minMax` для значений, зависящих от ранга трейта (см. `02_modifiers_effects.md`).

## Действие

| Тег | Атрибуты | Где | Всего | Назначение | Пример |
|---|---|---|---:|---|---|
| `addTrait` | name(1749), duration(1181), durationMin(16), durationMax(16), removeOnSourceDeath(2) | VAD | 1749 | Добавляет цели трейт `name`; `duration` — срок в ходах, без него — постоянно (по примерам) | `V:Factions/SpaceMarines.xml:449` |
| `removeFeature` | name(1679) | VAD | 1679 | Удаляет Feature `name` с клетки. Ванильный образец (Malanthrope) удаляет одни Feature и добавляет другой; тест пользователя: `removeFeature` + `addFeature` того же имени в пассивке обновлял территорию при перемещении | `V:Units/Tyranids/Malanthrope.xml:154` |
| `addFeature` | name(563), duration(555) | VAD | 563 | Создаёт Feature `name` на клетке; `duration` — срок в ходах | `V:Units/Tau/GravInhibitorDrone.xml:88` |
| `hitpoints` | add(173), addMax(27), addMin(25), mul(2), name(1), mulMin(1), mulMax(1) | VAD | 201 | Изменение текущего здоровья (лечение/урон), в отличие от `hitpointsMax` | `V:Factions/SistersOfBattle.xml:610` |
| `addUnit` | name(135), consumedAction(103), consumedMovement(103), levelMin(7), levelMax(6), level(1) | VAD | 135 | Создаёт юнита `name` (призыв) | `V:Factions/Drukhari.xml:445` |
| `removeTrait` | name(105) | VAD | 105 | Снимает трейт `name` с цели | `V:Factions/AdeptusMechanicus.xml:223` |
| `reveal` | — | VA· | 37 | — | `V:Factions/SpaceMarines.xml:392` |
| `effect` | blueprint(27), position(27), bone(27), rotation(13), name(4), portraitRenderQueue(2), renderQueue(2) | VAD | 27 | — | `V:Units/AstraMilitarum/VoidShieldGenerator.xml:16` |
| `removeUnit` | — | VAD | 18 | Удаляет юнита; в `Traits/Summon.xml` срабатывает при снятии трейта | `V:Factions/Eldar.xml:352` |
| `changePlayer` | — | VA· | 10 | — | `V:Factions/Eldar.xml:318` |
| `foundCity` | — | VA· | 5 | — | `V:Factions/Eldar.xml:361` |
| `addRandomBoonOfChaos` | — | VA· | 3 | — | `V:Units/ChaosSpaceMarines/DaemonPrince.xml:173` |
| `processUse` | action(3) | V·D | 3 | `action` — имя способности, которую запускает эффект (образец Possession) | `V:Traits/ChaosSpaceMarines/Possession.xml:33` |
| `consumeResources` | — | VA· | 2 | — | `V:Units/Tyranids/Malanthrope.xml:153` |

## Боевые и прочие параметры

| Тег | Атрибуты | Где | Всего | Назначение | Пример |
|---|---|---|---:|---|---|
| `strengthDamage` | base(1101), mul(73), add(41), set(10) | VAD | 1225 | — | `V:Units/Tau/Ethereal.xml:36` |
| `movementMax` | base(651), add(96), max(76), set(16), mul(8), addMin(4), addMax(4), mulMin(2), mulMax(2) | VAD | 853 | — | `V:Blueprints/UnitTypeManager.xml:20` |
| `armor` | base(708), add(62), set(16), addMin(13), addMax(13), mul(2), max(1) | VAD | 802 | — | `V:Blueprints/UnitTypeManager.xml:7` |
| `rangedAccuracy` | base(684), add(43), min(40), max(27), mul(13), set(4), addMin(3), addMax(3), mulMin(2), +1 | VAD | 789 | — | `V:Blueprints/UnitTypeManager.xml:22` |
| `hitpointsMax` | base(689), mul(61), set(16), add(10), mulMin(5), mulMax(5) | VAD | 781 | — | `V:Units/Tau/Ethereal.xml:29` |
| `moraleMax` | base(724), set(16), add(6), max(2), mul(1) | VAD | 749 | — | `V:Blueprints/UnitTypeManager.xml:18` |
| `attacks` | add(602), mul(51), mulMin(26), mulMax(26), addMin(5), addMax(5), base(2), max(1) | VAD | 687 | — | `V:Factions/AdeptusMechanicus.xml:449` |
| `rangedDamage` | add(607), mul(5), addMin(2), addMax(2) | VAD | 614 | — | `V:Weapons/PulseSubmunitionsCannon.xml:18` |
| `rangedArmorPenetration` | add(610), addMin(2), addMax(2) | VAD | 612 | — | `V:Traits/SistersOfBattle/CatechismOfRepugnance.xml:8` |
| `meleeAttacks` | base(526), set(16), mul(14), add(12), max(8), mulMin(7), mulMax(7) | VAD | 583 | — | `V:Blueprints/UnitTypeManager.xml:16` |
| `meleeAccuracy` | base(511), set(16), add(15), min(5), mulMin(2), mulMax(2), addMin(2), addMax(2), max(1), +1 | VAD | 552 | — | `V:Blueprints/UnitTypeManager.xml:15` |
| `consumedActionPoints` | max(346) | VAD | 346 | `max="0"` делает действие бесплатным по очкам действия (стандартный приём) | `V:Units/Eldar/HemlockWraithfighter.xml:83` |
| `consumedMovement` | max(235) | VAD | 235 | `max="0"` делает действие бесплатным по очкам передвижения (стандартный приём) | `V:Units/Necrons/FlayedOne.xml:143` |
| `damage` | mul(134), mulMin(39), mulMax(39), add(8), addMin(1), addMax(1) | VAD | 182 | — | `V:Units/Tau/CadreFireblade.xml:334` |
| `meleeArmorPenetration` | add(139), set(16), base(6) | VAD | 161 | — | `V:Blueprints/UnitTypeManager.xml:8` |
| `cooldown` | add(74), max(45), mul(40), addMin(1), addMax(1) | VAD | 160 | Изменение перезарядки способности (`add`/`mul`/`max`) | `V:Buildings/Tyranids/Infantry.xml:45` |
| `accuracy` | mul(71), add(39), min(21), max(20), addMin(8), addMax(8), mulMin(7), mulMax(7), addmin(1), +1 | VAD | 147 | — | `V:Units/Tau/CadreFireblade.xml:333` |
| `hitpointsFactorFromMax` | add(123), addMin(5), addMax(5) | VAD | 128 | — | `V:Units/Tau/RVarnaBattlesuit.xml:111` |
| `cargoSlots` | base(98) | VAD | 98 | — | `V:Blueprints/UnitTypeManager.xml:9` |
| `levelMax` | base(96) | VAD | 96 | — | `V:Blueprints/UnitTypeManager.xml:14` |
| `itemSlots` | base(81) | VAD | 81 | — | `V:Blueprints/UnitTypeManager.xml:13` |
| `invulnerableDamageReduction` | min(64), add(9), minMin(3), minMax(3), addMin(2), addMax(2) | VAD | 78 | — | `V:Traits/CombatShield.xml:6` |
| `armorPenetration` | add(67), min(5), addMin(3), addMax(3), mul(1) | VAD | 76 | — | `V:Traits/PrimaryWeapon.xml:6` |
| `morale` | add(45), addMin(23), addMax(23), max(2), mul(2) | VAD | 72 | — | `V:Factions/SistersOfBattle.xml:413` |
| `weaponDamage` | weapon(71) | VAD | 71 | — | `V:Factions/SpaceMarines.xml:425` |
| `feelNoPainDamageReduction` | add(49), addMin(10), addMax(10) | VAD | 59 | — | `V:Traits/SkullsForTheSkullThrone.xml:6` |
| `rangedDamageReduction` | add(45), min(5), addMin(4), addMax(4), max(2), minMin(2), minMax(2) | VAD | 58 | — | `V:Traits/Pinned.xml:21` |
| `movement` | add(41), mul(3), min(2), mulMin(1), mulMax(1) | VAD | 47 | — | `V:Units/SistersOfBattle/Zephyrim.xml:116` |
| `meleeDamage` | add(20), set(12), base(5), mulMin(3), mulMax(3), mul(2) | VAD | 42 | — | `V:Traits/Hammerhand.xml:6` |
| `moraleLossFactor` | add(30), addMin(2), addMax(2), mul(2), mulMin(2), mulMax(2), base(1) | VAD | 37 | — | `V:Blueprints/UnitTypeManager.xml:17` |
| `sight` | base(25), add(9) | VAD | 34 | — | `V:Blueprints/UnitTypeManager.xml:23` |
| `supportSystemSlots` | add(25), addMin(2), addMax(2) | VA· | 27 | — | `V:Traits/Tau/VelocityTracker.xml:18` |
| `rangedDamageReductionBypass` | add(25) | VA· | 25 | — | `V:Traits/LinebreakerBombardment.xml:14` |
| `damageTaken` | mul(12), mulMin(7), mulMax(7), max(1) | VAD | 20 | — | `V:Traits/Shaken.xml:12` |
| `rangeMax` | add(17), mulMin(1), mulMax(1), max(1) | VA· | 19 | — | `V:Units/Tau/CadreFireblade.xml:335` |
| `lifeStealFactor` | add(14), addMin(5), addMax(5) | VAD | 19 | — | `V:Traits/CurseOfTheWalkingPox.xml:15` |
| `rangedAttacks` | mul(11), mulMin(4), mulMax(4), add(3) | VAD | 18 | — | `V:Traits/GunnersKillOnSight.xml:6` |
| `healingRate` | mul(11), add(5), base(1) | VAD | 17 | — | `V:Blueprints/UnitTypeManager.xml:12` |
| `meleeDamageReduction` | add(14), addMin(2), addMax(2) | VAD | 16 | — | `V:Traits/Flail.xml:6` |
| `additionalMembersHit` | add(13), addMin(1), addMax(1) | V·D | 14 | — | `V:Traits/Template.xml:6` |
| `biomassOnConsume` | add(11), max(1) | VA· | 12 | — | `V:Features/Tundra.xml:11` |
| `actionPointsMax` | max(7), base(2), add(2) | VAD | 11 | — | `V:Blueprints/UnitTypeManager.xml:6` |
| `damageReturnFactor` | add(9), addMin(2), addMax(2) | VA· | 11 | — | `V:Traits/RepulsorGrid.xml:18` |
| `groupSizeMax` | add(11) | ·A· | 11 | — | `A:Traits/AstraMilitarum/Granadelaunchers.xml:6` |
| `circumstanceMeleeDamage` | mul(10) | VAD | 10 | — | `V:Traits/Weakened.xml:7` |
| `witchfireDamageReduction` | add(5), min(5) | V·D | 10 | — | `V:Traits/RelicPlating.xml:6` |
| `actionPoints` | add(8) | VAD | 8 | — | `V:Units/Drukhari/Archon.xml:298` |
| `preventOverwatch` | add(7) | VA· | 7 | — | `V:Traits/Pinned.xml:39` |
| `moraleRegeneration` | max(4), base(1), mul(1) | VAD | 6 | — | `V:Blueprints/UnitTypeManager.xml:19` |
| `cityDamageReduction` | add(6) | VA· | 6 | — | `V:Traits/Outpost.xml:15` |
| `preventEnemyOverwatch` | add(6) | VAD | 6 | — | `V:Traits/Infiltrate.xml:6` |
| `influencePerCombatFromUpkeepFactor` | mul(4), add(2) | VA· | 6 | — | `V:Traits/Orks/ProphetOfTheWaaagh.xml:6` |
| `damageSelfFactor` | add(4), addMin(1), addMax(1) | V·D | 5 | — | `V:Traits/GetsHot.xml:11` |
| `rangedInvulnerableDamageReduction` | min(5) | V·· | 5 | — | `V:Traits/TelekineDome.xml:6` |
| `ignoreZoneOfControl` | add(5) | VA· | 5 | — | `V:Traits/HitAndRun.xml:6` |
| `monolithicBuildingsBonus` | add(5) | VA· | 5 | — | `V:Traits/AdeptusMechanicus/LucianSpecialisation.xml:20` |
| `lifeStealRadius` | add(4) | VAD | 4 | — | `V:Traits/LifeSteal.xml:7` |
| `monolithicBuildingsPenalty` | add(4) | VA· | 4 | — | `V:Traits/AdeptusMechanicus/MonolithicBuildings.xml:21` |
| `radius` | add(3) | VA· | 3 | — | `V:Units/Tyranids/Headquarters.xml:75` |
| `heroDamageReduction` | add(3) | VAD | 3 | — | `V:Traits/Hero.xml:13` |
| `ignoreLineOfSight` | add(3) | V·· | 3 | — | `V:Traits/SeekerMissile.xml:13` |
| `deathExperience` | max(3) | VA· | 3 | — | `V:Traits/IronWill.xml:6` |
| `deathMorale` | max(3) | VA· | 3 | — | `V:Traits/IronWill.xml:7` |
| `opponentAccuracy` | mul(3) | VA· | 3 | — | `V:Traits/SistersOfBattle/Quarry.xml:13` |
| `energyFromExperienceValueFactor` | add(3) | VA· | 3 | — | `V:Traits/Eldar/SpiritPreservation.xml:8` |
| `groupSize` | add(2) | VA· | 2 | — | `V:Units/AstraMilitarum/LordCommissar.xml:204` |
| `hitpointsFactorFromMoraleDifference` | addMin(2), addMax(2) | VA· | 2 | — | `V:Units/Eldar/FarseerSkyrunner.xml:206` |
| `minDamageFromHitpointsFraction` | add(2) | V·· | 2 | — | `V:Traits/Gauss.xml:6` |
| `damageFromHitpoints` | max(2) | V·· | 2 | — | `V:Traits/Gauss.xml:7` |
| `moraleLossFactorPerAllyInArea` | add(2), min(1) | V·· | 2 | — | `V:Traits/Bosspole.xml:6` |
| `opponentRangedAccuracy` | add(2) | V·· | 2 | — | `V:Traits/Tau/TargetAcquired.xml:14` |
| `flatResourcesFromFeatures` | mul(2) | V·· | 2 | — | `V:Traits/Eldar/ReturnOfTheAeldari.xml:6` |
| `meleeOverwatch` | add(2) | VA· | 2 | — | `V:Traits/Tyranids/ChameleonicSkin.xml:6` |
| `opponentDamage` | mul(2) | VA· | 2 | — | `V:Traits/Tyranids/SingularPurpose.xml:14` |
| `meleeDamageTaken` | mul(2) | ·AD | 2 | — | `A:Traits/ChaosSpaceMarines/MarkOfTzeentch.xml:7` |
| `experienceGainRate` | base(1) | V·· | 1 | — | `V:Blueprints/UnitTypeManager.xml:11` |
| `level` | add(1) | V·· | 1 | — | `V:Items/ForbiddenKnowledge.xml:18` |
| `attacksTaken` | mul(1) | V·· | 1 | — | `V:Traits/Swarms.xml:11` |
| `typeLimit` | add(1) | V·· | 1 | — | `V:Traits/Unique.xml:6` |
| `boonOfChaosChance` | mulMin(1), mulMax(1) | V·· | 1 | — | `V:Traits/ChaosSpaceMarines/WorthyOffering.xml:12` |

## Стоимость/содержание

| Тег | Атрибуты | Где | Всего | Назначение | Пример |
|---|---|---|---:|---|---|
| `productionCost` | base(1004), add(46), set(16), mul(1) | VAD | 1067 | — | `V:Buildings/Tau/Ore.xml:6` |
| `influenceCost` | base(767), mul(252), add(38) | VAD | 1057 | — | `V:Buildings/Tau/Construction.xml:41` |
| `oreCost` | base(720), add(16), mul(3) | VAD | 739 | — | `V:Buildings/Tau/Ore.xml:7` |
| `energyUpkeep` | add(276), base(183), mul(8), mulMin(2), mulMax(2), max(1) | VAD | 470 | — | `V:Buildings/Tau/Ore.xml:10` |
| `energyCost` | base(415), add(2) | VAD | 417 | — | `V:Buildings/Necrons/Ore.xml:8` |
| `slotsRequired` | base(329) | VAD | 329 | — | `V:Buildings/Tau/Ore.xml:9` |
| `populationRequired` | base(328) | VAD | 328 | — | `V:Buildings/Tau/Ore.xml:8` |
| `foodCost` | base(318), mul(1) | VAD | 319 | — | `V:Units/Tau/Ethereal.xml:28` |
| `oreUpkeep` | base(236), add(59), mul(8), mulMin(2), mulMax(2), max(1) | VAD | 306 | — | `V:Buildings/Tau/Energy.xml:10` |
| `foodUpkeep` | base(187), add(12), mul(8), mulMin(2), mulMax(2), max(1) | VAD | 210 | — | `V:Units/Tau/StealthBattlesuit.xml:27` |
| `requisitionsCost` | base(168), add(4) | VA· | 172 | — | `V:Buildings/SistersOfBattle/Influence.xml:7` |
| `influenceUpkeep` | base(94), add(38), mul(12), max(1) | VAD | 145 | — | `V:Buildings/SistersOfBattle/Auxiliaries.xml:10` |
| `requisitionsUpkeep` | base(103), add(6), max(1) | VA· | 110 | — | `V:Buildings/SistersOfBattle/Energy.xml:10` |
| `biomassCost` | base(87), mul(4), add(2) | VA· | 93 | — | `V:Buildings/Tyranids/Influence.xml:7` |
| `biomassUpkeep` | base(57), mul(7), add(2), max(1) | VA· | 67 | — | `V:Buildings/Tyranids/Influence.xml:6` |
| `cargoSlotsRequired` | base(16), min(6), max(6), add(4) | VAD | 26 | — | `V:Blueprints/UnitTypeManager.xml:10` |
| `movementCost` | add(6), min(2), max(2) | VA· | 10 | — | `V:Traits/ClusterMines.xml:16` |
| `populationCost` | base(8) | V·D | 8 | — | `V:Cities/ChaosSpaceMarines.xml:12` |
| `duplicateTypeCost` | mul(3) | VA· | 3 | Удорожание повторного найма юнита того же типа; считает экземпляры одного типа, не нескольких разных (по разбору в чатах, в игре не проверялось; запись о релизе 1.5.4 на форуме Slitherine) | `V:Traits/Hero.xml:18` |
| `researchCost` | mul(3) | VA· | 3 | — | `V:Traits/AdeptusMechanicus/StygianEnlightenment.xml:6` |
| `loyaltyUpkeep` | add(1) | V·· | 1 | — | `V:Buildings/AstraMilitarum/Psykers.xml:10` |

## Экономика/город

| Тег | Атрибуты | Где | Всего | Назначение | Пример |
|---|---|---|---:|---|---|
| `influence` | add(247), mul(47) | VAD | 294 | — | `V:Buildings/Tau/Influence.xml:15` |
| `production` | add(157), mul(60) | VAD | 217 | — | `V:Buildings/Tau/Infantry.xml:17` |
| `ore` | add(120), mul(35) | VAD | 155 | — | `V:Buildings/Tau/Ore.xml:15` |
| `energy` | add(105), mul(29) | VAD | 134 | — | `V:Buildings/Tau/Headquarters.xml:16` |
| `research` | add(102), mul(26), addMin(2), addMax(2) | VAD | 130 | — | `V:Buildings/Tau/Headquarters.xml:22` |
| `loyalty` | add(90), mul(24), addMin(3), addMax(3), mulMin(2), mulMax(2) | VAD | 119 | — | `V:Buildings/Tau/Headquarters.xml:18` |
| `food` | add(84), mul(33) | VAD | 117 | — | `V:Buildings/Tau/Headquarters.xml:17` |
| `populationLimit` | add(93), mul(2), addMin(1), addMax(1) | VAD | 96 | — | `V:Buildings/Tau/Headquarters.xml:21` |
| `requisitions` | add(41), mul(19) | VA· | 60 | — | `V:Buildings/SistersOfBattle/Requisitions.xml:15` |
| `cityRadius` | add(59) | VAD | 59 | — | `V:Buildings/Tau/Headquarters.xml:15` |
| `growth` | mul(50), add(3) | VAD | 53 | — | `V:Buildings/Eldar/Construction.xml:15` |
| `biomass` | add(27), mul(16) | VA· | 43 | — | `V:Buildings/Tyranids/Headquarters.xml:13` |
| `buildingSlots` | max(19), add(17) | VA· | 36 | — | `V:Features/PromethiumRelayPipes.xml:34` |
| `loyaltyFromUtopiaType` | add(6) | VA· | 6 | — | `V:Buildings/Tau/Headquarters.xml:7` |
| `influencePerKillValue` | add(5), addMin(1), addMax(1) | VA· | 6 | — | `V:Traits/Drukhari/SoulHunger.xml:6` |
| `researchPerExperience` | add(2), mul(2), max(1) | VA· | 5 | — | `V:Items/ForbiddenKnowledge.xml:20` |
| `orePerKillValue` | add(2), mul(2) | VA· | 4 | — | `V:Traits/Orks/Scavenger.xml:6` |
| `loyaltyFromUtopiaDuplicate` | add(3) | VA· | 3 | — | `V:Buildings/Tau/Headquarters.xml:6` |
| `loyaltyPerCity` | add(2), base(1) | VA· | 3 | — | `V:Blueprints/CityTypeManager.xml:7` |
| `influencePerExperience` | addMin(2), addMax(2), max(1) | V·D | 3 | — | `V:Items/ForbiddenKnowledge.xml:19` |
| `researchPerKillValue` | add(3) | VA· | 3 | — | `V:Traits/AdeptusMechanicus/DataBlessedAutosermon.xml:6` |
| `population` | add(2) | VA· | 2 | — | `V:Factions/Tau.xml:469` |
| `loyaltyPerTile` | base(1), add(1) | V·· | 2 | — | `V:Cities/SistersOfBattle.xml:6` |
| `influencePerTile` | base(1) | V·· | 1 | — | `V:Blueprints/CityTypeManager.xml:6` |
| `foodFromAdjacentBuildings` | add(1) | V·· | 1 | — | `V:Traits/AdeptusMechanicus/SoylensAcquisitionTeams.xml:11` |
| `energyFromAdjacentBuildings` | add(1) | V·· | 1 | — | `V:Traits/AdeptusMechanicus/SolarReflectors.xml:11` |
| `productionFromAdjacentBuildings` | add(1) | V·· | 1 | — | `V:Traits/AdeptusMechanicus/TerranGeneralism.xml:11` |
| `influenceFromAdjacentBuildings` | add(1) | V·· | 1 | — | `V:Traits/AdeptusMechanicus/FidorumVossPrime.xml:11` |
| `loyaltyFromAdjacentBuildings` | add(1) | V·· | 1 | — | `V:Traits/AdeptusMechanicus/IconsOfTheOmnissiah.xml:11` |
| `oreFromAdjacentBuildings` | add(1) | V·· | 1 | — | `V:Traits/AdeptusMechanicus/TriplexNecessity.xml:11` |
| `researchFromAdjacentBuildings` | add(1) | V·· | 1 | — | `V:Traits/AdeptusMechanicus/AdjacencyIntegration.xml:11` |

## Оценка ИИ

| Тег | Атрибуты | Где | Всего | Назначение | Пример |
|---|---|---|---:|---|---|
| `increaseInfantryScore` | base(366), set(1) | VAD | 367 | — | `V:Upgrades/Tau/ExtraInfantryArmour.xml:6` |
| `increaseVehiclesScore` | base(341) | VAD | 341 | — | `V:Upgrades/Tau/ExtraVehicleArmour.xml:10` |
| `increaseHeroesScore` | base(88) | VAD | 88 | — | `V:Upgrades/Orks/EavyArmour.xml:7` |
| `increaseSupportScore` | base(87) | VAD | 87 | — | `V:Upgrades/Orks/MeleeDamage.xml:7` |
| `increaseAircraftScore` | base(82) | VAD | 82 | — | `V:Upgrades/Tau/BoltDamage.xml:7` |
| `increaseLoyaltyScore` | base(79) | VAD | 79 | — | `V:Buildings/Tau/Loyalty.xml:22` |
| `increaseVehiclesProductionScore` | base(54) | VAD | 54 | — | `V:Buildings/Tau/MonstrousCreatures.xml:32` |
| `increaseInfluenceRadiusScore` | base(40) | VAD | 40 | — | `V:Upgrades/Tau/CityTier2.xml:6` |
| `increaseInfantryProductionScore` | base(39) | VAD | 39 | — | `V:Buildings/Tau/Infantry.xml:31` |
| `increasePopulationLimitScore` | base(38) | VAD | 38 | — | `V:Buildings/Tau/Housing.xml:22` |
| `increaseEnergyScore` | base(28) | VAD | 28 | — | `V:Buildings/Tau/Energy.xml:22` |
| `increaseInfluenceScore` | base(27) | VAD | 27 | — | `V:Buildings/Tau/Influence.xml:22` |
| `increaseResearchScore` | base(27) | VAD | 27 | — | `V:Buildings/Tau/Research.xml:22` |
| `increaseColonizersScore` | base(27) | VAD | 27 | — | `V:Units/Tau/GhostkeelBattlesuit.xml:54` |
| `increaseConstructionScore` | base(24) | VAD | 24 | — | `V:Buildings/Tau/Construction.xml:32` |
| `increaseAircraftProductionScore` | base(24) | VA· | 24 | — | `V:Buildings/Tau/Aircraft.xml:31` |
| `increaseOreScore` | base(22) | VAD | 22 | — | `V:Buildings/Tau/Ore.xml:22` |
| `increaseHeroesProductionScore` | base(22) | VAD | 22 | — | `V:Buildings/Tau/Heroes.xml:31` |
| `increaseFoodScore` | base(17) | VAD | 17 | — | `V:Buildings/Tau/Food.xml:22` |
| `increaseColonizersProductionScore` | base(16) | VAD | 16 | — | `V:Buildings/AstraMilitarum/Upgrades.xml:31` |
| `increaseSupportProductionScore` | base(5) | VA· | 5 | — | `V:Buildings/Tau/MonstrousCreatures.xml:31` |
| `increaseRequisitionsScore` | base(3) | VA· | 3 | — | `V:Buildings/SistersOfBattle/Requisitions.xml:22` |
| `increaseBiomassScore` | base(2) | VA· | 2 | — | `V:Buildings/Tyranids/Biomass.xml:22` |
| `increaseCitiesScore` | base(2) | V·· | 2 | — | `V:Upgrades/Eldar/WebwayRedoubt.xml:6` |
