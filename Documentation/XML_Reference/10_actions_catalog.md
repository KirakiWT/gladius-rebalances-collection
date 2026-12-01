# Каталог типов действий (`<actions>`)

> Сгенерировано `Documentation/tools/build_catalogs.py` (2026-12-01, HEAD `323f454`). Вручную не править. Пояснения — в `tools/gloss.json`. Правила — `../DOC_RULES.md`.

Колонка «Где»: V — оригинал игры, A — AllInOne, D — Chaos Demons Rework; `·` — нет в этом источнике. Число в скобках у атрибута — сколько раз он встречается. Примеры: `V:`/`A:`/`D:` + путь внутри `World/` соответствующего пакета + номер строки. Если путь или строка изменились, ищите тег в указанном XML-контексте. Образцами правильности служат только V и A. Метки в «Назначении» — по `../DOC_RULES.md`, §2.
Учитываются только файлы `.xml` под `World/` в V+A+D, которые разбирает строгий парсер. Файлы `.xml.ext` и ошибки разбора в подсчёт не входят.

Тег — тип действия; его логика заложена в движок, XML задаёт параметры. Для нового поведения использовать существующий тип действия с образцом (V/A), а не придумывать тип.

## По корням (кроме `unit`)

Где встречаются типы действий в зданиях, городах, фракциях и предметах. Тип без образца в нужном корне — «нет образца».

- **`building`**: `produceUnit` (VAD), `constructBuilding` (VAD), `acquireTile` (VAD), `clearTile` (VAD), `rapidRise` (VA), `reclaimUnit` (VA), `constructFeature` (VA)
- **`city`**: `tactic` (VAD), `asuryaniArrivals` (VA), `riteOfBlood` (VD), `riteOfChange` (VD), `riteOfPestilence` (VD), `riteOfUnholyPleasure` (VD), `transcendentBliss` (V)
- **`faction`**: `installSupportSystem` (VA), `doctrina` (VAD), `tactic` (VA), `genericPlayerAbility` (VAD), `soulHunger` (VA), `canticle` (V), `litanyOfTheElectromancer` (VA), `activateWebwayGate` (VA), `webwayRedoubt` (VA), `markOfKhorne` (VAD), `markOfNurgle` (VAD), `markOfSlaanesh` (VAD), `markOfTzeentch` (VAD), `orbitalScan` (VA), `powerSurge` (VA), `purchaseEnergy` (VA), `purchaseOre` (VA), `archonsInspection` (VA), `convertWildlife` (VA), `deployAquilaMacroCannon` (VA), `deployCity` (VA), `deployFortress` (VA), `forTheGreaterGood` (VA), `iconOfDespair` (VA), `iconOfExcess` (VA), `iconOfFlame` (VA), `iconOfVengeance` (VA), `iconOfWrath` (VA), `orbitalBombardment` (VA), `purchaseFood` (VA), `purchasePopulation` (VA), `purchaseResearch` (VA), `webwayArtillery` (VA), `subvertCity` (V)
- **`item`**: `genericUnitAbility` (V), `poweredBolas` (V), `blightGrenade` (V), `blindGrenade` (V), `combatStimulant` (V), `dimensionalKey` (V), `faolchusWing` (V), `forbiddenKnowledge` (V), `jokaeroDigitalWeapon` (V), `laurelsOfCommand` (V), `mediPack` (V), `stunGrenade` (V), `temporaryShield` (V), `uncreatorGauntlet` (V)

## Все типы

| Тип | Атрибуты | Блоки | Где | Всего | Назначение | Пример |
|---|---|---|---|---:|---|---|
| `die` | — | model | VAD | 724 | Служебное: анимация и звук гибели в `<model><action/>` [ОБРАЗЕЦ] | `V:Units/AdeptusMechanicus/ArchaeopterStratoraptor.xml:74` |
| `attack` | — | model | VAD | 715 | Служебное: анимации и звук атаки [ОБРАЗЕЦ] | `V:Units/AdeptusMechanicus/ArchaeopterStratoraptor.xml:68` |
| `move` | — | model | VAD | 671 | Служебное: анимации и звук движения [ОБРАЗЕЦ] | `V:Units/AdeptusMechanicus/ArchaeopterStratoraptor.xml:82` |
| `produceUnit` | unit(665), requiredUpgrade(506), enabled(2), visible(2) | — | VAD | 665 | Производство юнита `unit`; `requiredUpgrade` — технология [ОБРАЗЕЦ] | `V:Buildings/AdeptusMechanicus/Aircraft.xml:37` |
| `idle` | — | model | VAD | 485 | Служебное: анимация покоя [ОБРАЗЕЦ] | `V:Units/AdeptusMechanicus/ArchaeopterStratoraptor.xml:81` |
| `genericUnitAbility` | name(457), passive(243), icon(238), cooldown(224), consumedActionPoints(214), consumedMovement(214), useConditionsForVisiblity(181), rank(90), +13 | beginTargets, model, modifiers, conditions, perTurnProcessUseConditions, endTargets | VAD | 474 | `passive="1"` — пассивная; цели и эффекты в `beginTargets` [ОБРАЗЕЦ: `V:Units/Tyranids/Zoanthrope.xml`]. В зданиях, городах и фракциях V/A не встречается [ОБРАЗЕЦ] | `V:Items/AdamantiumWeaveVest.xml:4` |
| `constructBuilding` | building(306), requiredUpgrade(157) | — | VAD | 306 | Постройка здания `building`; `requiredUpgrade` — технология [ОБРАЗЕЦ] | `V:Buildings/AdeptusMechanicus/Construction.xml:57` |
| `throwGrenade` | cooldown(242), weaponSlotName(242), requiredUpgrade(237), consumedActionPoints(4), requiredActionPoints(4) | model | VAD | 242 | Бросок гранаты из слота `weaponSlotName` [ОБРАЗЕЦ] | `V:Units/AstraMilitarum/AttilanRoughRider.xml:86` |
| `hammerOfWrath` | consumedActionPoints(156), consumedMovement(156), cooldown(156), requiredUpgrade(146), requiredActionPoints(72), name(35), icon(33), useConditionsForVisiblity(33), +2 | beginTargets, model, conditions, sharedCooldowns | VAD | 156 | — | `V:Units/AdeptusMechanicus/ArmigerHelverin.xml:80` |
| `auraOfFear` | passive(138), enabled(2), visible(2) | beginTargets | VAD | 138 | Пассивная аура страха (`passive="1"`) [ОБРАЗЕЦ] | `V:Units/AdeptusMechanicus/KnightCrusader.xml:102` |
| `useWeapon` | cooldown(135), weaponSlotName(135), consumedActionPoints(67), requiredActionPoints(67), requiredUpgrade(56), psychicPower(20), consumedMovement(5), requiredMovement(5), +7 | model, sharedCooldowns, modifiers | VAD | 135 | Применение оружия из слота `weaponSlotName` [ОБРАЗЕЦ]. Пустую клетку не принимает, выбираются цели-противники [ТЕСТ] | `V:Units/AstraMilitarum/ArmouredSentinel.xml:130` |
| `jink` | consumedActionPoints(101), consumedMovement(101), cooldown(101), requiredActionPoints(101), enabled(4), name(4), visible(4) | beginTargets, conditions, model | VAD | 101 | — | `V:Units/AdeptusMechanicus/ArchaeopterStratoraptor.xml:89` |
| `webwayTravel` | name(89) | model, modifiers, endTargets | VA· | 89 | Встроенный проход по сети порталов. `webwayGate` фракции указывает юнита-портал (видимость, ИИ его не атакует) [ВИКИ]; для собственного юнита вероятная причина вылета при старте матча [ТЕСТ], причина не подтверждена [НЕ ПРОВЕРЕНО] | `V:Units/Drukhari/Archon.xml:106` |
| `shop` | — | — | VAD | 80 | Служебное действие героя [ОБРАЗЕЦ] | `V:Units/AdeptusMechanicus/SkitariiMarshal.xml:216` |
| `levelUp` | — | — | VAD | 79 | Служебное действие героя [ОБРАЗЕЦ] | `V:Units/AdeptusMechanicus/SkitariiMarshal.xml:215` |
| `necrodermisRepair` | consumedActionPoints(70), consumedMovement(70), cooldown(70), name(70), requiredActionPoints(70), requiredUpgrade(12) | beginTargets, conditions, model, modifiers | VA· | 70 | — | `V:Units/Drukhari/Raider.xml:110` |
| `orbitalDeployment` | requiredUpgrade(29) | model, modifiers | VA· | 59 | — | `V:Units/SpaceMarines/Apothecary.xml:135` |
| `quantumShielding` | cooldown(58), name(58), passive(58), icon(49), useConditionsForVisiblity(29), requiredUpgrade(24), visible(20), consumedActionPoints(12), +3 | beginTargets, perTurnProcessUseConditions, conditions | VAD | 58 | Носитель пассивной способности с `perTurnProcessUseConditions` [ОБРАЗЕЦ: `A:Units/ChaosSpaceMarines/KhorneBerzerker.xml`]. С `cooldown="1"` срабатывал раз в два хода [ТЕСТ] | `V:Units/Necrons/AnnihilationBarge.xml:146` |
| `createSmokeScreen` | cooldown(57), icon(57), requiredUpgrade(57), name(5), useConditionsForVisiblity(5) | beginTargets, model, conditions, sharedCooldowns | VAD | 57 | — | `V:Units/AstraMilitarum/ArmouredSentinel.xml:85` |
| `dimensionalCorridor` | cooldown(53), name(53), icon(29), requiredUpgrade(24) | model, modifiers, conditions | VAD | 53 | Встроенный телепорт; цели ищет по трейту-метке; вариант с меткой назначения работал [ТЕСТ] | `V:Units/Necrons/Cryptek.xml:131` |
| `subterraneanAssault` | name(51) | modifiers | VA· | 51 | — | `V:Units/Tyranids/Biovore.xml:154` |
| `combatDrugs` | consumedActionPoints(50), consumedMovement(50), cooldown(50), name(50), requiredUpgrade(22) | beginTargets, model, modifiers, sharedCooldowns | VA· | 50 | — | `V:Units/Drukhari/Archon.xml:138` |
| `tactic` | name(49), cooldown(43), durationInSeconds(43), interfaceSound(43), requiredUpgrade(40), icon(9), passive(6) | modifiers, playerModifiers, actorModifiers, conditions, sharedCooldowns, model | VAD | 49 | — | `V:Cities/AstraMilitarum.xml:4` |
| `cycleWeapon` | interfaceSound(48), weaponSlotNames(48) | — | VAD | 48 | — | `V:Units/AstraMilitarum/AttilanRoughRider.xml:84` |
| `setRallyPoint` | — | — | VAD | 34 | — | `V:Units/AdeptusMechanicus/Headquarters.xml:62` |
| `instinctiveBehaviourOverride` | consumedActionPoints(32), consumedMovement(32), cooldown(32), name(32), requiredActionPoints(32) | beginTargets, conditions, model, modifiers | VA· | 32 | — | `V:Units/Tyranids/Biovore.xml:117` |
| `jumpPack` | cooldown(32), name(3) | model, modifiers, beginTargets, endTargets | VAD | 32 | Прыжок с блоками `beginTargets`/`endTargets` [ОБРАЗЕЦ] | `V:Units/AdeptusMechanicus/PteraxiiSterylizor.xml:88` |
| `ereWeGo` | consumedActionPoints(30), consumedMovement(30), cooldown(30), requiredActionPoints(30), requiredMovement(30), usableInTransport(30) | beginTargets, model | VA· | 30 | — | `V:Units/Orks/BigMek.xml:118` |
| `installSupportSystem` | cooldown(30), name(30), requiredUpgrade(30) | beginTargets, model | VA· | 30 | — | `V:Factions/Tau.xml:499` |
| `supersonic` | consumedMovement(29), cooldown(29), consumedActionPoints(9), name(9), requiredActionPoints(9), requiredUpgrade(6) | beginTargets, model, conditions, modifiers | VA· | 29 | — | `V:Units/AstraMilitarum/Thunderbolt.xml:84` |
| `scout` | consumedActionPoints(28), consumedMovement(28), cooldown(28), requiredActionPoints(28) | beginTargets, model | VA· | 28 | — | `V:Units/AstraMilitarum/ScoutSentinel.xml:80` |
| `clearTileUnitAbility` | cooldown(27), icon(27), name(27) | beginTargets, modifiers, model | VAD | 27 | — | `V:Units/AdeptusMechanicus/CyberneticaDatasmith.xml:108` |
| `deployGunDrone` | consumedActionPoints(24), consumedMovement(24), cooldown(24), name(24), requiredActionPoints(24), unitType(24), requiredUpgrade(22) | beginTargets, model, sharedCooldowns | VA· | 24 | — | `V:Units/Tau/BroadsideBattlesuit.xml:128` |
| `acquireTile` | icon(2), name(2) | modifiers | VAD | 23 | — | `V:Buildings/AdeptusMechanicus/Construction.xml:37` |
| `clearTile` | icon(2), name(2) | modifiers | VAD | 23 | — | `V:Buildings/AdeptusMechanicus/Construction.xml:48` |
| `doctrina` | cooldown(23), durationInSeconds(23), interfaceSound(23), name(23), rankMax(23), scaleInfluenceCost(23), requiredUpgrade(20), icon(8) | modifiers, unitModifiers, sharedCooldowns | VAD | 23 | — | `V:Factions/AdeptusMechanicus.xml:610` |
| `deployMarkerDrone` | consumedActionPoints(22), consumedMovement(22), cooldown(22), name(22), requiredActionPoints(22), requiredUpgrade(22), unitType(22) | beginTargets, model, sharedCooldowns | VA· | 22 | — | `V:Units/Tau/BroadsideBattlesuit.xml:220` |
| `deployShieldDrone` | consumedActionPoints(22), consumedMovement(22), cooldown(22), name(22), requiredActionPoints(22), requiredUpgrade(22), unitType(22) | beginTargets, model, sharedCooldowns | VA· | 22 | — | `V:Units/Tau/BroadsideBattlesuit.xml:174` |
| `foundCity` | icon(3), name(3) | model, modifiers, beginTargets | VAD | 19 | — | `V:Units/AdeptusMechanicus/CyberneticaDatasmith.xml:94` |
| `bondingKnifeRitual` | consumedActionPoints(18), consumedMovement(18), cooldown(18), name(18), requiredActionPoints(18), requiredUpgrade(18) | beginTargets, model | VA· | 18 | — | `V:Units/Tau/BroadsideBattlesuit.xml:92` |
| `rapidRise` | interfaceSound(18), name(18) | modifiers | VA· | 18 | — | `V:Buildings/Necrons/Aircraft.xml:30` |
| `turboBoost` | consumedMovement(17), cooldown(17), name(4), consumedActionPoints(2), requiredActionPoints(2) | beginTargets, model | VA· | 17 | — | `V:Units/Drukhari/Reaver.xml:110` |
| `genericPlayerAbility` | cooldown(16), name(16), interfaceSound(15), requiredUpgrade(10), icon(9) | beginTargets, modifiers | VAD | 16 | — | `V:Factions/Drukhari.xml:417` |
| `stomp` | consumedActionPoints(16), cooldown(16), requiredActionPoints(16), weaponSlotName(16) | — | VA· | 16 | — | `V:Units/AdeptusMechanicus/KnightCrusader.xml:142` |
| `markerlight` | cooldown(15), name(15), consumedActionPoints(1), consumedMovement(1), requiredActionPoints(1) | beginTargets, model | VA· | 15 | — | `V:Units/Tau/CadreFireblade.xml:93` |
| `reclaimUnit` | cooldown(15), interfaceSound(15), name(15) | modifiers | VA· | 15 | — | `V:Buildings/Tyranids/Aircraft.xml:30` |
| `blessingsOfTheOmnissiah` | cooldown(14), name(7), consumedActionPoints(5), requiredActionPoints(5), consumedMovement(3), rank(2), rankMax(2) | beginTargets, model, conditions | VA· | 14 | — | `V:Units/AstraMilitarum/TechpriestEnginseer.xml:144` |
| `mediPack` | cooldown(12), requiredUpgrade(12), charges(1), consumedActionPoints(1), consumedMovement(1), requiredActionPoints(1) | beginTargets, model, conditions | VA· | 13 | — | `V:Items/RecoveryPackage.xml:4` |
| `signum` | consumedActionPoints(13), consumedMovement(13), cooldown(13), requiredUpgrade(12), name(11), requiredActionPoints(7) | beginTargets, model, modifiers | VA· | 13 | — | `V:Units/SpaceMarines/DevastatorCenturion.xml:103` |
| `vectoredEngines` | consumedActionPoints(12), consumedMovement(12), cooldown(12), name(12), requiredActionPoints(12), requiredUpgrade(12) | beginTargets, model, modifiers | VA· | 12 | — | `V:Units/Eldar/FirePrism.xml:184` |
| `daemonforge` | consumedActionPoints(11), consumedMovement(11), cooldown(11), name(11), requiredUpgrade(6) | beginTargets, model | VA· | 11 | — | `V:Units/ChaosSpaceMarines/Defiler.xml:153` |
| `crystalTargetingMatrix` | consumedActionPoints(10), consumedMovement(10), cooldown(10), name(10), requiredUpgrade(10) | beginTargets, model, modifiers | VA· | 10 | — | `V:Units/Eldar/FirePrism.xml:160` |
| `soulHunger` | cooldown(10), durationInSeconds(10), interfaceSound(10), name(10), requiredUpgrade(10), icon(6) | modifiers, unitModifiers, playerModifiers | VA· | 10 | — | `V:Factions/Drukhari.xml:501` |
| `lightOfTheEmperor` | consumedActionPoints(9), consumedMovement(9), cooldown(9), name(9), requiredActionPoints(9) | beginTargets, conditions, model, modifiers | VA· | 9 | — | `V:Units/SistersOfBattle/BattleSister.xml:114` |
| `powerOfTheMachineSpirit` | consumedActionPoints(9), consumedMovement(9), cooldown(9), requiredActionPoints(9) | beginTargets, model | VAD | 9 | — | `V:Units/SpaceMarines/LandRaider.xml:132` |
| `constructImperialStrongpoint` | cooldown(8), icon(8), requiredUpgrade(6), name(4) | beginTargets, model, modifiers | VA· | 8 | — | `V:Units/AstraMilitarum/TechpriestEnginseer.xml:221` |
| `dispenseChaff` | consumedActionPoints(8), consumedMovement(8), cooldown(8), requiredActionPoints(8), requiredUpgrade(8) | beginTargets, model | VA· | 8 | — | `V:Units/AstraMilitarum/MarauderBomber.xml:130` |
| `ammoRunt` | consumedActionPoints(7), consumedMovement(7), cooldown(7), requiredUpgrade(7) | beginTargets, model | VA· | 7 | — | `V:Units/Orks/BigMek.xml:174` |
| `cultistSacrifice` | name(7), icon(5), useConditionsForVisiblity(5) | beginTargets, endTargets, model, conditions | VAD | 7 | — | `V:Units/ChaosSpaceMarines/ChaosCultist.xml:136` |
| `endlessCrusade` | consumedActionPoints(7), consumedMovement(7), cooldown(7), name(7), requiredActionPoints(7), requiredMovement(7) | beginTargets, conditions, model, modifiers | VA· | 7 | — | `V:Units/SistersOfBattle/Dialogus.xml:131` |
| `crucibleOfMalediction` | name(6), rank(6), rankMax(6), cooldown(5), consumedActionPoints(1), consumedMovement(1), cooldownMax(1), cooldownMin(1), +5 | beginTargets, model, modifiers | VAD | 6 | — | `V:Units/Drukhari/Haemonculus.xml:248` |
| `heavyBombClusters` | consumedActionPoints(6), cooldown(6), requiredActionPoints(6), weaponSlotName(6) | model | VA· | 6 | — | `V:Units/AstraMilitarum/MarauderBomber.xml:153` |
| `huntersFromHyperspace` | consumedActionPoints(6), cooldown(6), name(6), requiredActionPoints(6), consumedMovement(2) | model, modifiers, endTargets | VA· | 6 | — | `V:Units/Necrons/Deathmark.xml:148` |
| `infernalPower` | consumedActionPoints(6), consumedMovement(6), cooldown(6), name(6), icon(4), levelUpPriority(2), rank(2), rankMax(2), +1 | beginTargets, model, conditions | VAD | 6 | — | `V:Units/ChaosSpaceMarines/MasterOfPossession.xml:172` |
| `masterOfMachines` | cooldown(6), name(6) | beginTargets, model | VA· | 6 | — | `V:Units/AdeptusMechanicus/CyberneticaDatasmith.xml:129` |
| `psychicScream` | name(6), rank(6), rankMax(6), cooldown(5), icon(3), cooldownMax(1), cooldownMin(1), elite(1), +1 | beginTargets, model, modifiers | VAD | 6 | — | `V:Units/Tyranids/HiveTyrant.xml:220` |
| `auraOfDiscipline` | levelUpPriority(5), passive(5), rank(5), rankMax(5), name(3) | beginTargets | VA· | 5 | — | `V:Units/AstraMilitarum/LordCommissar.xml:124` |
| `awakenTheMachine` | cooldown(5), requiredUpgrade(3) | beginTargets, model | VA· | 5 | — | `V:Units/AstraMilitarum/TechpriestEnginseer.xml:189` |
| `canticle` | cooldown(5), durationInSeconds(5), interfaceSound(5), name(5), rankMax(5), requiredUpgrade(5), scaleInfluenceCost(5) | modifiers, unitModifiers | V·· | 5 | — | `V:Factions/AdeptusMechanicus.xml:475` |
| `constructNoctilithCrown` | cooldown(5), icon(5), requiredUpgrade(5) | beginTargets, model, modifiers | VAD | 5 | — | `V:Units/ChaosSpaceMarines/ChaosCultist.xml:177` |
| `giftOfContagion` | name(5), rank(5), rankMax(5), cooldown(3), cooldownMax(2), cooldownMin(2), icon(2), consumedActionPoints(1), +2 | beginTargets, model | VAD | 5 | — | `V:Units/ChaosSpaceMarines/DaemonPrince.xml:182` |
| `healingSurge` | cooldown(5), name(3), levelUpPriority(2), rank(2), rankMax(2), consumedActionPoints(1), consumedMovement(1), requiredActionPoints(1) | beginTargets, conditions, model | VAD | 5 | — | `V:Units/ChaosSpaceMarines/ChaosRhino.xml:107` |
| `litanyOfTheElectromancer` | cooldown(5), durationInSeconds(5), name(5), rankMax(5), requiredUpgrade(5), scaleInfluenceCost(5), interfaceSound(3) | beginTargets, modifiers, model | VA· | 5 | — | `V:Factions/AdeptusMechanicus.xml:437` |
| `seismicAssault` | cooldown(5), weaponSlotName(5), requiredUpgrade(4) | model | VA· | 5 | — | `V:Units/Necrons/TesseractVault.xml:156` |
| `skyOfFallingStars` | cooldown(5), weaponSlotName(5) | model | VA· | 5 | — | `V:Units/Necrons/TesseractVault.xml:149` |
| `transdimensionalThunderbolt` | cooldown(5), weaponSlotName(5) | model | VA· | 5 | — | `V:Units/Necrons/TesseractVault.xml:141` |
| `activate` | charges(4), requiredUpgrade(4) | model | VA· | 4 | — | `V:Units/Neutral/Artefacts/AncientExterminatusDevice.xml:30` |
| `activateWebwayGate` | cooldown(4), name(4) | beginTargets, model, modifiers | VA· | 4 | — | `V:Factions/Drukhari.xml:333` |
| `clusterMines` | consumedMovement(4), cooldown(4), icon(4), requiredUpgrade(4) | beginTargets, model | VA· | 4 | — | `V:Units/SpaceMarines/ScoutBiker.xml:185` |
| `deployShieldedMissileDrone` | consumedActionPoints(4), consumedMovement(4), cooldown(4), name(4), requiredActionPoints(4), unitType(4) | beginTargets, model, modifiers | VA· | 4 | — | `V:Units/Tau/RVarnaBattlesuit.xml:221` |
| `enfeeble` | cooldown(4), psychicPower(4), name(1) | beginTargets, model | VA· | 4 | — | `V:Units/AstraMilitarum/WyrdvanePsyker.xml:98` |
| `meksTools` | cooldown(4) | beginTargets, model | VA· | 4 | — | `V:Units/Orks/BigMek.xml:143` |
| `moltenBeam` | cooldown(4), psychicPower(4), weaponSlotName(4), rank(3), rankMax(3), levelUpPriority(2) | model, modifiers | VAD | 4 | — | `V:Units/AstraMilitarum/PrimarisPsyker.xml:112` |
| `novaBoost` | consumedActionPoints(4), consumedMovement(4), cooldown(4), name(4), requiredUpgrade(2) | beginTargets, model, sharedCooldowns | VA· | 4 | — | `V:Units/Tau/RVarnaBattlesuit.xml:126` |
| `novaFire` | consumedActionPoints(4), consumedMovement(4), cooldown(4), name(4), requiredUpgrade(2) | beginTargets, model, sharedCooldowns | VA· | 4 | — | `V:Units/Tau/RVarnaBattlesuit.xml:155` |
| `novaShield` | consumedActionPoints(4), consumedMovement(4), cooldown(4), name(4), requiredUpgrade(2) | beginTargets, model, sharedCooldowns | VA· | 4 | — | `V:Units/Tau/RVarnaBattlesuit.xml:97` |
| `objurationMechanicum` | rank(4), rankMax(4), cooldown(3), levelUpPriority(3), icon(2), name(2), cooldownMax(1), cooldownMin(1) | beginTargets, model | VAD | 4 | — | `V:Units/SpaceMarines/Librarian.xml:145` |
| `paroxysm` | cooldown(4), name(4), psychicPower(4), requiredUpgrade(3), consumedActionPoints(1), consumedMovement(1), requiredActionPoints(1) | beginTargets, model | VA· | 4 | — | `V:Units/Tyranids/Doom.xml:185` |
| `reprogramKastelanRobot` | cooldown(4), name(4) | beginTargets, model, modifiers | VA· | 4 | — | `V:Units/AdeptusMechanicus/CyberneticaDatasmith.xml:162` |
| `scarabHive` | cooldown(4), icon(4), name(4), requiredUpgrade(4) | beginTargets, model, modifiers | VA· | 4 | — | `V:Units/Necrons/CanoptekSpyder.xml:194` |
| `sporeMine` | cooldown(4), icon(4), name(4), consumedActionPoints(3), consumedMovement(1), requiredActionPoints(1) | beginTargets, model, sharedCooldowns | VA· | 4 | — | `V:Units/Tyranids/Biovore.xml:86` |
| `theHorror` | cooldown(4), name(4), psychicPower(4) | beginTargets, model | VA· | 4 | — | `V:Units/Tyranids/Doom.xml:151` |
| `vectorDancer` | consumedActionPoints(4), consumedMovement(4), cooldown(4), name(4), requiredActionPoints(4) | beginTargets, model | VA· | 4 | — | `V:Units/Eldar/CrimsonHunter.xml:118` |
| `webwayRedoubt` | cooldown(4), costScalesWithCities(4), name(4), requiredUpgrade(4) | beginTargets, modifiers | VA· | 4 | — | `V:Factions/Drukhari.xml:374` |
| `asuryaniArrivals` | cooldown(3), durationInSeconds(3), interfaceSound(3), name(3) | actorModifiers, modifiers, sharedCooldowns | VA· | 3 | — | `V:Cities/Eldar.xml:4` |
| `boonOfMutation` | cooldownMax(3), cooldownMin(3), name(3), rank(3), rankMax(3), consumedActionPoints(2), consumedMovement(2), icon(1), +1 | beginTargets, model | VAD | 3 | — | `V:Units/ChaosSpaceMarines/DaemonPrince.xml:150` |
| `canticlesOfWrath` | consumedActionPoints(3), consumedMovement(3), cooldown(3), rank(3), rankMax(3), requiredActionPoints(3), name(1) | beginTargets, model | VA· | 3 | — | `V:Units/SpaceMarines/Chaplain.xml:132` |
| `command` | consumedActionPoints(3), consumedMovement(3), cooldown(3), name(3), rank(3), rankMax(3), requiredActionPoints(3) | beginTargets, model | VA· | 3 | — | `V:Units/Eldar/Autarch.xml:196` |
| `constructGaussPylon` | cooldown(3), icon(3), requiredUpgrade(3) | beginTargets, model, modifiers | VA· | 3 | — | `V:Units/Necrons/Headquarters.xml:61` |
| `cyborkImplants` | cooldown(3), levelUpPriority(3), name(3), rank(3), rankMax(3), consumedActionPoints(2), consumedMovement(2), requiredActionPoints(2) | beginTargets, model | VA· | 3 | — | `V:Units/Orks/Painboy.xml:161` |
| `cycleWeaponOnUse` | enabled(3), visible(3), weaponSlotNames(3) | — | VAD | 3 | — | `V:Units/ChaosSpaceMarines/Obliterator.xml:112` |
| `electroShocked` | consumedActionPoints(3), consumedMovement(3), cooldownMax(3), cooldownMin(3), name(3), rank(3), rankMax(3), requiredActionPoints(3), +1 | beginTargets, model | VAD | 3 | — | `V:Units/AdeptusMechanicus/TechPriestManipulus.xml:194` |
| `fabricatorClawArray` | cooldown(3), name(3) | beginTargets, model | VA· | 3 | — | `V:Units/Necrons/CanoptekSpyder.xml:232` |
| `flameBreath` | cooldown(3), psychicPower(3), weaponSlotName(3) | model | VA· | 3 | — | `V:Units/AstraMilitarum/WyrdvanePsyker.xml:89` |
| `galvanicField` | name(3), rank(3), rankMax(3), cooldown(2), levelUpPriority(2), consumedActionPoints(1), consumedMovement(1), cooldownMax(1), +3 | beginTargets, model | VA· | 3 | — | `V:Units/AdeptusMechanicus/TechPriestManipulus.xml:164` |
| `incursion` | cooldown(3), elite(3), levelUpPriority(3), name(3), rank(3), rankMax(3), icon(1) | beginTargets, model, modifiers | VAD | 3 | — | `V:Units/ChaosSpaceMarines/MasterOfPossession.xml:228` |
| `livingIncubator` | name(3), rank(3), rankMax(3), cooldown(2), consumedActionPoints(1), consumedMovement(1), cooldownMax(1), cooldownMin(1), +1 | beginTargets, model, modifiers | VA· | 3 | — | `V:Units/Tyranids/Tervigon.xml:171` |
| `markOfKhorne` | cooldown(3), name(3), icon(1), requiredUpgrade(1) | beginTargets, model | VAD | 3 | Выбор знака бога у Chaos Space Marines [ОБРАЗЕЦ] | `V:Factions/ChaosSpaceMarines.xml:325` |
| `markOfNurgle` | cooldown(3), name(3), icon(1), requiredUpgrade(1) | beginTargets, model | VAD | 3 | Выбор знака бога [ОБРАЗЕЦ] | `V:Factions/ChaosSpaceMarines.xml:291` |
| `markOfSlaanesh` | cooldown(3), name(3), icon(1), requiredUpgrade(1) | beginTargets, model | VAD | 3 | Выбор знака бога [ОБРАЗЕЦ] | `V:Factions/ChaosSpaceMarines.xml:360` |
| `markOfTzeentch` | cooldown(3), name(3), icon(1), requiredUpgrade(1) | beginTargets, model | VAD | 3 | Выбор знака бога [ОБРАЗЕЦ] | `V:Factions/ChaosSpaceMarines.xml:394` |
| `masterOfMechanisms` | cooldown(3), name(3), rank(3), rankMax(3) | beginTargets, model | VAD | 3 | — | `V:Units/ChaosSpaceMarines/Warpsmith.xml:130` |
| `mechatendrils` | cooldown(3), icon(3), name(3), rank(3), rankMax(3), weaponSlotName(3) | model, modifiers | VAD | 3 | — | `V:Units/ChaosSpaceMarines/Warpsmith.xml:189` |
| `narthecium` | cooldown(3), name(1) | beginTargets, model | VA· | 3 | — | `V:Units/SpaceMarines/Apothecary.xml:106` |
| `noEscape` | consumedActionPoints(3), consumedMovement(3), cooldown(3), name(3), rank(3), rankMax(3), requiredActionPoints(3) | beginTargets, model, modifiers | VA· | 3 | — | `V:Units/Drukhari/Succubus.xml:202` |
| `orbitalScan` | cooldown(3), requiredUpgrade(3) | beginTargets, model, modifiers | VA· | 3 | — | `V:Factions/SpaceMarines.xml:373` |
| `powerSurge` | cooldown(3), name(3), icon(1), requiredUpgrade(1) | beginTargets, model, modifiers | VA· | 3 | — | `V:Factions/AdeptusMechanicus.xml:399` |
| `prophetOfTheWaaagh` | consumedActionPoints(3), consumedMovement(3), cooldown(3), elite(3), levelUpPriority(3), name(3), rank(3), rankMax(3), +2 | beginTargets, model | VAD | 3 | — | `V:Units/Orks/Warboss.xml:199` |
| `purchaseEnergy` | cooldown(3), costScalesWithPace(3), durationInSeconds(3), interfaceSound(3), name(3), requiredUpgrade(2) | modifiers, playerModifiers | VA· | 3 | — | `V:Factions/Tau.xml:478` |
| `purchaseOre` | cooldown(3), costScalesWithPace(3), durationInSeconds(3), interfaceSound(3), name(3), requiredUpgrade(2) | modifiers, playerModifiers | VA· | 3 | — | `V:Factions/Tau.xml:399` |
| `sacrifice` | cooldown(3), name(3), rank(3), rankMax(3) | beginTargets, model | VAD | 3 | — | `V:Units/ChaosSpaceMarines/MasterOfPossession.xml:128` |
| `scourgeOfTheBrood` | consumedActionPoints(3), consumedMovement(3), cooldown(3), name(3), rank(3), rankMax(3), requiredActionPoints(3), elite(1), +1 | beginTargets, model | VA· | 3 | — | `V:Units/Tyranids/TyranidPrime.xml:135` |
| `shatterDefences` | cooldownMax(3), cooldownMin(3), name(3), rank(3), rankMax(3) | beginTargets, model | VAD | 3 | — | `V:Units/ChaosSpaceMarines/Warpsmith.xml:164` |
| `solaceInAnguish` | consumedActionPoints(3), consumedMovement(3), cooldown(3), name(3), requiredActionPoints(3) | beginTargets, conditions, model, modifiers | VA· | 3 | — | `V:Units/SistersOfBattle/SisterRepentia.xml:112` |
| `spaceSlip` | consumedActionPoints(3), consumedMovement(3), cooldown(3), requiredActionPoints(3) | beginTargets, model | VA· | 3 | — | `V:Units/Neutral/Psychneuein.xml:66` |
| `warpIn` | — | model | VAD | 3 | — | `V:Units/Neutral/LordOfSkulls.xml:132` |
| `warpOut` | — | model | VAD | 3 | — | `V:Units/Neutral/LordOfSkulls.xml:137` |
| `whirlingDeath` | consumedActionPoints(3), consumedMovement(3), cooldown(3), levelUpPriority(3), name(3), rank(3), rankMax(3), requiredActionPoints(3), +2 | beginTargets, model, modifiers | VAD | 3 | — | `V:Units/Drukhari/Succubus.xml:256` |
| `archonsInspection` | cooldown(2), icon(2), interfaceSound(2), name(2), requiredUpgrade(2) | beginTargets, modifiers | VA· | 2 | — | `V:Factions/Drukhari.xml:463` |
| `beaconOfFaith` | consumedActionPoints(2), consumedMovement(2), cooldown(2), name(2), rank(2), rankMax(2), requiredActionPoints(2) | beginTargets, model | VA· | 2 | — | `V:Units/SistersOfBattle/SaintCelestine.xml:188` |
| `bloodyCrusade` | levelUpPriority(2), name(2), passive(2), rank(2), rankMax(2) | beginTargets | VA· | 2 | — | `V:Units/Necrons/DestroyerLord.xml:194` |
| `bolsterDefences` | cooldown(2), requiredUpgrade(1) | beginTargets, model | VA· | 2 | — | `V:Units/SpaceMarines/ThunderfireCannon.xml:164` |
| `breakComposure` | levelUpPriority(2), name(2), rank(2), rankMax(2), consumedActionPoints(1), consumedMovement(1), cooldown(1), passive(1), +1 | beginTargets, model | VA· | 2 | — | `V:Units/Tau/CadreFireblade.xml:281` |
| `bringItDown` | consumedActionPoints(2), consumedMovement(2), cooldown(2), levelUpPriority(2), rank(2), rankMax(2), requiredActionPoints(2), shoutString(2) | beginTargets, model | VA· | 2 | — | `V:Units/AstraMilitarum/LordCommissar.xml:141` |
| `burnaBomb` | consumedActionPoints(2), cooldown(2), requiredActionPoints(2), weaponSlotName(2) | model | VA· | 2 | — | `V:Units/Orks/BurnaBommer.xml:131` |
| `calmOfTides` | cooldown(2), levelUpPriority(2), name(2), rank(2), rankMax(2) | beginTargets, model | VA· | 2 | — | `V:Units/Tau/Ethereal.xml:297` |
| `catalyst` | cooldown(2), name(2), rank(2), rankMax(2), icon(1) | beginTargets, model | V·D | 2 | — | `V:Units/Tyranids/Tervigon.xml:214` |
| `chronometron` | cooldown(2), levelUpPriority(2), name(2), rank(2), rankMax(2) | beginTargets, model | VA· | 2 | — | `V:Units/Necrons/Cryptek.xml:187` |
| `constructFeature` | feature(2) | — | VA· | 2 | — | `V:Buildings/Orks/Construction.xml:57` |
| `constructTidewallGunrig` | cooldown(2), icon(2), requiredUpgrade(2) | beginTargets, model, modifiers | VA· | 2 | — | `V:Units/Tau/BuilderDrone.xml:136` |
| `constructVoidShieldGenerator` | cooldown(2), icon(2), requiredUpgrade(2) | beginTargets, model, modifiers | VA· | 2 | — | `V:Units/AstraMilitarum/TechpriestEnginseer.xml:261` |
| `consumeTile` | costScalesWithPace(2), icon(2), name(2) | beginTargets, model, modifiers | VA· | 2 | — | `V:Units/Tyranids/Malanthrope.xml:119` |
| `convertWildlife` | cooldown(2), name(2) | beginTargets, model | VA· | 2 | — | `V:Factions/Tau.xml:286` |
| `daJump` | cooldownMax(2), cooldownMin(2), elite(2), levelUpPriority(2), name(2), radius(2), rank(2), rankMax(2) | model | VA· | 2 | Дальний телепорт [ОБРАЗЕЦ: `V:Units/Orks/Weirdboy.xml`] | `V:Units/Orks/Weirdboy.xml:183` |
| `defensiveProtocols` | consumedActionPoints(2), consumedMovement(2), cooldown(2), levelUpPriority(2), name(2), rank(2), rankMax(2), requiredActionPoints(2) | beginTargets, model | VA· | 2 | — | `V:Units/Necrons/Lord.xml:185` |
| `deployAquilaMacroCannon` | cooldown(2), icon(2), name(2), requiredUpgrade(2), unit(2) | beginTargets, model, modifiers | VA· | 2 | — | `V:Factions/SpaceMarines.xml:343` |
| `deployCity` | charges(2) | model | VA· | 2 | — | `V:Factions/SpaceMarines.xml:308` |
| `deployFortress` | cooldown(2), cooldownScalesWithPace(2), icon(2), scaleInfluenceCost(2), unit(2) | beginTargets, model, modifiers | VA· | 2 | — | `V:Factions/SpaceMarines.xml:313` |
| `deployGravInhibitorDrone` | consumedActionPoints(2), consumedMovement(2), cooldown(2), name(2), requiredActionPoints(2), unitType(2), requiredUpgrade(1) | beginTargets, model, sharedCooldowns, modifiers | VA· | 2 | — | `V:Units/Tau/Pathfinder.xml:258` |
| `deployInterceptorDrone` | consumedActionPoints(2), consumedMovement(2), cooldown(2), name(2), requiredActionPoints(2), unitType(2) | beginTargets, model | VA· | 2 | — | `V:Units/Tau/SunSharkBomber.xml:118` |
| `deployPulseAcceleratorDrone` | consumedActionPoints(2), consumedMovement(2), cooldown(2), name(2), requiredActionPoints(2), unitType(2), requiredUpgrade(1) | beginTargets, model, sharedCooldowns, modifiers | VA· | 2 | — | `V:Units/Tau/Pathfinder.xml:213` |
| `deployReconDrone` | consumedActionPoints(2), consumedMovement(2), cooldown(2), name(2), requiredActionPoints(2), unitType(2), requiredUpgrade(1) | beginTargets, model, sharedCooldowns, modifiers | VA· | 2 | — | `V:Units/Tau/Pathfinder.xml:168` |
| `deployStealthDrone` | consumedActionPoints(2), consumedMovement(2), cooldown(2), name(2), requiredActionPoints(2), unitType(2) | beginTargets, model, modifiers | VA· | 2 | — | `V:Units/Tau/GhostkeelBattlesuit.xml:165` |
| `destructionProtocols` | levelUpPriority(2), name(2), passive(2), rank(2), rankMax(2) | beginTargets | VA· | 2 | — | `V:Units/Necrons/DestroyerLord.xml:215` |
| `destructorRenewer` | cooldown(2), name(2), rank(2), rankMax(2) | beginTargets, model, modifiers | VA· | 2 | — | `V:Units/Eldar/Spiritseer.xml:125` |
| `divineGuidance` | consumedActionPoints(2), consumedMovement(2), cooldown(2), name(2), requiredActionPoints(2) | beginTargets, conditions, model, modifiers | V·· | 2 | — | `V:Units/SistersOfBattle/Dominion.xml:138` |
| `doksTools` | cooldown(2), levelUpPriority(2), name(2), rank(2), rankMax(2) | beginTargets, model | VA· | 2 | — | `V:Units/Orks/Painboy.xml:108` |
| `dominate` | consumedActionPoints(2), cooldown(2), name(2), requiredActionPoints(2), requiredUpgrade(2) | beginTargets, model | VA· | 2 | — | `V:Units/Eldar/HemlockWraithfighter.xml:182` |
| `doom` | cooldown(2), name(2), rank(2), rankMax(2) | beginTargets, model | VA· | 2 | — | `V:Units/Eldar/FarseerSkyrunner.xml:215` |
| `eldritchStorm` | cooldown(2), elite(2), levelUpPriority(2), psychicPower(2), rank(2), rankMax(2), weaponSlotName(2) | model | VA· | 2 | — | `V:Units/Eldar/FarseerSkyrunner.xml:278` |
| `emboldenHorrify` | cooldown(2), name(2), rank(2), rankMax(2) | beginTargets, model | VA· | 2 | — | `V:Units/Eldar/Spiritseer.xml:216` |
| `enrichedRounds` | consumedActionPoints(2), consumedMovement(2), cooldown(2), elite(2), levelUpPriority(2), name(2), rank(2), rankMax(2), +1 | beginTargets, model | VA· | 2 | — | `V:Units/AdeptusMechanicus/SkitariiMarshal.xml:178` |
| `enslavement` | cooldown(2) | beginTargets, model | VA· | 2 | — | `V:Units/Neutral/Enslaver.xml:82` |
| `exaltedStrike` | cooldown(2), elite(2), levelUpPriority(2), name(2), rank(2), rankMax(2), weaponSlotName(2) | beginTargets, model, modifiers | VA· | 2 | — | `V:Units/ChaosSpaceMarines/ChaosLord.xml:205` |
| `experimentalProcedure` | cooldown(2), elite(2), levelUpPriority(2), name(2), rank(2), rankMax(2) | beginTargets, model | VA· | 2 | — | `V:Units/Orks/Painboy.xml:194` |
| `exploitWeaknesses` | consumedActionPoints(2), consumedMovement(2), cooldown(2), elite(2), name(2), rank(2), rankMax(2), requiredActionPoints(2) | beginTargets, model | VA· | 2 | — | `V:Units/Tyranids/TyranidPrime.xml:202` |
| `extraBitz` | name(2), rank(2), rankMax(2), cooldown(1), passive(1) | beginTargets, model | VA· | 2 | — | `V:Units/Orks/Painboy.xml:141` |
| `fadeAway` | consumedMovement(2), cooldown(2), name(2), requiredActionPoints(2), requiredMovement(2) | model, modifiers | VA· | 2 | — | `V:Units/Drukhari/Mandrake.xml:171` |
| `forTheGreaterGood` | cooldown(2), name(2), requiredUpgrade(1) | beginTargets, model, modifiers | VA· | 2 | — | `V:Factions/Tau.xml:317` |
| `frazzle` | cooldown(2), levelUpPriority(2), name(2), psychicPower(2), rank(2), rankMax(2), weaponSlotName(2) | model, modifiers | VA· | 2 | — | `V:Units/Orks/Weirdboy.xml:110` |
| `fullThrottle` | consumedActionPoints(2), consumedMovement(2), cooldown(2), rank(2), rankMax(2), requiredActionPoints(2), shoutString(2) | beginTargets, model | VA· | 2 | — | `V:Units/AstraMilitarum/TankCommander.xml:128` |
| `gateOfInfinity` | cooldown(2), name(2), psychicPower(2) | model, modifiers | VA· | 2 | — | `V:Units/Eldar/Warlock.xml:118` |
| `grabbinKlaw` | cooldown(2), requiredUpgrade(2) | beginTargets, model | VA· | 2 | — | `V:Units/Orks/Battlewagon.xml:118` |
| `graspingTail` | cooldown(2), name(2) | beginTargets, model | VA· | 2 | — | `V:Units/Tyranids/Malanthrope.xml:173` |
| `gravityWaveProjector` | cooldown(2), name(2) | beginTargets, model | VA· | 2 | — | `V:Units/Tau/GravInhibitorDrone.xml:68` |
| `gunnersKillOnSight` | consumedActionPoints(2), consumedMovement(2), cooldown(2), levelUpPriority(2), rank(2), rankMax(2), requiredActionPoints(2), shoutString(2) | beginTargets, model | VA· | 2 | — | `V:Units/AstraMilitarum/TankCommander.xml:163` |
| `hallucination` | cooldown(2), elite(2), levelUpPriority(2), name(2), rank(2), rankMax(2) | beginTargets, model | VA· | 2 | — | `V:Units/Eldar/Spiritseer.xml:258` |
| `hammerhand` | consumedActionPoints(2), consumedMovement(2), cooldown(2), name(2), psychicPower(2), requiredActionPoints(2) | beginTargets, model | VA· | 2 | — | `V:Units/Eldar/Warlock.xml:133` |
| `healingTears` | consumedActionPoints(2), consumedMovement(2), cooldown(2), name(2), rank(2), rankMax(2), requiredActionPoints(2) | beginTargets, model | VA· | 2 | — | `V:Units/SistersOfBattle/SaintCelestine.xml:220` |
| `hiveCommander` | consumedActionPoints(2), consumedMovement(2), cooldown(2), elite(2), name(2), rank(2), rankMax(2), requiredActionPoints(2) | beginTargets, model | VA· | 2 | — | `V:Units/Tyranids/HiveTyrant.xml:322` |
| `holophotonCountermeasures` | consumedActionPoints(2), consumedMovement(2), cooldown(2), name(2), requiredActionPoints(2) | beginTargets, model | VA· | 2 | — | `V:Units/Tau/GhostkeelBattlesuit.xml:134` |
| `ichorBlood` | consumedActionPoints(2), consumedMovement(2), cooldown(2), name(2), rank(2), rankMax(2), requiredActionPoints(2) | beginTargets, model | VA· | 2 | — | `V:Units/ChaosSpaceMarines/ChaosLord.xml:138` |
| `iconOfDespair` | cooldown(2), name(2), requiredUpgrade(2) | beginTargets, model | VA· | 2 | — | `V:Factions/ChaosSpaceMarines.xml:491` |
| `iconOfExcess` | cooldown(2), name(2), requiredUpgrade(2) | beginTargets, model | VA· | 2 | — | `V:Factions/ChaosSpaceMarines.xml:520` |
| `iconOfFlame` | cooldown(2), name(2), requiredUpgrade(2) | beginTargets, model | VA· | 2 | — | `V:Factions/ChaosSpaceMarines.xml:549` |
| `iconOfVengeance` | cooldown(2), name(2), requiredUpgrade(2) | beginTargets, model | VA· | 2 | — | `V:Factions/ChaosSpaceMarines.xml:428` |
| `iconOfWrath` | cooldown(2), name(2), requiredUpgrade(2) | beginTargets, model | VA· | 2 | — | `V:Factions/ChaosSpaceMarines.xml:462` |
| `infernalFusillade` | consumedActionPoints(2), consumedMovement(2), cooldown(2), name(2), requiredActionPoints(2) | beginTargets, model | VA· | 2 | — | `V:Units/ChaosSpaceMarines/RubricMarine.xml:91` |
| `ironWill` | beginOnDisappear(2), cooldown(2), elite(2), levelUpPriority(2), passive(2), rank(2), rankMax(2) | beginTargets, model | VA· | 2 | — | `V:Units/AstraMilitarum/LordCommissar.xml:231` |
| `jetCharge` | cooldown(2), name(2), rank(2), rankMax(2) | beginTargets, model, modifiers | VA· | 2 | — | `V:Units/Necrons/DestroyerLord.xml:158` |
| `kauyon` | consumedActionPoints(2), consumedMovement(2), cooldown(2), levelUpPriority(2), name(2), rank(2), rankMax(2), requiredActionPoints(2) | beginTargets, model, modifiers, sharedCooldowns | VA· | 2 | — | `V:Units/Tau/Commander.xml:278` |
| `khainesMight` | cooldown(2), name(2), rank(2), rankMax(2), consumedActionPoints(1), consumedMovement(1), passive(1), requiredActionPoints(1) | beginTargets, model | VA· | 2 | — | `V:Units/Eldar/Autarch.xml:168` |
| `leadTheRighteous` | consumedActionPoints(2), consumedMovement(2), cooldown(2), name(2), rank(2), rankMax(2), requiredActionPoints(2) | beginTargets, model | VA· | 2 | — | `V:Units/SistersOfBattle/Canoness.xml:202` |
| `levitate` | cooldownMax(2), cooldownMin(2), rank(2), rankMax(2) | model, modifiers | VA· | 2 | — | `V:Units/SpaceMarines/Librarian.xml:227` |
| `lifeLeech` | cooldown(2), levelUpPriority(2), psychicPower(2), rank(2), rankMax(2), weaponSlotName(2) | model, modifiers | VA· | 2 | — | `V:Units/AstraMilitarum/PrimarisPsyker.xml:132` |
| `linkedFire` | cooldown(2), name(2) | beginTargets, model | VA· | 2 | — | `V:Units/Eldar/FirePrism.xml:128` |
| `massIncubation` | cooldown(2), elite(2), name(2), rank(2), rankMax(2), consumedActionPoints(1), consumedMovement(1), levelUpPriority(1) | beginTargets, model | VA· | 2 | — | `V:Units/Tyranids/Tervigon.xml:278` |
| `mindControl` | passive(2) | beginTargets | VA· | 2 | — | `V:Units/Neutral/Enslaver.xml:65` |
| `mindWar` | cooldown(2), name(2), rank(2), rankMax(2) | beginTargets, model | VA· | 2 | — | `V:Units/Eldar/FarseerSkyrunner.xml:184` |
| `mindshackleScarabs` | cooldown(2), name(2), rank(2), rankMax(2) | beginTargets, model | VA· | 2 | — | `V:Units/Necrons/Cryptek.xml:217` |
| `miraculousIntervention` | beginOnDisappear(2), cooldown(2), name(2), passive(2) | beginTargets, model, modifiers | VA· | 2 | — | `V:Units/SistersOfBattle/SaintCelestine.xml:148` |
| `misfortune` | cooldown(2), psychicPower(2), requiredUpgrade(1) | beginTargets, model | VA· | 2 | — | `V:Units/AstraMilitarum/WyrdvanePsyker.xml:126` |
| `montka` | consumedActionPoints(2), consumedMovement(2), cooldown(2), levelUpPriority(2), name(2), rank(2), rankMax(2), requiredActionPoints(2) | beginTargets, model, modifiers, sharedCooldowns | VA· | 2 | — | `V:Units/Tau/Commander.xml:217` |
| `novaElectromagneticShockwave` | consumedActionPoints(2), consumedMovement(2), cooldown(2), name(2) | beginTargets, model, sharedCooldowns | VA· | 2 | — | `V:Units/Tau/RVarnaBattlesuit.xml:184` |
| `orationOfRestoration` | cooldown(2), elite(2), levelUpPriority(2), rank(2), rankMax(2) | beginTargets, model | VA· | 2 | — | `V:Units/SpaceMarines/Chaplain.xml:193` |
| `orbitalBombardment` | cooldown(2), requiredUpgrade(2) | beginTargets, model, modifiers | VA· | 2 | — | `V:Factions/SpaceMarines.xml:401` |
| `orbitalStrike` | cooldown(2), elite(2), levelUpPriority(2), rank(2), rankMax(2) | beginTargets, model | VA· | 2 | — | `V:Units/SpaceMarines/Captain.xml:192` |
| `powerStrike` | cooldown(2), icon(2), rank(2), rankMax(2), weaponSlotName(2) | model, modifiers | VA· | 2 | — | `V:Units/SpaceMarines/Captain.xml:123` |
| `poweredBolas` | consumedActionPoints(2), consumedMovement(2), requiredActionPoints(2), charges(1), cooldown(1) | beginTargets, model | V·· | 2 | — | `V:Items/ManCatcher.xml:4` |
| `preciseShot` | cooldown(2), icon(2), name(2), rank(2), rankMax(2), weaponSlotName(2) | model, modifiers | VA· | 2 | — | `V:Units/Tau/CadreFireblade.xml:318` |
| `projectShield` | cooldown(2), name(2) | beginTargets, model | VA· | 2 | — | `V:Units/Tau/ShieldDrone.xml:68` |
| `protectJinx` | cooldown(2), name(2), rank(2), rankMax(2) | beginTargets, model | VA· | 2 | — | `V:Units/Eldar/Spiritseer.xml:174` |
| `psychicMaelstrom` | cooldown(2), psychicPower(2), weaponSlotName(2), elite(1), levelUpPriority(1), rank(1), rankMax(1) | model | V·D | 2 | — | `V:Units/AstraMilitarum/PrimarisPsyker.xml:176` |
| `pulseAccelerator` | cooldown(2), name(2) | beginTargets, model | VA· | 2 | — | `V:Units/Tau/PulseAcceleratorDrone.xml:68` |
| `purchaseFood` | cooldown(2), costScalesWithPace(2), durationInSeconds(2), interfaceSound(2), name(2), requiredUpgrade(1) | modifiers, playerModifiers | VA· | 2 | — | `V:Factions/Tau.xml:420` |
| `purchasePopulation` | cooldown(2), costScalesWithPace(2), name(2), requiredUpgrade(2) | beginTargets, model, modifiers | VA· | 2 | — | `V:Factions/Tau.xml:441` |
| `purchaseResearch` | cooldown(2), costScalesWithPace(2), durationInSeconds(2), interfaceSound(2), name(2), requiredUpgrade(2) | modifiers, playerModifiers | VA· | 2 | — | `V:Factions/Tau.xml:378` |
| `rapaciousHunger` | consumedActionPoints(2), consumedMovement(2), cooldown(2), name(2), requiredActionPoints(2) | beginTargets, model | VA· | 2 | — | `V:Units/Tyranids/Haruspex.xml:127` |
| `reaper` | consumedActionPoints(2), consumedMovement(2), cooldown(2), elite(2), levelUpPriority(2), name(2), rank(2), rankMax(2), +1 | beginTargets, model | VA· | 2 | — | `V:Units/Necrons/DestroyerLord.xml:236` |
| `repair` | cooldown(2) | beginTargets, model | VA· | 2 | — | `V:Units/Tau/BuilderDrone.xml:104` |
| `resurrectionOrb` | cooldown(2), levelUpPriority(2), name(2), rank(2), rankMax(2) | beginTargets, model | VA· | 2 | — | `V:Units/Necrons/Cryptek.xml:156` |
| `returnToTheShadows` | consumedActionPoints(2), consumedMovement(2), cooldown(2), requiredActionPoints(2) | beginTargets, model | VA· | 2 | — | `V:Units/Neutral/NeophyteHybrid.xml:82` |
| `righteousJudgement` | cooldown(2), elite(2), levelUpPriority(2), name(2), rank(2), rankMax(2) | beginTargets, model | VA· | 2 | — | `V:Units/SistersOfBattle/Canoness.xml:290` |
| `rinyon` | consumedActionPoints(2), consumedMovement(2), levelUpPriority(2), name(2), rank(2), rankMax(2), requiredActionPoints(2), cooldown(1), +2 | beginTargets, model, modifiers, sharedCooldowns | VA· | 2 | — | `V:Units/Tau/Commander.xml:339` |
| `riteOfBlood` | cooldown(2), durationInSeconds(2), interfaceSound(2), name(2), requiredUpgrade(2) | actorModifiers, modifiers | V·D | 2 | — | `V:Cities/ChaosSpaceMarines.xml:44` |
| `riteOfChange` | cooldown(2), durationInSeconds(2), interfaceSound(2), name(2), requiredUpgrade(2) | actorModifiers, modifiers | V·D | 2 | — | `V:Cities/ChaosSpaceMarines.xml:4` |
| `riteOfPestilence` | cooldown(2), durationInSeconds(2), interfaceSound(2), name(2), requiredUpgrade(2) | actorModifiers, modifiers | V·D | 2 | — | `V:Cities/ChaosSpaceMarines.xml:24` |
| `riteOfUnholyPleasure` | cooldown(2), durationInSeconds(2), interfaceSound(2), name(2), requiredUpgrade(2) | actorModifiers, modifiers | V·D | 2 | — | `V:Cities/ChaosSpaceMarines.xml:64` |
| `ritesOfWar` | levelUpPriority(2), rank(2), rankMax(2), consumedActionPoints(1), consumedMovement(1), cooldown(1), passive(1), requiredActionPoints(1) | beginTargets, model | VA· | 2 | — | `V:Units/SpaceMarines/Chaplain.xml:100` |
| `rollOverThem` | cooldown(2), levelUpPriority(2), rank(2), rankMax(2), shoutString(2), weaponSlotName(2) | model, modifiers | VA· | 2 | — | `V:Units/AstraMilitarum/TankCommander.xml:197` |
| `royalGuard` | cooldown(2), elite(2), levelUpPriority(2), name(2), rank(2), rankMax(2) | beginTargets, model | VA· | 2 | — | `V:Units/Necrons/Lord.xml:242` |
| `sacredHealing` | cooldown(2), name(2) | beginTargets, model | VA· | 2 | — | `V:Units/SistersOfBattle/Hospitaller.xml:169` |
| `sciersGaze` | cooldown(1), cooldownMax(1), cooldownMin(1), psychicPower(1), rank(1), rankMax(1) | beginTargets, model | VA· | 2 | — | `V:Units/AstraMilitarum/PrimarisPsyker.xml:151` |
| `scryerskull` | cooldownMax(2), cooldownMin(2), name(2), rank(2), rankMax(2) | beginTargets, model | VA· | 2 | — | `V:Units/AdeptusMechanicus/TechPriestDominus.xml:130` |
| `serpentShield` | consumedActionPoints(2), consumedMovement(2), cooldown(2), requiredActionPoints(2), weaponSlotName(2) | model | VA· | 2 | — | `V:Units/Eldar/WaveSerpent.xml:125` |
| `shockwave` | cooldown(2), levelUpPriority(2), rank(2), rankMax(2) | beginTargets, model, modifiers | VA· | 2 | — | `V:Units/SpaceMarines/Librarian.xml:189` |
| `shrouding` | consumedActionPoints(2), cooldown(2), name(2), requiredActionPoints(2) | beginTargets, model | VA· | 2 | — | `V:Units/Eldar/HemlockWraithfighter.xml:154` |
| `singularPurpose` | consumedActionPoints(2), consumedMovement(2), cooldown(2), icon(2), name(2), requiredActionPoints(2) | beginTargets, model | VA· | 2 | — | `V:Units/Tyranids/NornEmissary.xml:167` |
| `solarPulse` | cooldown(2), elite(2), levelUpPriority(2), name(2), rank(2), rankMax(2) | beginTargets, model | VA· | 2 | — | `V:Units/Necrons/Cryptek.xml:251` |
| `spawnUnits` | cooldown(2), cooldownRemaining(2), cooldownScalesWithPace(2), countMax(2), icon(2), unit(2), visible(2) | — | VA· | 2 | — | `V:Units/Neutral/CatachanDevilLair.xml:35` |
| `splinteredGenius` | consumedActionPoints(2), consumedMovement(2), cooldown(2), elite(2), name(2), rank(2), rankMax(2), requiredActionPoints(2), +1 | beginTargets, conditions, model | V·D | 2 | — | `V:Units/Drukhari/Archon.xml:284` |
| `stealthField` | cooldown(2), name(2) | beginTargets, model | VA· | 2 | — | `V:Units/Tau/StealthDrone.xml:68` |
| `strikeAndShroud` | consumedActionPoints(2), consumedMovement(2), cooldownMax(2), cooldownMin(2), elite(2), levelUpPriority(2), rank(2), rankMax(2), +2 | beginTargets, model | VA· | 2 | — | `V:Units/AstraMilitarum/TankCommander.xml:216` |
| `summaryExecution` | consumedActionPoints(2), consumedMovement(2), cooldown(2), requiredActionPoints(2), rank(1), rankMax(1) | beginTargets, model | VA· | 2 | — | `V:Units/AstraMilitarum/LordCommissar.xml:179` |
| `taleOfTheFaithful` | consumedActionPoints(2), consumedMovement(2), cooldown(2), name(2), requiredActionPoints(2) | beginTargets, model | VA· | 2 | — | `V:Units/SistersOfBattle/Imagifier.xml:153` |
| `taleOfTheStoic` | consumedActionPoints(2), consumedMovement(2), cooldown(2), name(2), requiredActionPoints(2) | beginTargets, model | VA· | 2 | — | `V:Units/SistersOfBattle/Imagifier.xml:120` |
| `taleOfTheWarrior` | consumedActionPoints(2), consumedMovement(2), cooldown(2), name(2), requiredActionPoints(2) | beginTargets, model | VA· | 2 | — | `V:Units/SistersOfBattle/Imagifier.xml:87` |
| `techAdept` | cooldown(2), name(2), rank(2), rankMax(2) | beginTargets, model | VA· | 2 | — | `V:Units/AdeptusMechanicus/TechPriestManipulus.xml:129` |
| `telekineDome` | cooldown(2), elite(2), levelUpPriority(2), rank(2), rankMax(2) | beginTargets, model | VA· | 2 | — | `V:Units/SpaceMarines/Librarian.xml:244` |
| `theBoundCoalescent` | icon(2), name(2), requiredUpgrade(2) | beginTargets, endTargets, model | VA· | 2 | — | `V:Units/Necrons/TranscendentCtan.xml:204` |
| `theEmperorsVengeance` | consumedActionPoints(2), consumedMovement(2), cooldown(2), elite(2), levelUpPriority(2), name(2), rank(2), rankMax(2), +1 | beginTargets, model | VA· | 2 | — | `V:Units/SistersOfBattle/SaintCelestine.xml:272` |
| `thePassion` | consumedActionPoints(2), consumedMovement(2), cooldown(2), name(2), requiredActionPoints(2) | beginTargets, conditions, model, modifiers | VA· | 2 | — | `V:Units/SistersOfBattle/Canoness.xml:147` |
| `vectoredAfterburners` | consumedActionPoints(2), consumedMovement(2), cooldown(2) | beginTargets, model | VA· | 2 | — | `V:Units/SpaceMarines/StormtalonGunship.xml:100` |
| `virtueOfIntolerance` | consumedActionPoints(2), consumedMovement(2), cooldown(2), name(2), requiredActionPoints(2) | beginTargets, conditions, model, modifiers | VA· | 2 | — | `V:Units/SistersOfBattle/CelestianInsidiant.xml:115` |
| `voidStrike` | cooldown(2), name(2), rank(2), rankMax(2), weaponSlotName(2) | model, modifiers | VA· | 2 | — | `V:Units/Necrons/Lord.xml:169` |
| `warShout` | consumedActionPoints(2), consumedMovement(2), cooldown(2), name(2), requiredActionPoints(2), requiredUpgrade(2) | beginTargets, model, modifiers | VA· | 2 | — | `V:Units/Eldar/HowlingBanshee.xml:128` |
| `warpJumpGenerator` | consumedActionPoints(2), consumedMovement(2), cooldown(2), name(2), range(2), requiredActionPoints(2), requiredMovement(2) | endTargets, model | VA· | 2 | Пользовательский фильтр цели не сработал: предлагались все видимые клетки [ТЕСТ] | `V:Units/Eldar/WarpSpider.xml:96` |
| `warpath` | cooldown(2), name(2), consumedActionPoints(1), levelUpPriority(1), rank(1), rankMax(1) | beginTargets, model | VA· | 2 | — | `V:Units/Orks/Weirdboy.xml:130` |
| `webwayArtillery` | cooldown(2), durationInSeconds(2), interfaceSound(2), name(2), requiredUpgrade(2) | beginTargets, modifiers | VA· | 2 | — | `V:Factions/Drukhari.xml:604` |
| `aggressionOverride` | consumedActionPoints(1), consumedMovement(1), cooldown(1), name(1), rank(1), rankMax(1), requiredActionPoints(1) | beginTargets, model | V·· | 1 | — | `V:Units/AdeptusMechanicus/SkitariiMarshal.xml:123` |
| `agile` | consumedActionPoints(1), consumedMovement(1), cooldown(1), name(1), requiredActionPoints(1) | beginTargets, model | V·· | 1 | — | `V:Units/SistersOfBattle/LightningFighter.xml:77` |
| `ancientEvil` | consumedActionPoints(1), consumedMovement(1), cooldown(1), name(1), rank(1), rankMax(1), requiredActionPoints(1) | beginTargets, model | V·· | 1 | — | `V:Units/Drukhari/Archon.xml:218` |
| `attackSquig` | levelUpPriority(1), rank(1), rankMax(1), weaponSlotName(1) | modifiers | V·· | 1 | — | `V:Units/Orks/Warboss.xml:138` |
| `bigBoss` | levelUpPriority(1), name(1), passive(1), rank(1), rankMax(1) | beginTargets | V·· | 1 | — | `V:Units/Orks/Warboss.xml:150` |
| `blightGrenade` | charges(1), consumedActionPoints(1), consumedMovement(1), requiredActionPoints(1) | beginTargets, model | V·· | 1 | — | `V:Items/BlightGrenade.xml:4` |
| `blindGrenade` | charges(1), consumedActionPoints(1), consumedMovement(1), requiredActionPoints(1) | beginTargets, model | V·· | 1 | — | `V:Items/BlindGrenade.xml:4` |
| `bloodDancer` | consumedActionPoints(1), consumedMovement(1), cooldown(1), name(1), rank(1), rankMax(1), requiredActionPoints(1) | beginTargets, model | V·· | 1 | — | `V:Units/Drukhari/Succubus.xml:175` |
| `bustHeads` | consumedActionPoints(1), consumedMovement(1), cooldown(1), name(1), rank(1), rankMax(1), requiredActionPoints(1) | beginTargets, model | V·· | 1 | — | `V:Units/Orks/Warboss.xml:168` |
| `catechismOfRepugnance` | consumedActionPoints(1), consumedMovement(1), cooldown(1), name(1), rank(1), rankMax(1), requiredActionPoints(1) | beginTargets, model | V·· | 1 | — | `V:Units/SistersOfBattle/Dialogus.xml:229` |
| `channelMentalEmissions` | levelUpPriority(1), name(1), passive(1), rank(1), rankMax(1) | beginTargets | V·· | 1 | — | `V:Units/Orks/Weirdboy.xml:162` |
| `combatStimulant` | charges(1), consumedActionPoints(1), consumedMovement(1), requiredActionPoints(1) | beginTargets, model | V·· | 1 | — | `V:Items/CombatStimulant.xml:4` |
| `controlEdict` | cooldown(1), name(1), rank(1), rankMax(1) | beginTargets, model | V·· | 1 | — | `V:Units/AdeptusMechanicus/SkitariiMarshal.xml:91` |
| `dataBlessedAutosermon` | consumedActionPoints(1), consumedMovement(1), cooldown(1), elite(1), levelUpPriority(1), name(1), rank(1), rankMax(1), +1 | beginTargets, model | V·· | 1 | — | `V:Units/AdeptusMechanicus/TechPriestManipulus.xml:230` |
| `deathBeforeDisgrace` | consumedActionPoints(1), consumedMovement(1), cooldown(1), name(1), rank(1), rankMax(1), requiredActionPoints(1) | beginTargets, model | V·· | 1 | — | `V:Units/SistersOfBattle/Canoness.xml:237` |
| `deedsOfGlory` | levelUpPriority(1), passive(1), rank(1), rankMax(1) | beginTargets | V·· | 1 | — | `V:Units/SpaceMarines/Captain.xml:172` |
| `destroyerBlades` | cooldown(1), visible(1), weaponSlotName(1) | model | V·· | 1 | — | `V:Units/ChaosSpaceMarines/ChaosRhino.xml:134` |
| `diffusionField` | consumedActionPoints(1), consumedMovement(1), cooldown(1), name(1), requiredActionPoints(1) | beginTargets, model | V·· | 1 | — | `V:Units/Tyranids/Maleceptor.xml:167` |
| `dimensionalKey` | cooldown(1) | model | V·· | 1 | — | `V:Items/DimensionalKey.xml:4` |
| `dogmaAstrates` | levelUpPriority(1), passive(1), rank(1), rankMax(1) | beginTargets | V·· | 1 | — | `V:Units/SpaceMarines/Chaplain.xml:173` |
| `dynasty` | levelUpPriority(1), name(1), passive(1), rank(1), rankMax(1) | beginTargets | V·· | 1 | — | `V:Units/Necrons/Lord.xml:221` |
| `faolchusWing` | consumedMovement(1), cooldown(1) | beginTargets, model | V·· | 1 | — | `V:Items/FaolchusWing.xml:4` |
| `flankSpeed` | consumedActionPoints(1), consumedMovement(1), cooldown(1), name(1), requiredActionPoints(1) | beginTargets, model | V·· | 1 | — | `V:Units/SistersOfBattle/CerastusKnightLancer.xml:113` |
| `forbiddenKnowledge` | charges(1), consumedActionPoints(1), consumedMovement(1), requiredActionPoints(1) | beginTargets, model | V·· | 1 | — | `V:Items/ForbiddenKnowledge.xml:4` |
| `jokaeroDigitalWeapon` | consumedActionPoints(1), consumedMovement(1), cooldown(1), icon(1), requiredActionPoints(1) | beginTargets, model | V·· | 1 | — | `V:Items/JokaeroDigitalWeapon.xml:4` |
| `laurelsOfCommand` | consumedActionPoints(1), consumedMovement(1), cooldown(1), icon(1), requiredActionPoints(1) | beginTargets, model | V·· | 1 | — | `V:Items/LaurelsOfCommand.xml:4` |
| `onslaught` | consumedActionPoints(1), consumedMovement(1), cooldown(1), name(1), rank(1), rankMax(1), requiredActionPoints(1) | beginTargets, model | V·· | 1 | — | `V:Units/Tyranids/HiveTyrant.xml:260` |
| `senseOfStone` | consumedActionPoints(1), consumedMovement(1), cooldown(1), levelUpPriority(1), name(1), rank(1), rankMax(1), requiredActionPoints(1) | beginTargets, model, sharedCooldowns | V·· | 1 | — | `V:Units/Tau/Ethereal.xml:217` |
| `soulHarvest` | consumedActionPoints(1), consumedMovement(1), cooldown(1), name(1), rank(1), rankMax(1), requiredActionPoints(1) | beginTargets, model | V·· | 1 | — | `V:Units/Drukhari/Archon.xml:251` |
| `stormOfFire` | consumedActionPoints(1), consumedMovement(1), cooldown(1), levelUpPriority(1), name(1), rank(1), rankMax(1), requiredActionPoints(1) | beginTargets, model, sharedCooldowns | V·· | 1 | — | `V:Units/Tau/Ethereal.xml:257` |
| `stunGrenade` | charges(1), consumedActionPoints(1), consumedMovement(1), icon(1), requiredActionPoints(1) | beginTargets, model | V·· | 1 | — | `V:Items/StunGrenade.xml:4` |
| `subvertCity` | cooldown(1), name(1) | beginTargets, model | V·· | 1 | — | `V:Factions/Tau.xml:351` |
| `temporaryShield` | charges(1), consumedActionPoints(1), consumedMovement(1), requiredActionPoints(1) | beginTargets, model | V·· | 1 | — | `V:Items/TemporaryShield.xml:4` |
| `theEmperorsDeliverance` | consumedActionPoints(1), consumedMovement(1), cooldown(1), name(1), requiredActionPoints(1) | beginTargets, conditions, model, modifiers | V·· | 1 | — | `V:Units/SistersOfBattle/Seraphim.xml:145` |
| `transcendentBliss` | cooldown(1), durationInSeconds(1), interfaceSound(1), name(1), requiredUpgrade(1) | actorModifiers, modifiers | V·· | 1 | — | `V:Cities/Eldar.xml:33` |
| `uncreatorGauntlet` | consumedActionPoints(1), consumedMovement(1), cooldown(1), icon(1), requiredActionPoints(1) | beginTargets, model | V·· | 1 | — | `V:Items/UncreatorGauntlet.xml:4` |
| `verseOfHolyPiety` | consumedActionPoints(1), consumedMovement(1), cooldown(1), name(1), rank(1), rankMax(1), requiredActionPoints(1) | beginTargets, model | V·· | 1 | — | `V:Units/SistersOfBattle/Dialogus.xml:175` |
| `warHymn` | consumedActionPoints(1), consumedMovement(1), cooldown(1), elite(1), levelUpPriority(1), name(1), rank(1), rankMax(1), +1 | beginTargets, model | V·· | 1 | — | `V:Units/SistersOfBattle/Dialogus.xml:282` |
| `willOfAsuryan` | consumedActionPoints(1), consumedMovement(1), cooldown(1), name(1), rank(1), rankMax(1), requiredActionPoints(1) | beginTargets, model | V·· | 1 | — | `V:Units/Eldar/FarseerSkyrunner.xml:246` |
| `wrathOfMars` | consumedActionPoints(1), consumedMovement(1), cooldown(1), name(1), rank(1), rankMax(1), requiredActionPoints(1) | beginTargets, model | V·· | 1 | — | `V:Units/AdeptusMechanicus/TechPriestDominus.xml:175` |
| `zephyrsGrace` | cooldown(1), elite(1), levelUpPriority(1), name(1), rank(1), rankMax(1) | beginTargets, model | V·· | 1 | — | `V:Units/Tau/Ethereal.xml:331` |
