# Каталог типов действий (`<actions>`)

> Сгенерировано `tools/build_catalogs.py` (HEAD `92df7c0`), вручную не править. Легенда и пути слоёв — `README.md` этой папки.

## По корням (кроме `unit`)

Тип без образца в нужном корне — «нет образца».

- **`building`**: `produceUnit` (VAD), `constructBuilding` (VAD), `acquireTile` (VAD), `clearTile` (VAD), `rapidRise` (VA), `reclaimUnit` (VA), `constructFeature` (VA)
- **`city`**: `tactic` (VAD), `asuryaniArrivals` (VA), `riteOfBlood` (VD), `riteOfChange` (VD), `riteOfPestilence` (VD), `riteOfUnholyPleasure` (VD), `transcendentBliss` (V)
- **`faction`**: `installSupportSystem` (VA), `doctrina` (VAD), `tactic` (VA), `genericPlayerAbility` (VAD), `soulHunger` (VA), `purchaseEnergy` (VAD), `canticle` (V), `litanyOfTheElectromancer` (VA), `activateWebwayGate` (VA), `webwayRedoubt` (VA), `convertWildlife` (VAD), `markOfKhorne` (VAD), `markOfNurgle` (VAD), `markOfSlaanesh` (VAD), `markOfTzeentch` (VAD), `orbitalScan` (VA), `powerSurge` (VA), `purchaseOre` (VA), `archonsInspection` (VA), `deployAquilaMacroCannon` (VA), `deployCity` (VA), `deployFortress` (VA), `forTheGreaterGood` (VA), `iconOfDespair` (VA), `iconOfExcess` (VA), `iconOfFlame` (VA), `iconOfVengeance` (VA), `iconOfWrath` (VA), `orbitalBombardment` (VA), `purchaseFood` (VA), `purchasePopulation` (VA), `purchaseResearch` (VA), `webwayArtillery` (VA), `subvertCity` (V)
- **`item`**: `genericUnitAbility` (V), `poweredBolas` (V), `blightGrenade` (V), `blindGrenade` (V), `combatStimulant` (V), `dimensionalKey` (V), `faolchusWing` (V), `forbiddenKnowledge` (V), `jokaeroDigitalWeapon` (V), `laurelsOfCommand` (V), `mediPack` (V), `stunGrenade` (V), `temporaryShield` (V), `uncreatorGauntlet` (V)

## Все типы

| Тип | Атрибуты | Блоки | Где | Всего | Назначение | Пример |
|---|---|---|---|---:|---|---|
| `die` | — | model | VAD | 727 | Служебное: анимация и звук гибели в `<model><action/>` [ОБРАЗЕЦ] | `V:Units/AdeptusMechanicus/ArchaeopterStratoraptor.xml:74` |
| `attack` | — | model | VAD | 718 | Служебное: анимации и звук атаки [ОБРАЗЕЦ] | `V:Units/AdeptusMechanicus/ArchaeopterStratoraptor.xml:68` |
| `move` | — | model | VAD | 674 | Служебное: анимации и звук движения [ОБРАЗЕЦ] | `V:Units/AdeptusMechanicus/ArchaeopterStratoraptor.xml:82` |
| `produceUnit` | unit, requiredUpgrade, useConditionsForVisiblity, enabled, visible | conditions | VAD | 666 | Производство юнита `unit`; `requiredUpgrade` — технология [ОБРАЗЕЦ] | `V:Buildings/AdeptusMechanicus/Aircraft.xml:37` |
| `genericUnitAbility` | name, icon, passive, cooldown, consumedActionPoints, consumedMovement, useConditionsForVisiblity, rank, +13 | beginTargets, model, modifiers, conditions, perTurnProcessUseConditions, combatEndedProcessUseConditions | VAD | 487 | `passive="1"` — пассивная; цели и эффекты в `beginTargets` [ОБРАЗЕЦ] | `V:Items/AdamantiumWeaveVest.xml:4` |
| `idle` | — | model | VAD | 484 | Служебное: анимация покоя [ОБРАЗЕЦ] | `V:Units/AdeptusMechanicus/ArchaeopterStratoraptor.xml:81` |
| `constructBuilding` | building, requiredUpgrade | — | VAD | 306 | Постройка здания `building`; `requiredUpgrade` — технология [ОБРАЗЕЦ] | `V:Buildings/AdeptusMechanicus/Construction.xml:57` |
| `throwGrenade` | cooldown, weaponSlotName, requiredUpgrade, consumedActionPoints, requiredActionPoints | model | VAD | 240 | Бросок гранаты из слота `weaponSlotName` [ОБРАЗЕЦ] | `V:Units/AstraMilitarum/AttilanRoughRider.xml:86` |
| `hammerOfWrath` | consumedActionPoints, consumedMovement, cooldown, requiredUpgrade, requiredActionPoints, name, icon, useConditionsForVisiblity, +2 | beginTargets, model, conditions, sharedCooldowns | VAD | 156 | — | `V:Units/AdeptusMechanicus/ArmigerHelverin.xml:80` |
| `auraOfFear` | passive, enabled, visible | beginTargets | VAD | 138 | Пассивная аура страха (`passive="1"`) [ОБРАЗЕЦ] | `V:Units/AdeptusMechanicus/KnightCrusader.xml:102` |
| `useWeapon` | cooldown, weaponSlotName, consumedActionPoints, requiredActionPoints, requiredUpgrade, psychicPower, consumedMovement, requiredMovement, +7 | model, sharedCooldowns, modifiers | VAD | 135 | Оружие из слота `weaponSlotName` [ОБРАЗЕЦ]; пустую клетку не принимает [ТЕСТ] | `V:Units/AstraMilitarum/ArmouredSentinel.xml:130` |
| `jink` | consumedActionPoints, consumedMovement, cooldown, requiredActionPoints, enabled, name, visible | beginTargets, conditions, model | VAD | 101 | — | `V:Units/AdeptusMechanicus/ArchaeopterStratoraptor.xml:89` |
| `webwayTravel` | name | model, modifiers, endTargets | VA· | 89 | Проход по сети порталов; `webwayGate` — юнит-портал [ВИКИ]; риск вылета — `14` | `V:Units/Drukhari/Archon.xml:106` |
| `shop` | — | — | VAD | 80 | Служебное действие героя [ОБРАЗЕЦ] | `V:Units/AdeptusMechanicus/SkitariiMarshal.xml:216` |
| `levelUp` | — | — | VAD | 79 | Служебное действие героя [ОБРАЗЕЦ] | `V:Units/AdeptusMechanicus/SkitariiMarshal.xml:215` |
| `necrodermisRepair` | consumedActionPoints, consumedMovement, cooldown, name, requiredActionPoints, requiredUpgrade | beginTargets, conditions, model, modifiers | VA· | 70 | — | `V:Units/Drukhari/Raider.xml:110` |
| `orbitalDeployment` | requiredUpgrade | model, modifiers | VA· | 59 | — | `V:Units/SpaceMarines/Apothecary.xml:135` |
| `quantumShielding` | cooldown, name, passive, icon, useConditionsForVisiblity, requiredUpgrade, visible, consumedActionPoints, +3 | beginTargets, perTurnProcessUseConditions, conditions | VAD | 59 | Носитель пассивки с `perTurnProcessUseConditions` [ОБРАЗЕЦ]; см. `14` | `V:Units/Necrons/AnnihilationBarge.xml:146` |
| `createSmokeScreen` | cooldown, icon, requiredUpgrade, name, useConditionsForVisiblity | beginTargets, model, conditions, sharedCooldowns | VAD | 57 | — | `V:Units/AstraMilitarum/ArmouredSentinel.xml:85` |
| `dimensionalCorridor` | cooldown, name, icon, requiredUpgrade | model, modifiers, conditions | VAD | 55 | Встроенный телепорт, цели по трейту-метке [ТЕСТ] | `V:Units/Necrons/Cryptek.xml:131` |
| `subterraneanAssault` | name | modifiers | VA· | 51 | — | `V:Units/Tyranids/Biovore.xml:154` |
| `combatDrugs` | consumedActionPoints, consumedMovement, cooldown, name, requiredUpgrade | beginTargets, model, modifiers, sharedCooldowns | VA· | 50 | — | `V:Units/Drukhari/Archon.xml:138` |
| `tactic` | name, cooldown, durationInSeconds, interfaceSound, requiredUpgrade, icon, passive | modifiers, playerModifiers, actorModifiers, conditions, sharedCooldowns, model | VAD | 49 | — | `V:Cities/AstraMilitarum.xml:4` |
| `cycleWeapon` | interfaceSound, weaponSlotNames | — | VAD | 48 | — | `V:Units/AstraMilitarum/AttilanRoughRider.xml:84` |
| `setRallyPoint` | — | — | VAD | 34 | — | `V:Units/AdeptusMechanicus/Headquarters.xml:62` |
| `instinctiveBehaviourOverride` | consumedActionPoints, consumedMovement, cooldown, name, requiredActionPoints | beginTargets, conditions, model, modifiers | VA· | 32 | — | `V:Units/Tyranids/Biovore.xml:117` |
| `jumpPack` | cooldown, name | model, modifiers, beginTargets, endTargets | VAD | 32 | Прыжок с блоками `beginTargets`/`endTargets` [ОБРАЗЕЦ] | `V:Units/AdeptusMechanicus/PteraxiiSterylizor.xml:88` |
| `ereWeGo` | consumedActionPoints, consumedMovement, cooldown, requiredActionPoints, requiredMovement, usableInTransport | beginTargets, model | VA· | 30 | — | `V:Units/Orks/BigMek.xml:118` |
| `installSupportSystem` | cooldown, name, requiredUpgrade | beginTargets, model | VA· | 30 | — | `V:Factions/Tau.xml:499` |
| `supersonic` | consumedMovement, cooldown, consumedActionPoints, name, requiredActionPoints, requiredUpgrade | beginTargets, model, conditions, modifiers | VA· | 29 | — | `V:Units/AstraMilitarum/Thunderbolt.xml:84` |
| `scout` | consumedActionPoints, consumedMovement, cooldown, requiredActionPoints | beginTargets, model | VA· | 28 | — | `V:Units/AstraMilitarum/ScoutSentinel.xml:80` |
| `clearTileUnitAbility` | cooldown, icon, name | beginTargets, modifiers, model | VAD | 27 | — | `V:Units/AdeptusMechanicus/CyberneticaDatasmith.xml:108` |
| `deployGunDrone` | consumedActionPoints, consumedMovement, cooldown, name, requiredActionPoints, unitType, requiredUpgrade | beginTargets, model, sharedCooldowns | VA· | 24 | — | `V:Units/Tau/BroadsideBattlesuit.xml:128` |
| `acquireTile` | icon, name | modifiers | VAD | 23 | — | `V:Buildings/AdeptusMechanicus/Construction.xml:37` |
| `clearTile` | icon, name | modifiers | VAD | 23 | — | `V:Buildings/AdeptusMechanicus/Construction.xml:48` |
| `doctrina` | cooldown, durationInSeconds, interfaceSound, name, rankMax, scaleInfluenceCost, requiredUpgrade, icon | modifiers, unitModifiers, sharedCooldowns | VAD | 23 | — | `V:Factions/AdeptusMechanicus.xml:610` |
| `deployMarkerDrone` | consumedActionPoints, consumedMovement, cooldown, name, requiredActionPoints, requiredUpgrade, unitType | beginTargets, model, sharedCooldowns | VA· | 22 | — | `V:Units/Tau/BroadsideBattlesuit.xml:220` |
| `deployShieldDrone` | consumedActionPoints, consumedMovement, cooldown, name, requiredActionPoints, requiredUpgrade, unitType | beginTargets, model, sharedCooldowns | VA· | 22 | — | `V:Units/Tau/BroadsideBattlesuit.xml:174` |
| `foundCity` | icon, name | model, modifiers, beginTargets | VAD | 19 | — | `V:Units/AdeptusMechanicus/CyberneticaDatasmith.xml:94` |
| `bondingKnifeRitual` | consumedActionPoints, consumedMovement, cooldown, name, requiredActionPoints, requiredUpgrade | beginTargets, model | VA· | 18 | — | `V:Units/Tau/BroadsideBattlesuit.xml:92` |
| `rapidRise` | interfaceSound, name | modifiers | VA· | 18 | — | `V:Buildings/Necrons/Aircraft.xml:30` |
| `genericPlayerAbility` | cooldown, name, interfaceSound, icon, requiredUpgrade, costScalesWithPace | beginTargets, modifiers, model | VAD | 17 | — | `V:Factions/Drukhari.xml:417` |
| `turboBoost` | consumedMovement, cooldown, name, consumedActionPoints, requiredActionPoints | beginTargets, model | VA· | 17 | — | `V:Units/Drukhari/Reaver.xml:110` |
| `stomp` | consumedActionPoints, cooldown, requiredActionPoints, weaponSlotName | — | VA· | 16 | — | `V:Units/AdeptusMechanicus/KnightCrusader.xml:142` |
| `markerlight` | cooldown, name, consumedActionPoints, consumedMovement, requiredActionPoints | beginTargets, model | VA· | 15 | — | `V:Units/Tau/CadreFireblade.xml:93` |
| `reclaimUnit` | cooldown, interfaceSound, name | modifiers | VA· | 15 | — | `V:Buildings/Tyranids/Aircraft.xml:30` |
| `blessingsOfTheOmnissiah` | cooldown, name, consumedActionPoints, requiredActionPoints, consumedMovement, rank, rankMax | beginTargets, model, conditions | VA· | 14 | — | `V:Units/AstraMilitarum/TechpriestEnginseer.xml:144` |
| `mediPack` | cooldown, requiredUpgrade, charges, consumedActionPoints, consumedMovement, requiredActionPoints | beginTargets, model, conditions | VA· | 13 | — | `V:Items/RecoveryPackage.xml:4` |
| `signum` | consumedActionPoints, consumedMovement, cooldown, requiredUpgrade, name, requiredActionPoints | beginTargets, model, modifiers | VA· | 13 | — | `V:Units/SpaceMarines/DevastatorCenturion.xml:103` |
| `vectoredEngines` | consumedActionPoints, consumedMovement, cooldown, name, requiredActionPoints, requiredUpgrade | beginTargets, model, modifiers | VA· | 12 | — | `V:Units/Eldar/FirePrism.xml:184` |
| `daemonforge` | consumedActionPoints, consumedMovement, cooldown, name, requiredUpgrade | beginTargets, model | VA· | 11 | — | `V:Units/ChaosSpaceMarines/Defiler.xml:153` |
| `crystalTargetingMatrix` | consumedActionPoints, consumedMovement, cooldown, name, requiredUpgrade | beginTargets, model, modifiers | VA· | 10 | — | `V:Units/Eldar/FirePrism.xml:160` |
| `soulHunger` | cooldown, durationInSeconds, interfaceSound, name, requiredUpgrade, icon | modifiers, unitModifiers, playerModifiers | VA· | 10 | — | `V:Factions/Drukhari.xml:501` |
| `lightOfTheEmperor` | consumedActionPoints, consumedMovement, cooldown, name, requiredActionPoints | beginTargets, conditions, model, modifiers | VA· | 9 | — | `V:Units/SistersOfBattle/BattleSister.xml:114` |
| `powerOfTheMachineSpirit` | consumedActionPoints, consumedMovement, cooldown, requiredActionPoints | beginTargets, model | VAD | 9 | — | `V:Units/SpaceMarines/LandRaider.xml:132` |
| `constructImperialStrongpoint` | cooldown, icon, requiredUpgrade, name | beginTargets, model, modifiers | VA· | 8 | — | `V:Units/AstraMilitarum/TechpriestEnginseer.xml:221` |
| `dispenseChaff` | consumedActionPoints, consumedMovement, cooldown, requiredActionPoints, requiredUpgrade | beginTargets, model | VA· | 8 | — | `V:Units/AstraMilitarum/MarauderBomber.xml:130` |
| `ammoRunt` | consumedActionPoints, consumedMovement, cooldown, requiredUpgrade | beginTargets, model | VA· | 7 | — | `V:Units/Orks/BigMek.xml:174` |
| `cultistSacrifice` | name, icon, useConditionsForVisiblity | beginTargets, endTargets, model, conditions | VAD | 7 | — | `V:Units/ChaosSpaceMarines/ChaosCultist.xml:136` |
| `endlessCrusade` | consumedActionPoints, consumedMovement, cooldown, name, requiredActionPoints, requiredMovement | beginTargets, conditions, model, modifiers | VA· | 7 | — | `V:Units/SistersOfBattle/Dialogus.xml:131` |
| `crucibleOfMalediction` | name, rank, rankMax, cooldown, consumedActionPoints, consumedMovement, cooldownMax, cooldownMin, +5 | beginTargets, model, modifiers | VAD | 6 | — | `V:Units/Drukhari/Haemonculus.xml:248` |
| `flameBreath` | cooldown, psychicPower, weaponSlotName | model | VAD | 6 | — | `V:Units/AstraMilitarum/WyrdvanePsyker.xml:89` |
| `heavyBombClusters` | consumedActionPoints, cooldown, requiredActionPoints, weaponSlotName | model | VA· | 6 | — | `V:Units/AstraMilitarum/MarauderBomber.xml:153` |
| `huntersFromHyperspace` | consumedActionPoints, cooldown, name, requiredActionPoints, consumedMovement | model, modifiers, endTargets | VA· | 6 | — | `V:Units/Necrons/Deathmark.xml:148` |
| `infernalPower` | consumedActionPoints, consumedMovement, cooldown, name, icon, levelUpPriority, rank, rankMax, +1 | beginTargets, model, conditions | VAD | 6 | — | `V:Units/ChaosSpaceMarines/MasterOfPossession.xml:172` |
| `masterOfMachines` | cooldown, name | beginTargets, model | VA· | 6 | — | `V:Units/AdeptusMechanicus/CyberneticaDatasmith.xml:129` |
| `psychicScream` | name, rank, rankMax, cooldown, icon, cooldownMax, cooldownMin, elite, +1 | beginTargets, model, modifiers | VAD | 6 | — | `V:Units/Tyranids/HiveTyrant.xml:220` |
| `purchaseEnergy` | cooldown, costScalesWithPace, durationInSeconds, interfaceSound, name, requiredUpgrade, icon | modifiers, playerModifiers | VAD | 6 | — | `V:Factions/Tau.xml:478` |
| `auraOfDiscipline` | levelUpPriority, passive, rank, rankMax, name | beginTargets | VA· | 5 | — | `V:Units/AstraMilitarum/LordCommissar.xml:124` |
| `awakenTheMachine` | cooldown, requiredUpgrade | beginTargets, model | VA· | 5 | — | `V:Units/AstraMilitarum/TechpriestEnginseer.xml:189` |
| `canticle` | cooldown, durationInSeconds, interfaceSound, name, rankMax, requiredUpgrade, scaleInfluenceCost | modifiers, unitModifiers | V·· | 5 | — | `V:Factions/AdeptusMechanicus.xml:475` |
| `giftOfContagion` | name, rank, rankMax, cooldown, cooldownMax, cooldownMin, icon, consumedActionPoints, +2 | beginTargets, model | VAD | 5 | — | `V:Units/ChaosSpaceMarines/DaemonPrince.xml:182` |
| `healingSurge` | cooldown, name, levelUpPriority, rank, rankMax, consumedActionPoints, consumedMovement, requiredActionPoints | beginTargets, conditions, model | VAD | 5 | — | `V:Units/ChaosSpaceMarines/ChaosRhino.xml:107` |
| `litanyOfTheElectromancer` | cooldown, durationInSeconds, name, rankMax, requiredUpgrade, scaleInfluenceCost, interfaceSound | beginTargets, modifiers, model | VA· | 5 | — | `V:Factions/AdeptusMechanicus.xml:437` |
| `seismicAssault` | cooldown, weaponSlotName, requiredUpgrade | model | VA· | 5 | — | `V:Units/Necrons/TesseractVault.xml:156` |
| `skyOfFallingStars` | cooldown, weaponSlotName | model | VA· | 5 | — | `V:Units/Necrons/TesseractVault.xml:149` |
| `transdimensionalThunderbolt` | cooldown, weaponSlotName | model | VA· | 5 | — | `V:Units/Necrons/TesseractVault.xml:141` |
| `activate` | charges, requiredUpgrade | model | VA· | 4 | — | `V:Units/Neutral/Artefacts/AncientExterminatusDevice.xml:30` |
| `activateWebwayGate` | cooldown, name | beginTargets, model, modifiers | VA· | 4 | — | `V:Factions/Drukhari.xml:333` |
| `clusterMines` | consumedMovement, cooldown, icon, requiredUpgrade | beginTargets, model | VA· | 4 | — | `V:Units/SpaceMarines/ScoutBiker.xml:185` |
| `deployShieldedMissileDrone` | consumedActionPoints, consumedMovement, cooldown, name, requiredActionPoints, unitType | beginTargets, model, modifiers | VA· | 4 | — | `V:Units/Tau/RVarnaBattlesuit.xml:221` |
| `enfeeble` | cooldown, psychicPower, name | beginTargets, model | VA· | 4 | — | `V:Units/AstraMilitarum/WyrdvanePsyker.xml:98` |
| `meksTools` | cooldown | beginTargets, model | VA· | 4 | — | `V:Units/Orks/BigMek.xml:143` |
| `moltenBeam` | cooldown, psychicPower, weaponSlotName, rank, rankMax, levelUpPriority | model, modifiers | VAD | 4 | — | `V:Units/AstraMilitarum/PrimarisPsyker.xml:112` |
| `novaBoost` | consumedActionPoints, consumedMovement, cooldown, name, requiredUpgrade | beginTargets, model, sharedCooldowns | VA· | 4 | — | `V:Units/Tau/RVarnaBattlesuit.xml:126` |
| `novaFire` | consumedActionPoints, consumedMovement, cooldown, name, requiredUpgrade | beginTargets, model, sharedCooldowns | VA· | 4 | — | `V:Units/Tau/RVarnaBattlesuit.xml:155` |
| `novaShield` | consumedActionPoints, consumedMovement, cooldown, name, requiredUpgrade | beginTargets, model, sharedCooldowns | VA· | 4 | — | `V:Units/Tau/RVarnaBattlesuit.xml:97` |
| `objurationMechanicum` | rank, rankMax, cooldown, levelUpPriority, icon, name, cooldownMax, cooldownMin | beginTargets, model | VAD | 4 | — | `V:Units/SpaceMarines/Librarian.xml:145` |
| `paroxysm` | cooldown, name, psychicPower, requiredUpgrade, consumedActionPoints, consumedMovement, requiredActionPoints | beginTargets, model | VA· | 4 | — | `V:Units/Tyranids/Doom.xml:185` |
| `reprogramKastelanRobot` | cooldown, name | beginTargets, model, modifiers | VA· | 4 | — | `V:Units/AdeptusMechanicus/CyberneticaDatasmith.xml:162` |
| `scarabHive` | cooldown, icon, name, requiredUpgrade | beginTargets, model, modifiers | VA· | 4 | — | `V:Units/Necrons/CanoptekSpyder.xml:194` |
| `sporeMine` | cooldown, icon, name, consumedActionPoints, consumedMovement, requiredActionPoints | beginTargets, model, sharedCooldowns | VA· | 4 | — | `V:Units/Tyranids/Biovore.xml:86` |
| `theHorror` | cooldown, name, psychicPower | beginTargets, model | VA· | 4 | — | `V:Units/Tyranids/Doom.xml:151` |
| `vectorDancer` | consumedActionPoints, consumedMovement, cooldown, name, requiredActionPoints | beginTargets, model | VA· | 4 | — | `V:Units/Eldar/CrimsonHunter.xml:118` |
| `webwayRedoubt` | cooldown, costScalesWithCities, name, requiredUpgrade | beginTargets, modifiers | VA· | 4 | — | `V:Factions/Drukhari.xml:374` |
| `asuryaniArrivals` | cooldown, durationInSeconds, interfaceSound, name | actorModifiers, modifiers, sharedCooldowns | VA· | 3 | — | `V:Cities/Eldar.xml:4` |
| `boonOfMutation` | cooldownMax, cooldownMin, name, rank, rankMax, consumedActionPoints, consumedMovement, requiredActionPoints, +1 | beginTargets, model | VAD | 3 | — | `V:Units/ChaosSpaceMarines/DaemonPrince.xml:150` |
| `canticlesOfWrath` | consumedActionPoints, consumedMovement, cooldown, rank, rankMax, requiredActionPoints, name | beginTargets, model | VA· | 3 | — | `V:Units/SpaceMarines/Chaplain.xml:132` |
| `command` | consumedActionPoints, consumedMovement, cooldown, name, rank, rankMax, requiredActionPoints | beginTargets, model | VA· | 3 | — | `V:Units/Eldar/Autarch.xml:196` |
| `constructGaussPylon` | cooldown, icon, requiredUpgrade | beginTargets, model, modifiers | VA· | 3 | — | `V:Units/Necrons/Headquarters.xml:61` |
| `constructNoctilithCrown` | cooldown, icon, requiredUpgrade | beginTargets, model, modifiers | VAD | 3 | — | `V:Units/ChaosSpaceMarines/ChaosCultist.xml:177` |
| `convertWildlife` | cooldown, name, icon | beginTargets, model | VAD | 3 | — | `V:Factions/Tau.xml:286` |
| `cyborkImplants` | cooldown, levelUpPriority, name, rank, rankMax, consumedActionPoints, consumedMovement, requiredActionPoints | beginTargets, model | VA· | 3 | — | `V:Units/Orks/Painboy.xml:161` |
| `cycleWeaponOnUse` | enabled, visible, weaponSlotNames | — | VAD | 3 | — | `V:Units/ChaosSpaceMarines/Obliterator.xml:112` |
| `electroShocked` | consumedActionPoints, consumedMovement, cooldownMax, cooldownMin, name, rank, rankMax, requiredActionPoints, +1 | beginTargets, model | VAD | 3 | — | `V:Units/AdeptusMechanicus/TechPriestManipulus.xml:194` |
| `fabricatorClawArray` | cooldown, name | beginTargets, model | VA· | 3 | — | `V:Units/Necrons/CanoptekSpyder.xml:232` |
| `galvanicField` | name, rank, rankMax, cooldown, levelUpPriority, consumedActionPoints, consumedMovement, cooldownMax, +3 | beginTargets, model | VA· | 3 | — | `V:Units/AdeptusMechanicus/TechPriestManipulus.xml:164` |
| `incursion` | cooldown, elite, levelUpPriority, name, rank, rankMax, icon | beginTargets, model, modifiers | VAD | 3 | — | `V:Units/ChaosSpaceMarines/MasterOfPossession.xml:228` |
| `livingIncubator` | name, rank, rankMax, cooldown, consumedActionPoints, consumedMovement, cooldownMax, cooldownMin, +1 | beginTargets, model, modifiers | VA· | 3 | — | `V:Units/Tyranids/Tervigon.xml:171` |
| `markOfKhorne` | cooldown, name, icon, requiredUpgrade | beginTargets, model | VAD | 3 | Выбор знака бога у Chaos Space Marines [ОБРАЗЕЦ] | `V:Factions/ChaosSpaceMarines.xml:325` |
| `markOfNurgle` | cooldown, name, icon, requiredUpgrade | beginTargets, model | VAD | 3 | Выбор знака бога [ОБРАЗЕЦ] | `V:Factions/ChaosSpaceMarines.xml:291` |
| `markOfSlaanesh` | cooldown, name, icon, requiredUpgrade | beginTargets, model | VAD | 3 | Выбор знака бога [ОБРАЗЕЦ] | `V:Factions/ChaosSpaceMarines.xml:360` |
| `markOfTzeentch` | cooldown, name, icon, requiredUpgrade | beginTargets, model | VAD | 3 | Выбор знака бога [ОБРАЗЕЦ] | `V:Factions/ChaosSpaceMarines.xml:394` |
| `masterOfMechanisms` | cooldown, name, rank, rankMax | beginTargets, model | VAD | 3 | — | `V:Units/ChaosSpaceMarines/Warpsmith.xml:130` |
| `mechatendrils` | cooldown, icon, name, rank, rankMax, weaponSlotName | model, modifiers | VAD | 3 | — | `V:Units/ChaosSpaceMarines/Warpsmith.xml:189` |
| `narthecium` | cooldown, name | beginTargets, model | VA· | 3 | — | `V:Units/SpaceMarines/Apothecary.xml:106` |
| `noEscape` | consumedActionPoints, consumedMovement, cooldown, name, rank, rankMax, requiredActionPoints | beginTargets, model, modifiers | VA· | 3 | — | `V:Units/Drukhari/Succubus.xml:202` |
| `orbitalScan` | cooldown, requiredUpgrade | beginTargets, model, modifiers | VA· | 3 | — | `V:Factions/SpaceMarines.xml:373` |
| `powerSurge` | cooldown, name, icon, requiredUpgrade | beginTargets, model, modifiers | VA· | 3 | — | `V:Factions/AdeptusMechanicus.xml:399` |
| `prophetOfTheWaaagh` | consumedActionPoints, consumedMovement, cooldown, elite, levelUpPriority, name, rank, rankMax, +2 | beginTargets, model | VAD | 3 | — | `V:Units/Orks/Warboss.xml:199` |
| `purchaseOre` | cooldown, costScalesWithPace, durationInSeconds, interfaceSound, name, requiredUpgrade | modifiers, playerModifiers | VA· | 3 | — | `V:Factions/Tau.xml:399` |
| `sacrifice` | cooldown, name, rank, rankMax | beginTargets, model | VAD | 3 | — | `V:Units/ChaosSpaceMarines/MasterOfPossession.xml:128` |
| `scourgeOfTheBrood` | consumedActionPoints, consumedMovement, cooldown, name, rank, rankMax, requiredActionPoints, elite, +1 | beginTargets, model | VA· | 3 | — | `V:Units/Tyranids/TyranidPrime.xml:135` |
| `shatterDefences` | cooldownMax, cooldownMin, name, rank, rankMax | beginTargets, model | VAD | 3 | — | `V:Units/ChaosSpaceMarines/Warpsmith.xml:164` |
| `solaceInAnguish` | consumedActionPoints, consumedMovement, cooldown, name, requiredActionPoints | beginTargets, conditions, model, modifiers | VA· | 3 | — | `V:Units/SistersOfBattle/SisterRepentia.xml:112` |
| `spaceSlip` | consumedActionPoints, consumedMovement, cooldown, requiredActionPoints | beginTargets, model | VA· | 3 | — | `V:Units/Neutral/Psychneuein.xml:66` |
| `warpIn` | — | model | VAD | 3 | — | `V:Units/Neutral/LordOfSkulls.xml:132` |
| `warpOut` | — | model | VAD | 3 | — | `V:Units/Neutral/LordOfSkulls.xml:137` |
| `whirlingDeath` | consumedActionPoints, consumedMovement, cooldown, levelUpPriority, name, rank, rankMax, requiredActionPoints, +2 | beginTargets, model, modifiers | VAD | 3 | — | `V:Units/Drukhari/Succubus.xml:256` |
| `archonsInspection` | cooldown, icon, interfaceSound, name, requiredUpgrade | beginTargets, modifiers | VA· | 2 | — | `V:Factions/Drukhari.xml:463` |
| `beaconOfFaith` | consumedActionPoints, consumedMovement, cooldown, name, rank, rankMax, requiredActionPoints | beginTargets, model | VA· | 2 | — | `V:Units/SistersOfBattle/SaintCelestine.xml:188` |
| `bloodyCrusade` | levelUpPriority, name, passive, rank, rankMax | beginTargets | VA· | 2 | — | `V:Units/Necrons/DestroyerLord.xml:194` |
| `bolsterDefences` | cooldown, requiredUpgrade | beginTargets, model | VA· | 2 | — | `V:Units/SpaceMarines/ThunderfireCannon.xml:164` |
| `breakComposure` | levelUpPriority, name, rank, rankMax, consumedActionPoints, consumedMovement, cooldown, passive, +1 | beginTargets, model | VA· | 2 | — | `V:Units/Tau/CadreFireblade.xml:281` |
| `bringItDown` | consumedActionPoints, consumedMovement, cooldown, levelUpPriority, rank, rankMax, requiredActionPoints, shoutString | beginTargets, model | VA· | 2 | — | `V:Units/AstraMilitarum/LordCommissar.xml:141` |
| `burnaBomb` | consumedActionPoints, cooldown, requiredActionPoints, weaponSlotName | model | VA· | 2 | — | `V:Units/Orks/BurnaBommer.xml:131` |
| `calmOfTides` | cooldown, levelUpPriority, name, rank, rankMax | beginTargets, model | VA· | 2 | — | `V:Units/Tau/Ethereal.xml:297` |
| `catalyst` | cooldown, name, rank, rankMax, icon | beginTargets, model | V·D | 2 | — | `V:Units/Tyranids/Tervigon.xml:214` |
| `chronometron` | cooldown, levelUpPriority, name, rank, rankMax | beginTargets, model | VA· | 2 | — | `V:Units/Necrons/Cryptek.xml:187` |
| `constructFeature` | feature | — | VA· | 2 | — | `V:Buildings/Orks/Construction.xml:57` |
| `constructTidewallGunrig` | cooldown, icon, requiredUpgrade | beginTargets, model, modifiers | VA· | 2 | — | `V:Units/Tau/BuilderDrone.xml:136` |
| `constructVoidShieldGenerator` | cooldown, icon, requiredUpgrade | beginTargets, model, modifiers | VA· | 2 | — | `V:Units/AstraMilitarum/TechpriestEnginseer.xml:261` |
| `consumeTile` | costScalesWithPace, icon, name | beginTargets, model, modifiers | VA· | 2 | — | `V:Units/Tyranids/Malanthrope.xml:119` |
| `daJump` | cooldownMax, cooldownMin, elite, levelUpPriority, name, radius, rank, rankMax | model | VA· | 2 | Дальний телепорт [ОБРАЗЕЦ: `V:Units/Orks/Weirdboy.xml`] | `V:Units/Orks/Weirdboy.xml:183` |
| `defensiveProtocols` | consumedActionPoints, consumedMovement, cooldown, levelUpPriority, name, rank, rankMax, requiredActionPoints | beginTargets, model | VA· | 2 | — | `V:Units/Necrons/Lord.xml:185` |
| `deployAquilaMacroCannon` | cooldown, icon, name, requiredUpgrade, unit | beginTargets, model, modifiers | VA· | 2 | — | `V:Factions/SpaceMarines.xml:343` |
| `deployCity` | charges | model | VA· | 2 | — | `V:Factions/SpaceMarines.xml:308` |
| `deployFortress` | cooldown, cooldownScalesWithPace, icon, scaleInfluenceCost, unit | beginTargets, model, modifiers | VA· | 2 | — | `V:Factions/SpaceMarines.xml:313` |
| `deployGravInhibitorDrone` | consumedActionPoints, consumedMovement, cooldown, name, requiredActionPoints, unitType, requiredUpgrade | beginTargets, model, sharedCooldowns, modifiers | VA· | 2 | — | `V:Units/Tau/Pathfinder.xml:258` |
| `deployInterceptorDrone` | consumedActionPoints, consumedMovement, cooldown, name, requiredActionPoints, unitType | beginTargets, model | VA· | 2 | — | `V:Units/Tau/SunSharkBomber.xml:118` |
| `deployPulseAcceleratorDrone` | consumedActionPoints, consumedMovement, cooldown, name, requiredActionPoints, unitType, requiredUpgrade | beginTargets, model, sharedCooldowns, modifiers | VA· | 2 | — | `V:Units/Tau/Pathfinder.xml:213` |
| `deployReconDrone` | consumedActionPoints, consumedMovement, cooldown, name, requiredActionPoints, unitType, requiredUpgrade | beginTargets, model, sharedCooldowns, modifiers | VA· | 2 | — | `V:Units/Tau/Pathfinder.xml:168` |
| `deployStealthDrone` | consumedActionPoints, consumedMovement, cooldown, name, requiredActionPoints, unitType | beginTargets, model, modifiers | VA· | 2 | — | `V:Units/Tau/GhostkeelBattlesuit.xml:165` |
| `destructionProtocols` | levelUpPriority, name, passive, rank, rankMax | beginTargets | VA· | 2 | — | `V:Units/Necrons/DestroyerLord.xml:215` |
| `destructorRenewer` | cooldown, name, rank, rankMax | beginTargets, model, modifiers | VA· | 2 | — | `V:Units/Eldar/Spiritseer.xml:125` |
| `divineGuidance` | consumedActionPoints, consumedMovement, cooldown, name, requiredActionPoints | beginTargets, conditions, model, modifiers | V·· | 2 | — | `V:Units/SistersOfBattle/Dominion.xml:138` |
| `doksTools` | cooldown, levelUpPriority, name, rank, rankMax | beginTargets, model | VA· | 2 | — | `V:Units/Orks/Painboy.xml:108` |
| `dominate` | consumedActionPoints, cooldown, name, requiredActionPoints, requiredUpgrade | beginTargets, model | VA· | 2 | — | `V:Units/Eldar/HemlockWraithfighter.xml:182` |
| `doom` | cooldown, name, rank, rankMax | beginTargets, model | VA· | 2 | — | `V:Units/Eldar/FarseerSkyrunner.xml:215` |
| `eldritchStorm` | cooldown, elite, levelUpPriority, psychicPower, rank, rankMax, weaponSlotName | model | VA· | 2 | — | `V:Units/Eldar/FarseerSkyrunner.xml:278` |
| `emboldenHorrify` | cooldown, name, rank, rankMax | beginTargets, model | VA· | 2 | — | `V:Units/Eldar/Spiritseer.xml:216` |
| `enrichedRounds` | consumedActionPoints, consumedMovement, cooldown, elite, levelUpPriority, name, rank, rankMax, +1 | beginTargets, model | VA· | 2 | — | `V:Units/AdeptusMechanicus/SkitariiMarshal.xml:178` |
| `enslavement` | cooldown | beginTargets, model | VA· | 2 | — | `V:Units/Neutral/Enslaver.xml:82` |
| `exaltedStrike` | cooldown, elite, levelUpPriority, name, rank, rankMax, weaponSlotName | beginTargets, model, modifiers | VA· | 2 | — | `V:Units/ChaosSpaceMarines/ChaosLord.xml:205` |
| `experimentalProcedure` | cooldown, elite, levelUpPriority, name, rank, rankMax | beginTargets, model | VA· | 2 | — | `V:Units/Orks/Painboy.xml:194` |
| `exploitWeaknesses` | consumedActionPoints, consumedMovement, cooldown, elite, name, rank, rankMax, requiredActionPoints | beginTargets, model | VA· | 2 | — | `V:Units/Tyranids/TyranidPrime.xml:202` |
| `extraBitz` | name, rank, rankMax, cooldown, passive | beginTargets, model | VA· | 2 | — | `V:Units/Orks/Painboy.xml:141` |
| `fadeAway` | consumedMovement, cooldown, name, requiredActionPoints, requiredMovement | model, modifiers | VA· | 2 | — | `V:Units/Drukhari/Mandrake.xml:171` |
| `forTheGreaterGood` | cooldown, name, requiredUpgrade | beginTargets, model, modifiers | VA· | 2 | — | `V:Factions/Tau.xml:317` |
| `frazzle` | cooldown, levelUpPriority, name, psychicPower, rank, rankMax, weaponSlotName | model, modifiers | VA· | 2 | — | `V:Units/Orks/Weirdboy.xml:110` |
| `fullThrottle` | consumedActionPoints, consumedMovement, cooldown, rank, rankMax, requiredActionPoints, shoutString | beginTargets, model | VA· | 2 | — | `V:Units/AstraMilitarum/TankCommander.xml:128` |
| `gateOfInfinity` | cooldown, name, psychicPower | model, modifiers | VA· | 2 | — | `V:Units/Eldar/Warlock.xml:118` |
| `grabbinKlaw` | cooldown, requiredUpgrade | beginTargets, model | VA· | 2 | — | `V:Units/Orks/Battlewagon.xml:118` |
| `graspingTail` | cooldown, name | beginTargets, model | VA· | 2 | — | `V:Units/Tyranids/Malanthrope.xml:173` |
| `gravityWaveProjector` | cooldown, name | beginTargets, model | VA· | 2 | — | `V:Units/Tau/GravInhibitorDrone.xml:68` |
| `gunnersKillOnSight` | consumedActionPoints, consumedMovement, cooldown, levelUpPriority, rank, rankMax, requiredActionPoints, shoutString | beginTargets, model | VA· | 2 | — | `V:Units/AstraMilitarum/TankCommander.xml:163` |
| `hallucination` | cooldown, elite, levelUpPriority, name, rank, rankMax | beginTargets, model | VA· | 2 | — | `V:Units/Eldar/Spiritseer.xml:258` |
| `hammerhand` | consumedActionPoints, consumedMovement, cooldown, name, psychicPower, requiredActionPoints | beginTargets, model | VA· | 2 | — | `V:Units/Eldar/Warlock.xml:133` |
| `healingTears` | consumedActionPoints, consumedMovement, cooldown, name, rank, rankMax, requiredActionPoints | beginTargets, model | VA· | 2 | — | `V:Units/SistersOfBattle/SaintCelestine.xml:220` |
| `hiveCommander` | consumedActionPoints, consumedMovement, cooldown, elite, name, rank, rankMax, requiredActionPoints | beginTargets, model | VA· | 2 | — | `V:Units/Tyranids/HiveTyrant.xml:322` |
| `holophotonCountermeasures` | consumedActionPoints, consumedMovement, cooldown, name, requiredActionPoints | beginTargets, model | VA· | 2 | — | `V:Units/Tau/GhostkeelBattlesuit.xml:134` |
| `ichorBlood` | consumedActionPoints, consumedMovement, cooldown, name, rank, rankMax, requiredActionPoints | beginTargets, model | VA· | 2 | — | `V:Units/ChaosSpaceMarines/ChaosLord.xml:138` |
| `iconOfDespair` | cooldown, name, requiredUpgrade | beginTargets, model | VA· | 2 | — | `V:Factions/ChaosSpaceMarines.xml:491` |
| `iconOfExcess` | cooldown, name, requiredUpgrade | beginTargets, model | VA· | 2 | — | `V:Factions/ChaosSpaceMarines.xml:520` |
| `iconOfFlame` | cooldown, name, requiredUpgrade | beginTargets, model | VA· | 2 | — | `V:Factions/ChaosSpaceMarines.xml:549` |
| `iconOfVengeance` | cooldown, name, requiredUpgrade | beginTargets, model | VA· | 2 | — | `V:Factions/ChaosSpaceMarines.xml:428` |
| `iconOfWrath` | cooldown, name, requiredUpgrade | beginTargets, model | VA· | 2 | — | `V:Factions/ChaosSpaceMarines.xml:462` |
| `infernalFusillade` | consumedActionPoints, consumedMovement, cooldown, name, requiredActionPoints | beginTargets, model | VA· | 2 | — | `V:Units/ChaosSpaceMarines/RubricMarine.xml:91` |
| `ironWill` | beginOnDisappear, cooldown, elite, levelUpPriority, passive, rank, rankMax | beginTargets, model | VA· | 2 | — | `V:Units/AstraMilitarum/LordCommissar.xml:231` |
| `jetCharge` | cooldown, name, rank, rankMax | beginTargets, model, modifiers | VA· | 2 | — | `V:Units/Necrons/DestroyerLord.xml:158` |
| `kauyon` | consumedActionPoints, consumedMovement, cooldown, levelUpPriority, name, rank, rankMax, requiredActionPoints | beginTargets, model, modifiers, sharedCooldowns | VA· | 2 | — | `V:Units/Tau/Commander.xml:278` |
| `khainesMight` | cooldown, name, rank, rankMax, consumedActionPoints, consumedMovement, passive, requiredActionPoints | beginTargets, model | VA· | 2 | — | `V:Units/Eldar/Autarch.xml:168` |
| `leadTheRighteous` | consumedActionPoints, consumedMovement, cooldown, name, rank, rankMax, requiredActionPoints | beginTargets, model | VA· | 2 | — | `V:Units/SistersOfBattle/Canoness.xml:202` |
| `levitate` | cooldownMax, cooldownMin, rank, rankMax | model, modifiers | VA· | 2 | — | `V:Units/SpaceMarines/Librarian.xml:227` |
| `lifeLeech` | cooldown, levelUpPriority, psychicPower, rank, rankMax, weaponSlotName | model, modifiers | VA· | 2 | — | `V:Units/AstraMilitarum/PrimarisPsyker.xml:132` |
| `linkedFire` | cooldown, name | beginTargets, model | VA· | 2 | — | `V:Units/Eldar/FirePrism.xml:128` |
| `massIncubation` | cooldown, elite, name, rank, rankMax, consumedActionPoints, consumedMovement, levelUpPriority | beginTargets, model | VA· | 2 | — | `V:Units/Tyranids/Tervigon.xml:278` |
| `mindControl` | passive | beginTargets | VA· | 2 | — | `V:Units/Neutral/Enslaver.xml:65` |
| `mindWar` | cooldown, name, rank, rankMax | beginTargets, model | VA· | 2 | — | `V:Units/Eldar/FarseerSkyrunner.xml:184` |
| `mindshackleScarabs` | cooldown, name, rank, rankMax | beginTargets, model | VA· | 2 | — | `V:Units/Necrons/Cryptek.xml:217` |
| `miraculousIntervention` | beginOnDisappear, cooldown, name, passive | beginTargets, model, modifiers | VA· | 2 | — | `V:Units/SistersOfBattle/SaintCelestine.xml:148` |
| `misfortune` | cooldown, psychicPower, requiredUpgrade | beginTargets, model | VA· | 2 | — | `V:Units/AstraMilitarum/WyrdvanePsyker.xml:126` |
| `montka` | consumedActionPoints, consumedMovement, cooldown, levelUpPriority, name, rank, rankMax, requiredActionPoints | beginTargets, model, modifiers, sharedCooldowns | VA· | 2 | — | `V:Units/Tau/Commander.xml:217` |
| `novaElectromagneticShockwave` | consumedActionPoints, consumedMovement, cooldown, name | beginTargets, model, sharedCooldowns | VA· | 2 | — | `V:Units/Tau/RVarnaBattlesuit.xml:184` |
| `orationOfRestoration` | cooldown, elite, levelUpPriority, rank, rankMax | beginTargets, model | VA· | 2 | — | `V:Units/SpaceMarines/Chaplain.xml:193` |
| `orbitalBombardment` | cooldown, requiredUpgrade | beginTargets, model, modifiers | VA· | 2 | — | `V:Factions/SpaceMarines.xml:401` |
| `orbitalStrike` | cooldown, elite, levelUpPriority, rank, rankMax | beginTargets, model | VA· | 2 | — | `V:Units/SpaceMarines/Captain.xml:192` |
| `powerStrike` | cooldown, icon, rank, rankMax, weaponSlotName | model, modifiers | VA· | 2 | — | `V:Units/SpaceMarines/Captain.xml:123` |
| `poweredBolas` | consumedActionPoints, consumedMovement, requiredActionPoints, charges, cooldown | beginTargets, model | V·· | 2 | — | `V:Items/ManCatcher.xml:4` |
| `preciseShot` | cooldown, icon, name, rank, rankMax, weaponSlotName | model, modifiers | VA· | 2 | — | `V:Units/Tau/CadreFireblade.xml:318` |
| `projectShield` | cooldown, name | beginTargets, model | VA· | 2 | — | `V:Units/Tau/ShieldDrone.xml:68` |
| `protectJinx` | cooldown, name, rank, rankMax | beginTargets, model | VA· | 2 | — | `V:Units/Eldar/Spiritseer.xml:174` |
| `psychicMaelstrom` | cooldown, psychicPower, weaponSlotName, elite, levelUpPriority, rank, rankMax | model | V·D | 2 | — | `V:Units/AstraMilitarum/PrimarisPsyker.xml:176` |
| `pulseAccelerator` | cooldown, name | beginTargets, model | VA· | 2 | — | `V:Units/Tau/PulseAcceleratorDrone.xml:68` |
| `purchaseFood` | cooldown, costScalesWithPace, durationInSeconds, interfaceSound, name, requiredUpgrade | modifiers, playerModifiers | VA· | 2 | — | `V:Factions/Tau.xml:420` |
| `purchasePopulation` | cooldown, costScalesWithPace, name, requiredUpgrade | beginTargets, model, modifiers | VA· | 2 | — | `V:Factions/Tau.xml:441` |
| `purchaseResearch` | cooldown, costScalesWithPace, durationInSeconds, interfaceSound, name, requiredUpgrade | modifiers, playerModifiers | VA· | 2 | — | `V:Factions/Tau.xml:378` |
| `rapaciousHunger` | consumedActionPoints, consumedMovement, cooldown, name, requiredActionPoints | beginTargets, model | VA· | 2 | — | `V:Units/Tyranids/Haruspex.xml:127` |
| `reaper` | consumedActionPoints, consumedMovement, cooldown, elite, levelUpPriority, name, rank, rankMax, +1 | beginTargets, model | VA· | 2 | — | `V:Units/Necrons/DestroyerLord.xml:236` |
| `repair` | cooldown | beginTargets, model | VA· | 2 | — | `V:Units/Tau/BuilderDrone.xml:104` |
| `resurrectionOrb` | cooldown, levelUpPriority, name, rank, rankMax | beginTargets, model | VA· | 2 | — | `V:Units/Necrons/Cryptek.xml:156` |
| `returnToTheShadows` | consumedActionPoints, consumedMovement, cooldown, requiredActionPoints | beginTargets, model | VA· | 2 | — | `V:Units/Neutral/NeophyteHybrid.xml:82` |
| `righteousJudgement` | cooldown, elite, levelUpPriority, name, rank, rankMax | beginTargets, model | VA· | 2 | — | `V:Units/SistersOfBattle/Canoness.xml:290` |
| `rinyon` | consumedActionPoints, consumedMovement, levelUpPriority, name, rank, rankMax, requiredActionPoints, cooldown, +2 | beginTargets, model, modifiers, sharedCooldowns | VA· | 2 | — | `V:Units/Tau/Commander.xml:339` |
| `riteOfBlood` | cooldown, durationInSeconds, interfaceSound, name, requiredUpgrade | actorModifiers, modifiers | V·D | 2 | — | `V:Cities/ChaosSpaceMarines.xml:44` |
| `riteOfChange` | cooldown, durationInSeconds, interfaceSound, name, requiredUpgrade | actorModifiers, modifiers | V·D | 2 | — | `V:Cities/ChaosSpaceMarines.xml:4` |
| `riteOfPestilence` | cooldown, durationInSeconds, interfaceSound, name, requiredUpgrade, icon | actorModifiers, modifiers | V·D | 2 | — | `V:Cities/ChaosSpaceMarines.xml:24` |
| `riteOfUnholyPleasure` | cooldown, durationInSeconds, interfaceSound, name, requiredUpgrade | actorModifiers, modifiers | V·D | 2 | — | `V:Cities/ChaosSpaceMarines.xml:64` |
| `ritesOfWar` | levelUpPriority, rank, rankMax, consumedActionPoints, consumedMovement, cooldown, passive, requiredActionPoints | beginTargets, model | VA· | 2 | — | `V:Units/SpaceMarines/Chaplain.xml:100` |
| `rollOverThem` | cooldown, levelUpPriority, rank, rankMax, shoutString, weaponSlotName | model, modifiers | VA· | 2 | — | `V:Units/AstraMilitarum/TankCommander.xml:197` |
| `royalGuard` | cooldown, elite, levelUpPriority, name, rank, rankMax | beginTargets, model | VA· | 2 | — | `V:Units/Necrons/Lord.xml:242` |
| `sacredHealing` | cooldown, name | beginTargets, model | VA· | 2 | — | `V:Units/SistersOfBattle/Hospitaller.xml:169` |
| `sciersGaze` | cooldown, cooldownMax, cooldownMin, psychicPower, rank, rankMax | beginTargets, model | VA· | 2 | — | `V:Units/AstraMilitarum/PrimarisPsyker.xml:151` |
| `scryerskull` | cooldownMax, cooldownMin, name, rank, rankMax | beginTargets, model | VA· | 2 | — | `V:Units/AdeptusMechanicus/TechPriestDominus.xml:130` |
| `serpentShield` | consumedActionPoints, consumedMovement, cooldown, requiredActionPoints, weaponSlotName | model | VA· | 2 | — | `V:Units/Eldar/WaveSerpent.xml:125` |
| `shockwave` | cooldown, levelUpPriority, rank, rankMax | beginTargets, model, modifiers | VA· | 2 | — | `V:Units/SpaceMarines/Librarian.xml:189` |
| `shrouding` | consumedActionPoints, cooldown, name, requiredActionPoints | beginTargets, model | VA· | 2 | — | `V:Units/Eldar/HemlockWraithfighter.xml:154` |
| `singularPurpose` | consumedActionPoints, consumedMovement, cooldown, icon, name, requiredActionPoints | beginTargets, model | VA· | 2 | — | `V:Units/Tyranids/NornEmissary.xml:167` |
| `solarPulse` | cooldown, elite, levelUpPriority, name, rank, rankMax | beginTargets, model | VA· | 2 | — | `V:Units/Necrons/Cryptek.xml:251` |
| `spawnUnits` | cooldown, cooldownRemaining, cooldownScalesWithPace, countMax, icon, unit, visible | — | VA· | 2 | — | `V:Units/Neutral/CatachanDevilLair.xml:35` |
| `splinteredGenius` | consumedActionPoints, consumedMovement, cooldown, elite, name, rank, rankMax, requiredActionPoints, +1 | beginTargets, conditions, model | V·D | 2 | — | `V:Units/Drukhari/Archon.xml:284` |
| `stealthField` | cooldown, name | beginTargets, model | VA· | 2 | — | `V:Units/Tau/StealthDrone.xml:68` |
| `strikeAndShroud` | consumedActionPoints, consumedMovement, cooldownMax, cooldownMin, elite, levelUpPriority, rank, rankMax, +2 | beginTargets, model | VA· | 2 | — | `V:Units/AstraMilitarum/TankCommander.xml:216` |
| `summaryExecution` | consumedActionPoints, consumedMovement, cooldown, requiredActionPoints, rank, rankMax | beginTargets, model | VA· | 2 | — | `V:Units/AstraMilitarum/LordCommissar.xml:179` |
| `taleOfTheFaithful` | consumedActionPoints, consumedMovement, cooldown, name, requiredActionPoints | beginTargets, model | VA· | 2 | — | `V:Units/SistersOfBattle/Imagifier.xml:153` |
| `taleOfTheStoic` | consumedActionPoints, consumedMovement, cooldown, name, requiredActionPoints | beginTargets, model | VA· | 2 | — | `V:Units/SistersOfBattle/Imagifier.xml:120` |
| `taleOfTheWarrior` | consumedActionPoints, consumedMovement, cooldown, name, requiredActionPoints | beginTargets, model | VA· | 2 | — | `V:Units/SistersOfBattle/Imagifier.xml:87` |
| `techAdept` | cooldown, name, rank, rankMax | beginTargets, model | VA· | 2 | — | `V:Units/AdeptusMechanicus/TechPriestManipulus.xml:129` |
| `telekineDome` | cooldown, elite, levelUpPriority, rank, rankMax | beginTargets, model | VA· | 2 | — | `V:Units/SpaceMarines/Librarian.xml:244` |
| `theBoundCoalescent` | icon, name, requiredUpgrade | beginTargets, endTargets, model | VA· | 2 | — | `V:Units/Necrons/TranscendentCtan.xml:204` |
| `theEmperorsVengeance` | consumedActionPoints, consumedMovement, cooldown, elite, levelUpPriority, name, rank, rankMax, +1 | beginTargets, model | VA· | 2 | — | `V:Units/SistersOfBattle/SaintCelestine.xml:272` |
| `thePassion` | consumedActionPoints, consumedMovement, cooldown, name, requiredActionPoints | beginTargets, conditions, model, modifiers | VA· | 2 | — | `V:Units/SistersOfBattle/Canoness.xml:147` |
| `vectoredAfterburners` | consumedActionPoints, consumedMovement, cooldown | beginTargets, model | VA· | 2 | — | `V:Units/SpaceMarines/StormtalonGunship.xml:100` |
| `virtueOfIntolerance` | consumedActionPoints, consumedMovement, cooldown, name, requiredActionPoints | beginTargets, conditions, model, modifiers | VA· | 2 | — | `V:Units/SistersOfBattle/CelestianInsidiant.xml:115` |
| `voidStrike` | cooldown, name, rank, rankMax, weaponSlotName | model, modifiers | VA· | 2 | — | `V:Units/Necrons/Lord.xml:169` |
| `warShout` | consumedActionPoints, consumedMovement, cooldown, name, requiredActionPoints, requiredUpgrade | beginTargets, model, modifiers | VA· | 2 | — | `V:Units/Eldar/HowlingBanshee.xml:128` |
| `warpJumpGenerator` | consumedActionPoints, consumedMovement, cooldown, name, range, requiredActionPoints, requiredMovement | endTargets, model | VA· | 2 | Фильтр цели не сработал [ТЕСТ] | `V:Units/Eldar/WarpSpider.xml:96` |
| `warpath` | cooldown, name, consumedActionPoints, levelUpPriority, rank, rankMax | beginTargets, model | VA· | 2 | — | `V:Units/Orks/Weirdboy.xml:130` |
| `webwayArtillery` | cooldown, durationInSeconds, interfaceSound, name, requiredUpgrade | beginTargets, modifiers | VA· | 2 | — | `V:Factions/Drukhari.xml:604` |
| `aggressionOverride` | consumedActionPoints, consumedMovement, cooldown, name, rank, rankMax, requiredActionPoints | beginTargets, model | V·· | 1 | — | `V:Units/AdeptusMechanicus/SkitariiMarshal.xml:123` |
| `agile` | consumedActionPoints, consumedMovement, cooldown, name, requiredActionPoints | beginTargets, model | V·· | 1 | — | `V:Units/SistersOfBattle/LightningFighter.xml:77` |
| `ancientEvil` | consumedActionPoints, consumedMovement, cooldown, name, rank, rankMax, requiredActionPoints | beginTargets, model | V·· | 1 | — | `V:Units/Drukhari/Archon.xml:218` |
| `attackSquig` | levelUpPriority, rank, rankMax, weaponSlotName | modifiers | V·· | 1 | — | `V:Units/Orks/Warboss.xml:138` |
| `bigBoss` | levelUpPriority, name, passive, rank, rankMax | beginTargets | V·· | 1 | — | `V:Units/Orks/Warboss.xml:150` |
| `blightGrenade` | charges, consumedActionPoints, consumedMovement, requiredActionPoints | beginTargets, model | V·· | 1 | — | `V:Items/BlightGrenade.xml:4` |
| `blindGrenade` | charges, consumedActionPoints, consumedMovement, requiredActionPoints | beginTargets, model | V·· | 1 | — | `V:Items/BlindGrenade.xml:4` |
| `bloodDancer` | consumedActionPoints, consumedMovement, cooldown, name, rank, rankMax, requiredActionPoints | beginTargets, model | V·· | 1 | — | `V:Units/Drukhari/Succubus.xml:175` |
| `bustHeads` | consumedActionPoints, consumedMovement, cooldown, name, rank, rankMax, requiredActionPoints | beginTargets, model | V·· | 1 | — | `V:Units/Orks/Warboss.xml:168` |
| `catechismOfRepugnance` | consumedActionPoints, consumedMovement, cooldown, name, rank, rankMax, requiredActionPoints | beginTargets, model | V·· | 1 | — | `V:Units/SistersOfBattle/Dialogus.xml:229` |
| `channelMentalEmissions` | levelUpPriority, name, passive, rank, rankMax | beginTargets | V·· | 1 | — | `V:Units/Orks/Weirdboy.xml:162` |
| `combatStimulant` | charges, consumedActionPoints, consumedMovement, requiredActionPoints | beginTargets, model | V·· | 1 | — | `V:Items/CombatStimulant.xml:4` |
| `controlEdict` | cooldown, name, rank, rankMax | beginTargets, model | V·· | 1 | — | `V:Units/AdeptusMechanicus/SkitariiMarshal.xml:91` |
| `dataBlessedAutosermon` | consumedActionPoints, consumedMovement, cooldown, elite, levelUpPriority, name, rank, rankMax, +1 | beginTargets, model | V·· | 1 | — | `V:Units/AdeptusMechanicus/TechPriestManipulus.xml:230` |
| `deathBeforeDisgrace` | consumedActionPoints, consumedMovement, cooldown, name, rank, rankMax, requiredActionPoints | beginTargets, model | V·· | 1 | — | `V:Units/SistersOfBattle/Canoness.xml:237` |
| `deedsOfGlory` | levelUpPriority, passive, rank, rankMax | beginTargets | V·· | 1 | — | `V:Units/SpaceMarines/Captain.xml:172` |
| `destroyerBlades` | cooldown, visible, weaponSlotName | model | V·· | 1 | — | `V:Units/ChaosSpaceMarines/ChaosRhino.xml:134` |
| `diffusionField` | consumedActionPoints, consumedMovement, cooldown, name, requiredActionPoints | beginTargets, model | V·· | 1 | — | `V:Units/Tyranids/Maleceptor.xml:167` |
| `dimensionalKey` | cooldown | model | V·· | 1 | — | `V:Items/DimensionalKey.xml:4` |
| `dogmaAstrates` | levelUpPriority, passive, rank, rankMax | beginTargets | V·· | 1 | — | `V:Units/SpaceMarines/Chaplain.xml:173` |
| `dynasty` | levelUpPriority, name, passive, rank, rankMax | beginTargets | V·· | 1 | — | `V:Units/Necrons/Lord.xml:221` |
| `faolchusWing` | consumedMovement, cooldown | beginTargets, model | V·· | 1 | — | `V:Items/FaolchusWing.xml:4` |
| `flankSpeed` | consumedActionPoints, consumedMovement, cooldown, name, requiredActionPoints | beginTargets, model | V·· | 1 | — | `V:Units/SistersOfBattle/CerastusKnightLancer.xml:113` |
| `forbiddenKnowledge` | charges, consumedActionPoints, consumedMovement, requiredActionPoints | beginTargets, model | V·· | 1 | — | `V:Items/ForbiddenKnowledge.xml:4` |
| `jokaeroDigitalWeapon` | consumedActionPoints, consumedMovement, cooldown, icon, requiredActionPoints | beginTargets, model | V·· | 1 | — | `V:Items/JokaeroDigitalWeapon.xml:4` |
| `laurelsOfCommand` | consumedActionPoints, consumedMovement, cooldown, icon, requiredActionPoints | beginTargets, model | V·· | 1 | — | `V:Items/LaurelsOfCommand.xml:4` |
| `onslaught` | consumedActionPoints, consumedMovement, cooldown, name, rank, rankMax, requiredActionPoints | beginTargets, model | V·· | 1 | — | `V:Units/Tyranids/HiveTyrant.xml:260` |
| `senseOfStone` | consumedActionPoints, consumedMovement, cooldown, levelUpPriority, name, rank, rankMax, requiredActionPoints | beginTargets, model, sharedCooldowns | V·· | 1 | — | `V:Units/Tau/Ethereal.xml:217` |
| `soulHarvest` | consumedActionPoints, consumedMovement, cooldown, name, rank, rankMax, requiredActionPoints | beginTargets, model | V·· | 1 | — | `V:Units/Drukhari/Archon.xml:251` |
| `stormOfFire` | consumedActionPoints, consumedMovement, cooldown, levelUpPriority, name, rank, rankMax, requiredActionPoints | beginTargets, model, sharedCooldowns | V·· | 1 | — | `V:Units/Tau/Ethereal.xml:257` |
| `stunGrenade` | charges, consumedActionPoints, consumedMovement, icon, requiredActionPoints | beginTargets, model | V·· | 1 | — | `V:Items/StunGrenade.xml:4` |
| `subvertCity` | cooldown, name | beginTargets, model | V·· | 1 | — | `V:Factions/Tau.xml:351` |
| `temporaryShield` | charges, consumedActionPoints, consumedMovement, requiredActionPoints | beginTargets, model | V·· | 1 | — | `V:Items/TemporaryShield.xml:4` |
| `theEmperorsDeliverance` | consumedActionPoints, consumedMovement, cooldown, name, requiredActionPoints | beginTargets, conditions, model, modifiers | V·· | 1 | — | `V:Units/SistersOfBattle/Seraphim.xml:145` |
| `transcendentBliss` | cooldown, durationInSeconds, interfaceSound, name, requiredUpgrade | actorModifiers, modifiers | V·· | 1 | — | `V:Cities/Eldar.xml:33` |
| `uncreatorGauntlet` | consumedActionPoints, consumedMovement, cooldown, icon, requiredActionPoints | beginTargets, model | V·· | 1 | — | `V:Items/UncreatorGauntlet.xml:4` |
| `verseOfHolyPiety` | consumedActionPoints, consumedMovement, cooldown, name, rank, rankMax, requiredActionPoints | beginTargets, model | V·· | 1 | — | `V:Units/SistersOfBattle/Dialogus.xml:175` |
| `warHymn` | consumedActionPoints, consumedMovement, cooldown, elite, levelUpPriority, name, rank, rankMax, +1 | beginTargets, model | V·· | 1 | — | `V:Units/SistersOfBattle/Dialogus.xml:282` |
| `willOfAsuryan` | consumedActionPoints, consumedMovement, cooldown, name, rank, rankMax, requiredActionPoints | beginTargets, model | V·· | 1 | — | `V:Units/Eldar/FarseerSkyrunner.xml:246` |
| `wrathOfMars` | consumedActionPoints, consumedMovement, cooldown, name, rank, rankMax, requiredActionPoints | beginTargets, model | V·· | 1 | — | `V:Units/AdeptusMechanicus/TechPriestDominus.xml:175` |
| `zephyrsGrace` | cooldown, elite, levelUpPriority, name, rank, rankMax | beginTargets, model | V·· | 1 | — | `V:Units/Tau/Ethereal.xml:331` |
