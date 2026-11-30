# Каталог эффектов (`<effects>`)

> Сгенерировано `Documentation/tools/build_catalogs.py` (2026-11-30, HEAD `f6850ec`). Вручную не править. Пояснения — в `tools/gloss.json`. Правила — `../DOC_RULES.md`.

Колонка «Где»: V — оригинал игры, A — AllInOne, D — Chaos Demons Rework; `·` — нет в этом источнике. Число в скобках у атрибута — сколько раз он встречается. Примеры: `V:`/`A:`/`D:` + путь внутри `World/` соответствующего пакета + номер строки. Если путь или строка изменились, ищите тег в указанном XML-контексте. Образцами правильности служат только V и A. Метки в «Назначении» — по `../DOC_RULES.md`, §2.
Учитываются только файлы `.xml` под `World/` в V+A+D, которые разбирает строгий парсер. Файлы `.xml.ext` и ошибки разбора в подсчёт не входят.

Все теги — прямые дети `<effects>`. Группа — условная (для поиска), не из игры. Колонка «Назначение» заполнена только там, где смысл подтверждён; «—» значит: описание следует только из названия, поведение не проверялось.

Атрибуты значения числовых эффектов: `base`, `add`, `mul`, `set` (устарел, см. `02_modifiers_effects.md`), `min`, `max`, пары `addMin/addMax`, `mulMin/mulMax`, `minMin/minMax` (ранги).

## Действие

| Тег | Атрибуты | Где | Всего | Назначение | Пример |
|---|---|---|---:|---|---|
| `addTrait` | name(1749), duration(1181), durationMax(16), durationMin(16), removeOnSourceDeath(2) | VAD | 1749 | Добавляет цели трейт `name`; `duration` — срок в ходах, без него — постоянно [ОБРАЗЕЦ] | `V:Cities/AstraMilitarum.xml:19` |
| `removeFeature` | name(1679) | VAD | 1679 | Удаляет Feature `name` с клетки [ОБРАЗЕЦ: `V:Units/Tyranids/Malanthrope.xml` удаляет одни Feature и добавляет другой]. `removeFeature` и `addFeature` того же имени в пассивке обновляли территорию при перемещении [ТЕСТ] | `V:Traits/ClusterMines.xml:29` |
| `addFeature` | name(563), duration(555) | VAD | 563 | Создаёт Feature `name` на клетке; `duration` — срок в ходах [ОБРАЗЕЦ] | `V:Traits/Orks/CreateOrkoidFungusOnDeath.xml:6` |
| `hitpoints` | add(173), addMax(27), addMin(25), mul(2), mulMax(1), mulMin(1), name(1) | VAD | 201 | — | `V:Factions/SistersOfBattle.xml:610` |
| `addUnit` | name(135), consumedAction(103), consumedMovement(103), levelMin(7), levelMax(6), level(1) | VAD | 135 | — | `V:Factions/Drukhari.xml:445` |
| `removeTrait` | name(105) | VAD | 105 | — | `V:Factions/AdeptusMechanicus.xml:223` |
| `reveal` | — | VA· | 37 | — | `V:Factions/SpaceMarines.xml:392` |
| `effect` | blueprint(27), bone(27), position(27), rotation(13), name(4), portraitRenderQueue(2), renderQueue(2) | VAD | 27 | — | `V:Units/AdeptusMechanicus/FulguriteElectroPriest.xml:14` |
| `removeUnit` | — | VAD | 18 | Удаляет юнита; в `V:Traits/Summon.xml` срабатывает при снятии трейта [ОБРАЗЕЦ] | `V:Factions/Drukhari.xml:399` |
| `changePlayer` | — | VA· | 10 | — | `V:Factions/Drukhari.xml:365` |
| `foundCity` | — | VA· | 5 | — | `V:Factions/Drukhari.xml:408` |
| `addRandomBoonOfChaos` | — | VA· | 3 | — | `V:Traits/ChaosSpaceMarines/GiftOfMutation.xml:6` |
| `processUse` | action(3) | V·D | 3 | `action` — имя способности, которую запускает эффект [ОБРАЗЕЦ: `V:Traits/ChaosSpaceMarines/Possession.xml`] | `V:Traits/ChaosSpaceMarines/Possession.xml:33` |
| `consumeResources` | — | VA· | 2 | — | `V:Units/Tyranids/Malanthrope.xml:153` |

## Боевые и прочие параметры

| Тег | Атрибуты | Где | Всего | Назначение | Пример |
|---|---|---|---:|---|---|
| `strengthDamage` | base(1101), mul(73), add(41), set(10) | VAD | 1225 | — | `V:Units/AdeptusMechanicus/ArmigerHelverin.xml:36` |
| `movementMax` | base(651), add(96), max(76), set(16), mul(8), addMax(4), addMin(4), mulMax(2), mulMin(2) | VAD | 853 | — | `V:Blueprints/UnitTypeManager.xml:20` |
| `armor` | base(708), add(62), set(16), addMax(13), addMin(13), mul(2), max(1) | VAD | 802 | — | `V:Blueprints/UnitTypeManager.xml:7` |
| `rangedAccuracy` | base(684), add(43), min(40), max(27), mul(13), set(4), addMax(3), addMin(3), mulMax(2), +1 | VAD | 789 | — | `V:Blueprints/UnitTypeManager.xml:22` |
| `hitpointsMax` | base(689), mul(61), set(16), add(10), mulMax(5), mulMin(5) | VAD | 781 | — | `V:Traits/Artefacts/Hitpoints.xml:11` |
| `moraleMax` | base(724), set(16), add(6), max(2), mul(1) | VAD | 749 | — | `V:Blueprints/UnitTypeManager.xml:18` |
| `attacks` | add(602), mul(51), mulMax(26), mulMin(26), addMax(5), addMin(5), base(2), max(1) | VAD | 687 | — | `V:Factions/AdeptusMechanicus.xml:449` |
| `rangedDamage` | add(607), mul(5), addMax(2), addMin(2) | VAD | 614 | — | `V:Weapons/Afflicted.xml:9` |
| `rangedArmorPenetration` | add(610), addMax(2), addMin(2) | VAD | 612 | — | `V:Traits/SistersOfBattle/CatechismOfRepugnance.xml:8` |
| `meleeAttacks` | base(526), set(16), mul(14), add(12), max(8), mulMax(7), mulMin(7) | VAD | 583 | — | `V:Blueprints/UnitTypeManager.xml:16` |
| `meleeAccuracy` | base(511), set(16), add(15), min(5), addMax(2), addMin(2), mulMax(2), mulMin(2), max(1), +1 | VAD | 552 | — | `V:Blueprints/UnitTypeManager.xml:15` |
| `consumedActionPoints` | max(346) | VAD | 346 | Запись `max="0"` — самый частый вид; фактическое действие в игре не проверялось [НЕ ПРОВЕРЕНО] | `V:Units/Drukhari/Archon.xml:118` |
| `consumedMovement` | max(235) | VAD | 235 | Запись `max="0"` — самый частый вид; фактическое действие в игре не проверялось [НЕ ПРОВЕРЕНО] | `V:Traits/AdeptusMechanicus/DartingHunters.xml:6` |
| `damage` | mul(134), mulMax(39), mulMin(39), add(8), addMax(1), addMin(1) | VAD | 182 | — | `V:Traits/Bladestorm.xml:6` |
| `meleeArmorPenetration` | add(139), set(16), base(6) | VAD | 161 | — | `V:Blueprints/UnitTypeManager.xml:8` |
| `cooldown` | add(74), max(45), mul(40), addMax(1), addMin(1) | VAD | 160 | Меняет перезарядку способности (`add="-1"` и т.п.) [ВИКИ] | `V:Buildings/Tyranids/Aircraft.xml:46` |
| `accuracy` | mul(71), add(39), min(21), max(20), addMax(8), addMin(8), mulMax(7), mulMin(7), addmax(1), +1 | VAD | 147 | — | `V:Traits/ArmoriumCherub.xml:6` |
| `hitpointsFactorFromMax` | add(123), addMax(5), addMin(5) | VAD | 128 | — | `V:Items/RecoveryPackage.xml:23` |
| `cargoSlots` | base(98) | VAD | 98 | — | `V:Blueprints/UnitTypeManager.xml:9` |
| `levelMax` | base(96) | VAD | 96 | — | `V:Blueprints/UnitTypeManager.xml:14` |
| `itemSlots` | base(81) | VAD | 81 | — | `V:Blueprints/UnitTypeManager.xml:13` |
| `invulnerableDamageReduction` | min(64), add(9), minMax(3), minMin(3), addMax(2), addMin(2) | VAD | 78 | — | `V:Traits/BruteShield.xml:7` |
| `armorPenetration` | add(67), min(5), addMax(3), addMin(3), mul(1) | VAD | 76 | — | `V:Traits/Armourbane.xml:6` |
| `morale` | add(45), addMax(23), addMin(23), max(2), mul(2) | VAD | 72 | — | `V:Factions/SistersOfBattle.xml:413` |
| `weaponDamage` | weapon(71) | VAD | 71 | — | `V:Factions/AdeptusMechanicus.xml:466` |
| `feelNoPainDamageReduction` | add(49), addMax(10), addMin(10) | VAD | 59 | — | `V:Traits/FeelNoPain.xml:11` |
| `rangedDamageReduction` | add(45), min(5), addMax(4), addMin(4), max(2), minMax(2), minMin(2) | VAD | 58 | — | `V:Traits/BolsterDefences.xml:6` |
| `movement` | add(41), mul(3), min(2), mulMax(1), mulMin(1) | VAD | 47 | — | `V:Traits/ChaosSpaceMarines/FireFrenzy.xml:6` |
| `meleeDamage` | add(20), set(12), base(5), mulMax(3), mulMin(3), mul(2) | VAD | 42 | — | `V:Traits/Hammerhand.xml:6` |
| `moraleLossFactor` | add(30), addMax(2), addMin(2), mul(2), mulMax(2), mulMin(2), base(1) | VAD | 37 | — | `V:Blueprints/UnitTypeManager.xml:17` |
| `sight` | base(25), add(9) | VAD | 34 | — | `V:Blueprints/UnitTypeManager.xml:23` |
| `supportSystemSlots` | add(25), addMax(2), addMin(2) | VA· | 27 | — | `V:Traits/Tau/AdvancedTargetingSystem.xml:11` |
| `rangedDamageReductionBypass` | add(25) | VA· | 25 | — | `V:Traits/IgnoresCover.xml:6` |
| `damageTaken` | mul(12), mulMax(7), mulMin(7), max(1) | VAD | 20 | — | `V:Traits/AversionToLight.xml:18` |
| `lifeStealFactor` | add(14), addMax(5), addMin(5) | VAD | 19 | — | `V:Traits/CurseOfTheWalkingPox.xml:15` |
| `rangeMax` | add(17), max(1), mulMax(1), mulMin(1) | VA· | 19 | — | `V:Traits/SeekerMissile.xml:25` |
| `rangedAttacks` | mul(11), mulMax(4), mulMin(4), add(3) | VAD | 18 | — | `V:Traits/GunnersKillOnSight.xml:6` |
| `healingRate` | mul(11), add(5), base(1) | VAD | 17 | — | `V:Blueprints/UnitTypeManager.xml:12` |
| `meleeDamageReduction` | add(14), addMax(2), addMin(2) | VAD | 16 | — | `V:Traits/Flail.xml:6` |
| `additionalMembersHit` | add(13), addMax(1), addMin(1) | V·D | 14 | — | `V:Traits/ApocalypticBarrage.xml:6` |
| `biomassOnConsume` | add(11), max(1) | VA· | 12 | — | `V:Features/Arctic.xml:11` |
| `actionPointsMax` | max(7), add(2), base(2) | VAD | 11 | — | `V:Blueprints/UnitTypeManager.xml:6` |
| `damageReturnFactor` | add(9), addMax(2), addMin(2) | VA· | 11 | — | `V:Traits/RepulsorGrid.xml:18` |
| `groupSizeMax` | add(11) | ·A· | 11 | — | `A:Traits/AdeptusMechanicus/ElectromancerHighVoltage.xml:7` |
| `circumstanceMeleeDamage` | mul(10) | VAD | 10 | — | `V:Traits/FuriousCharge.xml:6` |
| `witchfireDamageReduction` | add(5), min(5) | V·D | 10 | — | `V:Traits/PsychicHood.xml:6` |
| `actionPoints` | add(8) | VAD | 8 | — | `V:Units/Drukhari/Archon.xml:308` |
| `preventOverwatch` | add(7) | VA· | 7 | — | `V:Traits/Barrage.xml:7` |
| `cityDamageReduction` | add(6) | VA· | 6 | — | `V:Traits/City.xml:11` |
| `influencePerCombatFromUpkeepFactor` | mul(4), add(2) | VA· | 6 | — | `V:Traits/Orks/MightMakesRight.xml:6` |
| `moraleRegeneration` | max(4), base(1), mul(1) | VAD | 6 | — | `V:Blueprints/UnitTypeManager.xml:19` |
| `preventEnemyOverwatch` | add(6) | VAD | 6 | — | `V:Traits/Infiltrate.xml:6` |
| `damageSelfFactor` | add(4), addMax(1), addMin(1) | V·D | 5 | — | `V:Traits/GetsHot.xml:11` |
| `ignoreZoneOfControl` | add(5) | VA· | 5 | — | `V:Traits/HitAndRun.xml:6` |
| `monolithicBuildingsBonus` | add(5) | VA· | 5 | — | `V:Traits/AdeptusMechanicus/LucianSpecialisation.xml:20` |
| `rangedInvulnerableDamageReduction` | min(5) | V·· | 5 | — | `V:Traits/TelekineDome.xml:6` |
| `lifeStealRadius` | add(4) | VAD | 4 | — | `V:Traits/LifeSteal.xml:7` |
| `monolithicBuildingsPenalty` | add(4) | VA· | 4 | — | `V:Traits/AdeptusMechanicus/MonolithicBuildings.xml:21` |
| `deathExperience` | max(3) | VA· | 3 | — | `V:Traits/IronWill.xml:6` |
| `deathMorale` | max(3) | VA· | 3 | — | `V:Traits/IronWill.xml:7` |
| `energyFromExperienceValueFactor` | add(3) | VA· | 3 | — | `V:Traits/Eldar/SpiritPreservation.xml:8` |
| `heroDamageReduction` | add(3) | VAD | 3 | — | `V:Traits/Hero.xml:13` |
| `ignoreLineOfSight` | add(3) | V·· | 3 | — | `V:Traits/Barrage.xml:6` |
| `opponentAccuracy` | mul(3) | VA· | 3 | — | `V:Traits/SistersOfBattle/Quarry.xml:13` |
| `radius` | add(3) | VA· | 3 | — | `V:Units/Tyranids/Headquarters.xml:75` |
| `damageFromHitpoints` | max(2) | V·· | 2 | — | `V:Traits/Gauss.xml:7` |
| `flatResourcesFromFeatures` | mul(2) | V·· | 2 | — | `V:Traits/Drukhari/SoulHungerOutposts.xml:6` |
| `groupSize` | add(2) | VA· | 2 | — | `V:Units/AstraMilitarum/LordCommissar.xml:204` |
| `hitpointsFactorFromMoraleDifference` | addMax(2), addMin(2) | VA· | 2 | — | `V:Units/Eldar/FarseerSkyrunner.xml:206` |
| `meleeDamageTaken` | mul(2) | ·AD | 2 | — | `A:Traits/ChaosSpaceMarines/MarkOfTzeentch.xml:7` |
| `meleeOverwatch` | add(2) | VA· | 2 | — | `V:Traits/Tyranids/ChameleonicSkin.xml:6` |
| `minDamageFromHitpointsFraction` | add(2) | V·· | 2 | — | `V:Traits/Gauss.xml:6` |
| `moraleLossFactorPerAllyInArea` | add(2), min(1) | V·· | 2 | — | `V:Traits/Bosspole.xml:6` |
| `opponentDamage` | mul(2) | VA· | 2 | — | `V:Traits/Tyranids/SingularPurpose.xml:14` |
| `opponentRangedAccuracy` | add(2) | V·· | 2 | — | `V:Traits/Necrons/TargetRelayed.xml:13` |
| `attacksTaken` | mul(1) | V·· | 1 | — | `V:Traits/Swarms.xml:11` |
| `boonOfChaosChance` | mulMax(1), mulMin(1) | V·· | 1 | — | `V:Traits/ChaosSpaceMarines/WorthyOffering.xml:12` |
| `experienceGainRate` | base(1) | V·· | 1 | — | `V:Blueprints/UnitTypeManager.xml:11` |
| `level` | add(1) | V·· | 1 | — | `V:Items/ForbiddenKnowledge.xml:18` |
| `typeLimit` | add(1) | V·· | 1 | — | `V:Traits/Unique.xml:6` |

## Стоимость/содержание

| Тег | Атрибуты | Где | Всего | Назначение | Пример |
|---|---|---|---:|---|---|
| `productionCost` | base(1004), add(46), set(16), mul(1) | VAD | 1067 | — | `V:Blueprints/UnitTypeManager.xml:21` |
| `influenceCost` | base(767), mul(252), add(38) | VAD | 1057 | — | `V:Buildings/AdeptusMechanicus/Construction.xml:41` |
| `oreCost` | base(720), add(16), mul(3) | VAD | 739 | — | `V:Buildings/AdeptusMechanicus/Aircraft.xml:7` |
| `energyUpkeep` | add(276), base(183), mul(8), mulMax(2), mulMin(2), max(1) | VAD | 470 | — | `V:Buildings/AdeptusMechanicus/Aircraft.xml:10` |
| `energyCost` | base(415), add(2) | VAD | 417 | — | `V:Buildings/Necrons/Aircraft.xml:7` |
| `slotsRequired` | base(329) | VAD | 329 | — | `V:Buildings/AdeptusMechanicus/Aircraft.xml:9` |
| `populationRequired` | base(328) | VAD | 328 | — | `V:Buildings/AdeptusMechanicus/Aircraft.xml:8` |
| `foodCost` | base(318), mul(1) | VAD | 319 | — | `V:Units/AdeptusMechanicus/CyberneticaDatasmith.xml:36` |
| `oreUpkeep` | base(236), add(59), mul(8), mulMax(2), mulMin(2), max(1) | VAD | 306 | — | `V:Buildings/AdeptusMechanicus/Energy.xml:10` |
| `foodUpkeep` | base(187), add(12), mul(8), mulMax(2), mulMin(2), max(1) | VAD | 210 | — | `V:Traits/Summon.xml:7` |
| `requisitionsCost` | base(168), add(4) | VA· | 172 | — | `V:Buildings/SistersOfBattle/Auxiliaries.xml:7` |
| `influenceUpkeep` | base(94), add(38), mul(12), max(1) | VAD | 145 | — | `V:Buildings/SistersOfBattle/Auxiliaries.xml:10` |
| `requisitionsUpkeep` | base(103), add(6), max(1) | VA· | 110 | — | `V:Buildings/SistersOfBattle/Energy.xml:10` |
| `biomassCost` | base(87), mul(4), add(2) | VA· | 93 | — | `V:Buildings/Tyranids/Aircraft.xml:7` |
| `biomassUpkeep` | base(57), mul(7), add(2), max(1) | VA· | 67 | — | `V:Buildings/Tyranids/Influence.xml:6` |
| `cargoSlotsRequired` | base(16), max(6), min(6), add(4) | VAD | 26 | — | `V:Blueprints/UnitTypeManager.xml:10` |
| `movementCost` | add(6), max(2), min(2) | VA· | 10 | — | `V:Features/Forest.xml:39` |
| `populationCost` | base(8) | V·D | 8 | — | `V:Cities/ChaosSpaceMarines.xml:12` |
| `duplicateTypeCost` | mul(3) | VA· | 3 | Удорожание повторного найма юнита того же типа — по названию; не подтверждено, считает ли только один тип [НЕ ПРОВЕРЕНО] | `V:Traits/Hero.xml:18` |
| `researchCost` | mul(3) | VA· | 3 | — | `V:Traits/AdeptusMechanicus/EnslavedToThePast.xml:6` |
| `loyaltyUpkeep` | add(1) | V·· | 1 | — | `V:Buildings/AstraMilitarum/Psykers.xml:10` |

## Экономика/город

| Тег | Атрибуты | Где | Всего | Назначение | Пример |
|---|---|---|---:|---|---|
| `influence` | add(247), mul(47) | VAD | 294 | — | `V:Buildings/AdeptusMechanicus/Aircraft.xml:16` |
| `production` | add(157), mul(60) | VAD | 217 | — | `V:Buildings/AdeptusMechanicus/Aircraft.xml:18` |
| `ore` | add(120), mul(35) | VAD | 155 | — | `V:Buildings/AdeptusMechanicus/Aircraft.xml:17` |
| `energy` | add(105), mul(29) | VAD | 134 | — | `V:Buildings/AdeptusMechanicus/Energy.xml:15` |
| `research` | add(102), mul(26), addMax(2), addMin(2) | VAD | 130 | — | `V:Buildings/AdeptusMechanicus/Headquarters.xml:20` |
| `loyalty` | add(90), mul(24), addMax(3), addMin(3), mulMax(2), mulMin(2) | VAD | 119 | — | `V:Buildings/AdeptusMechanicus/Headquarters.xml:16` |
| `food` | add(84), mul(33) | VAD | 117 | — | `V:Buildings/AdeptusMechanicus/Aircraft.xml:15` |
| `populationLimit` | add(93), mul(2), addMax(1), addMin(1) | VAD | 96 | — | `V:Buildings/AdeptusMechanicus/Headquarters.xml:19` |
| `requisitions` | add(41), mul(19) | VA· | 60 | — | `V:Buildings/SistersOfBattle/Auxiliaries.xml:16` |
| `cityRadius` | add(59) | VAD | 59 | — | `V:Buildings/AdeptusMechanicus/Headquarters.xml:13` |
| `growth` | mul(50), add(3) | VAD | 53 | — | `V:Buildings/Drukhari/Construction.xml:15` |
| `biomass` | add(27), mul(16) | VA· | 43 | — | `V:Buildings/Tyranids/Biomass.xml:15` |
| `buildingSlots` | max(19), add(17) | VA· | 36 | — | `V:Features/Arctic.xml:12` |
| `influencePerKillValue` | add(5), addMax(1), addMin(1) | VA· | 6 | — | `V:Traits/Drukhari/SoulHarvest.xml:7` |
| `loyaltyFromUtopiaType` | add(6) | VA· | 6 | — | `V:Buildings/Tau/Headquarters.xml:7` |
| `researchPerExperience` | add(2), mul(2), max(1) | VA· | 5 | — | `V:Items/ForbiddenKnowledge.xml:20` |
| `orePerKillValue` | add(2), mul(2) | VA· | 4 | — | `V:Traits/Orks/Scavenger.xml:6` |
| `influencePerExperience` | addMax(2), addMin(2), max(1) | V·D | 3 | — | `V:Items/ForbiddenKnowledge.xml:19` |
| `loyaltyFromUtopiaDuplicate` | add(3) | VA· | 3 | — | `V:Buildings/Tau/Headquarters.xml:6` |
| `loyaltyPerCity` | add(2), base(1) | VA· | 3 | — | `V:Blueprints/CityTypeManager.xml:7` |
| `researchPerKillValue` | add(3) | VA· | 3 | — | `V:Traits/AdeptusMechanicus/DataBlessedAutosermon.xml:6` |
| `loyaltyPerTile` | add(1), base(1) | V·· | 2 | — | `V:Cities/SistersOfBattle.xml:6` |
| `population` | add(2) | VA· | 2 | — | `V:Factions/Tau.xml:469` |
| `energyFromAdjacentBuildings` | add(1) | V·· | 1 | — | `V:Traits/AdeptusMechanicus/SolarReflectors.xml:11` |
| `foodFromAdjacentBuildings` | add(1) | V·· | 1 | — | `V:Traits/AdeptusMechanicus/SoylensAcquisitionTeams.xml:11` |
| `influenceFromAdjacentBuildings` | add(1) | V·· | 1 | — | `V:Traits/AdeptusMechanicus/FidorumVossPrime.xml:11` |
| `influencePerTile` | base(1) | V·· | 1 | — | `V:Blueprints/CityTypeManager.xml:6` |
| `loyaltyFromAdjacentBuildings` | add(1) | V·· | 1 | — | `V:Traits/AdeptusMechanicus/IconsOfTheOmnissiah.xml:11` |
| `oreFromAdjacentBuildings` | add(1) | V·· | 1 | — | `V:Traits/AdeptusMechanicus/TriplexNecessity.xml:11` |
| `productionFromAdjacentBuildings` | add(1) | V·· | 1 | — | `V:Traits/AdeptusMechanicus/TerranGeneralism.xml:11` |
| `researchFromAdjacentBuildings` | add(1) | V·· | 1 | — | `V:Traits/AdeptusMechanicus/AdjacencyIntegration.xml:11` |

## Оценка ИИ

| Тег | Атрибуты | Где | Всего | Назначение | Пример |
|---|---|---|---:|---|---|
| `increaseInfantryScore` | base(366), set(1) | VAD | 367 | — | `V:Units/AdeptusMechanicus/KataphronBreacher.xml:48` |
| `increaseVehiclesScore` | base(341) | VAD | 341 | — | `V:Units/AdeptusMechanicus/ArmigerHelverin.xml:50` |
| `increaseHeroesScore` | base(88) | VAD | 88 | — | `V:Units/AdeptusMechanicus/SkitariiMarshal.xml:51` |
| `increaseSupportScore` | base(87) | VAD | 87 | — | `V:Units/AdeptusMechanicus/CyberneticaDatasmith.xml:53` |
| `increaseAircraftScore` | base(82) | VAD | 82 | — | `V:Units/AdeptusMechanicus/ArchaeopterStratoraptor.xml:63` |
| `increaseLoyaltyScore` | base(79) | VAD | 79 | — | `V:Buildings/AdeptusMechanicus/Loyalty.xml:22` |
| `increaseVehiclesProductionScore` | base(54) | VAD | 54 | — | `V:Buildings/AdeptusMechanicus/Vehicles.xml:32` |
| `increaseInfluenceRadiusScore` | base(40) | VAD | 40 | — | `V:Upgrades/AdeptusMechanicus/CityTier2.xml:6` |
| `increaseInfantryProductionScore` | base(39) | VAD | 39 | — | `V:Buildings/AdeptusMechanicus/Infantry.xml:32` |
| `increasePopulationLimitScore` | base(38) | VAD | 38 | — | `V:Buildings/AdeptusMechanicus/Housing.xml:22` |
| `increaseEnergyScore` | base(28) | VAD | 28 | — | `V:Buildings/AdeptusMechanicus/Energy.xml:22` |
| `increaseColonizersScore` | base(27) | VAD | 27 | — | `V:Units/AdeptusMechanicus/CyberneticaDatasmith.xml:52` |
| `increaseInfluenceScore` | base(27) | VAD | 27 | — | `V:Buildings/AdeptusMechanicus/Influence.xml:22` |
| `increaseResearchScore` | base(27) | VAD | 27 | — | `V:Buildings/AdeptusMechanicus/Research.xml:22` |
| `increaseAircraftProductionScore` | base(24) | VA· | 24 | — | `V:Buildings/AdeptusMechanicus/Aircraft.xml:32` |
| `increaseConstructionScore` | base(24) | VAD | 24 | — | `V:Buildings/AdeptusMechanicus/Construction.xml:32` |
| `increaseHeroesProductionScore` | base(22) | VAD | 22 | — | `V:Buildings/AdeptusMechanicus/Heroes.xml:32` |
| `increaseOreScore` | base(22) | VAD | 22 | — | `V:Buildings/AdeptusMechanicus/Ore.xml:22` |
| `increaseFoodScore` | base(17) | VAD | 17 | — | `V:Buildings/AdeptusMechanicus/Food.xml:22` |
| `increaseColonizersProductionScore` | base(16) | VAD | 16 | — | `V:Buildings/AdeptusMechanicus/Heroes.xml:31` |
| `increaseSupportProductionScore` | base(5) | VA· | 5 | — | `V:Buildings/AstraMilitarum/Psykers.xml:31` |
| `increaseRequisitionsScore` | base(3) | VA· | 3 | — | `V:Buildings/SistersOfBattle/Requisitions.xml:22` |
| `increaseBiomassScore` | base(2) | VA· | 2 | — | `V:Buildings/Tyranids/Biomass.xml:22` |
| `increaseCitiesScore` | base(2) | V·· | 2 | — | `V:Upgrades/Drukhari/RaiderFortress.xml:6` |
