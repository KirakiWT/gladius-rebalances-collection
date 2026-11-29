# Каталог типов действий (`<actions>`)

Колонка «Где»: V — оригинал игры, A — AllInOne, D — Chaos Demons Rework; `·` — нет в этом источнике. Число в скобках у атрибута — сколько раз он встречается. Примеры: `V:`/`A:`/`D:` + путь внутри `World/` соответствующего пакета + номер строки.

Тег — тип действия; его логика (правила цели, перемещения, эффекты) заложена в движок, XML лишь задаёт параметры. Отсюда правило: для нового поведения использовать существующий тип действия с рабочим образцом, а не придумывать тип. Колонка «Блоки» — дочерние теги, встречающиеся внутри.

| Тип | Атрибуты | Блоки | Где | Всего | Назначение | Пример |
|---|---|---|---|---:|---|---|
| `die` | — | model | VAD | 723 | Служебное действие: анимация и звук гибели (`<model><action/>`) | `V:Units/Tau/Ethereal.xml:61` |
| `attack` | — | model | VAD | 714 | Служебное действие: анимации и звук атаки | `V:Units/Tau/Ethereal.xml:53` |
| `move` | — | model | VAD | 670 | Служебное действие: анимация и звук движения | `V:Units/Tau/Ethereal.xml:72` |
| `produceUnit` | unit(664), requiredUpgrade(506), visible(2), enabled(2) | — | VAD | 664 | Производство юнита `unit` в здании; `requiredUpgrade` — необходимая технология | `V:Buildings/Tau/Infantry.xml:36` |
| `genericUnitAbility` | name(496), icon(277), cooldown(266), consumedActionPoints(255), consumedMovement(255), passive(242), useConditionsForVisiblity(177), rank(89), +14 | beginTargets, model, modifiers, conditions, perTurnProcessUseConditions, endTargets | VAD | 513 | Универсальная способность; `passive="1"` — пассивная; цели и эффекты в `beginTargets` (образец Zoanthrope/SynapseCreature) | `V:Units/Tau/Commander.xml:400` |
| `idle` | — | model | VAD | 485 | Служебное действие: анимация покоя | `V:Units/Tau/GhostkeelBattlesuit.xml:77` |
| `constructBuilding` | building(306), requiredUpgrade(157) | — | VAD | 306 | Постройка здания `building`; `requiredUpgrade` — необходимая технология | `V:Buildings/Tau/Construction.xml:57` |
| `throwGrenade` | weaponSlotName(242), cooldown(242), requiredUpgrade(237), consumedActionPoints(4), requiredActionPoints(4) | model | VAD | 242 | Бросок гранаты из слота `weaponSlotName` | `V:Units/Tau/FireWarriorBreacher.xml:88` |
| `hammerOfWrath` | consumedActionPoints(156), consumedMovement(156), cooldown(156), requiredUpgrade(146), requiredActionPoints(39), name(35), icon(33), useConditionsForVisiblity(33), +2 | model, beginTargets, conditions, sharedCooldowns | VAD | 156 | Универсальная способность с расходом очков и перезарядкой; тип используется у героев как «обычная кнопка» | `V:Units/Tau/GhostkeelBattlesuit.xml:206` |
| `auraOfFear` | passive(138), enabled(2), visible(2) | beginTargets | VAD | 138 | Пассивная аура страха (`passive="1"`, цели в `beginTargets`) | `V:Units/Tau/GhostkeelBattlesuit.xml:89` |
| `useWeapon` | cooldown(135), weaponSlotName(135), consumedActionPoints(67), requiredActionPoints(66), requiredUpgrade(56), psychicPower(20), requiredMovement(5), consumedMovement(5), +7 | model, sharedCooldowns, modifiers | VAD | 135 | Применение оружия из слота `weaponSlotName`; по тесту пользователя выбирает только цели-юниты, пустую клетку не принимает | `V:Units/Tau/Piranha.xml:74` |
| `jink` | consumedActionPoints(101), consumedMovement(101), requiredActionPoints(101), cooldown(101), enabled(4), visible(4), name(4) | model, conditions, beginTargets | VAD | 101 | — | `V:Units/Tau/Piranha.xml:125` |
| `webwayTravel` | name(89) | model, modifiers, endTargets | VA· | 89 | Встроенный проход по сети порталов; регистрация портала через `webwayGate` фракции — вероятная причина вылета при старте матча (разбор лога в чате; после отката вылет не повторялся) | `V:Units/Eldar/HemlockWraithfighter.xml:71` |
| `shop` | — | — | VAD | 80 | Служебное действие героя (магазин предметов) | `V:Units/Tau/Ethereal.xml:367` |
| `levelUp` | — | — | VAD | 79 | Служебное действие героя (повышение уровня) | `V:Units/Tau/Ethereal.xml:366` |
| `necrodermisRepair` | consumedActionPoints(70), consumedMovement(70), cooldown(70), name(70), requiredActionPoints(70), requiredUpgrade(12) | model, modifiers, conditions, beginTargets | VA· | 70 | — | `V:Units/Necrons/CanoptekScarab.xml:81` |
| `orbitalDeployment` | requiredUpgrade(29) | model, modifiers | VA· | 59 | — | `V:Units/SpaceMarines/LandSpeeder.xml:102` |
| `createSmokeScreen` | icon(57), cooldown(57), requiredUpgrade(57), name(5), useConditionsForVisiblity(5) | model, beginTargets, conditions, sharedCooldowns | VAD | 57 | — | `V:Units/AstraMilitarum/Deathstrike.xml:79` |
| `quantumShielding` | cooldown(57), name(57), passive(57), icon(48), useConditionsForVisiblity(28), requiredUpgrade(24), visible(20), requiredActionPoints(12), +3 | perTurnProcessUseConditions, beginTargets, conditions | VAD | 57 | В AIO используется как носитель пассивной способности с `perTurnProcessUseConditions` (BloodRage); с `cooldown="1"` срабатывала в конце хода раз в два хода (игровой тест пользователя) | `V:Units/Necrons/AnnihilationBarge.xml:146` |
| `dimensionalCorridor` | cooldown(52), name(52), icon(28), requiredUpgrade(24) | model, modifiers, conditions | VAD | 52 | Встроенный телепорт некронов: цели ищутся по трейту-метке назначения; работает, если пометить точки назначения этим трейтом (подтверждено тестами пользователя) | `V:Units/Necrons/FlayedOne.xml:123` |
| `subterraneanAssault` | name(51) | modifiers | VA· | 51 | — | `V:Units/Tyranids/Maleceptor.xml:198` |
| `combatDrugs` | consumedActionPoints(50), consumedMovement(50), cooldown(50), name(50), requiredUpgrade(22) | model, modifiers, beginTargets, sharedCooldowns | VA· | 50 | — | `V:Units/Drukhari/Archon.xml:138` |
| `tactic` | name(48), cooldown(42), durationInSeconds(42), interfaceSound(42), requiredUpgrade(39), icon(9), passive(6) | modifiers, playerModifiers, actorModifiers, conditions, sharedCooldowns, model | VA· | 48 | — | `V:Factions/SpaceMarines.xml:434` |
| `cycleWeapon` | interfaceSound(48), weaponSlotNames(48) | — | VAD | 48 | — | `V:Units/Tau/GhostkeelBattlesuit.xml:106` |
| `setRallyPoint` | — | — | VAD | 34 | — | `V:Units/Tau/Headquarters.xml:75` |
| `jumpPack` | cooldown(32), name(3) | model, modifiers, beginTargets, endTargets | VAD | 32 | Прыжок с блоками `beginTargets`/`endTargets` (в `endTargets` эффект у точки приземления) | `V:Units/SistersOfBattle/Zephyrim.xml:108` |
| `instinctiveBehaviourOverride` | consumedActionPoints(32), consumedMovement(32), cooldown(32), name(32), requiredActionPoints(32) | model, modifiers, conditions, beginTargets | VA· | 32 | — | `V:Units/Tyranids/Harpy.xml:169` |
| `installSupportSystem` | cooldown(30), name(30), requiredUpgrade(30) | model, beginTargets | VA· | 30 | — | `V:Factions/Tau.xml:499` |
| `ereWeGo` | consumedActionPoints(30), consumedMovement(30), cooldown(30), requiredActionPoints(30), requiredMovement(30), usableInTransport(30) | model, beginTargets | VA· | 30 | — | `V:Units/Orks/Painboy.xml:83` |
| `supersonic` | consumedMovement(29), cooldown(29), consumedActionPoints(9), requiredActionPoints(9), name(9), requiredUpgrade(6) | model, beginTargets, modifiers, conditions | VA· | 29 | — | `V:Units/Tau/TigerShark.xml:129` |
| `scout` | consumedActionPoints(28), consumedMovement(28), cooldown(28), requiredActionPoints(28) | model, beginTargets | VA· | 28 | — | `V:Units/Tau/ReconDrone.xml:73` |
| `clearTileUnitAbility` | cooldown(27), icon(27), name(27) | beginTargets, modifiers, model | VAD | 27 | — | `V:Units/Tau/BuilderDrone.xml:83` |
| `deployGunDrone` | cooldown(24), name(24), requiredActionPoints(24), consumedActionPoints(24), consumedMovement(24), unitType(24), requiredUpgrade(22) | model, beginTargets, sharedCooldowns | VA· | 24 | — | `V:Units/Tau/Ethereal.xml:79` |
| `acquireTile` | icon(2), name(2) | modifiers | VAD | 23 | — | `V:Buildings/Tau/Construction.xml:37` |
| `clearTile` | icon(2), name(2) | modifiers | VAD | 23 | — | `V:Buildings/Tau/Construction.xml:48` |
| `doctrina` | cooldown(23), durationInSeconds(23), interfaceSound(23), name(23), rankMax(23), scaleInfluenceCost(23), requiredUpgrade(20), icon(8) | modifiers, unitModifiers, sharedCooldowns | VAD | 23 | — | `V:Factions/AdeptusMechanicus.xml:610` |
| `deployShieldDrone` | cooldown(22), name(22), requiredActionPoints(22), consumedActionPoints(22), consumedMovement(22), requiredUpgrade(22), unitType(22) | model, beginTargets, sharedCooldowns | VA· | 22 | — | `V:Units/Tau/Ethereal.xml:125` |
| `deployMarkerDrone` | cooldown(22), name(22), requiredActionPoints(22), consumedActionPoints(22), consumedMovement(22), requiredUpgrade(22), unitType(22) | model, beginTargets, sharedCooldowns | VA· | 22 | — | `V:Units/Tau/Ethereal.xml:171` |
| `foundCity` | name(3), icon(3) | model, modifiers, beginTargets | VAD | 19 | — | `V:Units/Tau/BuilderDrone.xml:69` |
| `rapidRise` | name(18), interfaceSound(18) | modifiers | VA· | 18 | — | `V:Buildings/Necrons/Infantry.xml:36` |
| `bondingKnifeRitual` | cooldown(18), consumedActionPoints(18), consumedMovement(18), requiredActionPoints(18), name(18), requiredUpgrade(18) | model, beginTargets | VA· | 18 | — | `V:Units/Tau/GhostkeelBattlesuit.xml:108` |
| `turboBoost` | consumedMovement(17), cooldown(17), name(4), consumedActionPoints(2), requiredActionPoints(2) | model, beginTargets | VA· | 17 | — | `V:Units/Tau/InterceptorDrone.xml:85` |
| `genericPlayerAbility` | cooldown(16), name(16), interfaceSound(15), requiredUpgrade(10), icon(9) | modifiers, beginTargets | VAD | 16 | — | `V:Factions/Drukhari.xml:417` |
| `stomp` | consumedActionPoints(16), cooldown(16), requiredActionPoints(16), weaponSlotName(16) | — | VA· | 16 | — | `V:Units/Tau/Stormsurge.xml:149` |
| `reclaimUnit` | cooldown(15), name(15), interfaceSound(15) | modifiers | VA· | 15 | — | `V:Buildings/Tyranids/Infantry.xml:29` |
| `markerlight` | cooldown(15), name(15), requiredActionPoints(1), consumedActionPoints(1), consumedMovement(1) | model, beginTargets | VA· | 15 | — | `V:Units/Tau/StealthBattlesuit.xml:104` |
| `blessingsOfTheOmnissiah` | cooldown(14), name(7), consumedActionPoints(5), requiredActionPoints(5), consumedMovement(3), rank(2), rankMax(2) | model, beginTargets, conditions | VA· | 14 | — | `V:Units/AstraMilitarum/TechpriestEnginseer.xml:144` |
| `mediPack` | cooldown(12), requiredUpgrade(12), charges(1), consumedActionPoints(1), consumedMovement(1), requiredActionPoints(1) | model, beginTargets, conditions | VA· | 13 | — | `V:Units/AstraMilitarum/TempestusScion.xml:102` |
| `signum` | cooldown(13), consumedActionPoints(13), consumedMovement(13), requiredUpgrade(12), name(11), requiredActionPoints(7) | model, beginTargets, modifiers | VA· | 13 | — | `V:Units/SpaceMarines/DevastatorSpaceMarine.xml:118` |
| `vectoredEngines` | consumedActionPoints(12), consumedMovement(12), cooldown(12), name(12), requiredActionPoints(12), requiredUpgrade(12) | model, beginTargets, modifiers | VA· | 12 | — | `V:Units/Eldar/Vyper.xml:156` |
| `daemonforge` | consumedActionPoints(11), consumedMovement(11), cooldown(11), name(11), requiredUpgrade(6) | model, beginTargets | VA· | 11 | — | `V:Units/ChaosSpaceMarines/Maulerfiend.xml:136` |
| `soulHunger` | cooldown(10), durationInSeconds(10), name(10), interfaceSound(10), requiredUpgrade(10), icon(6) | modifiers, unitModifiers, playerModifiers | VA· | 10 | — | `V:Factions/Drukhari.xml:501` |
| `crystalTargetingMatrix` | consumedActionPoints(10), consumedMovement(10), cooldown(10), name(10), requiredUpgrade(10) | model, beginTargets, modifiers | VA· | 10 | — | `V:Units/Eldar/Vyper.xml:132` |
| `lightOfTheEmperor` | consumedActionPoints(9), consumedMovement(9), cooldown(9), name(9), requiredActionPoints(9) | model, modifiers, conditions, beginTargets | VA· | 9 | — | `V:Units/SistersOfBattle/ParagonWarsuit.xml:122` |
| `powerOfTheMachineSpirit` | consumedActionPoints(9), consumedMovement(9), requiredActionPoints(9), cooldown(9) | model, beginTargets | VAD | 9 | — | `V:Units/SpaceMarines/ThunderhawkGunship.xml:155` |
| `dispenseChaff` | consumedActionPoints(8), consumedMovement(8), requiredActionPoints(8), cooldown(8), requiredUpgrade(8) | model, beginTargets | VA· | 8 | — | `V:Units/AstraMilitarum/Thunderbolt.xml:130` |
| `constructImperialStrongpoint` | icon(8), cooldown(8), requiredUpgrade(6), name(4) | model, modifiers, beginTargets | VA· | 8 | — | `V:Units/AstraMilitarum/TechpriestEnginseer.xml:221` |
| `ammoRunt` | requiredUpgrade(7), consumedActionPoints(7), consumedMovement(7), cooldown(7) | model, beginTargets | VA· | 7 | — | `V:Units/Orks/FlashGitz.xml:120` |
| `endlessCrusade` | consumedActionPoints(7), consumedMovement(7), cooldown(7), name(7), requiredActionPoints(7), requiredMovement(7) | model, modifiers, conditions, beginTargets | VA· | 7 | — | `V:Units/SistersOfBattle/Hospitaller.xml:125` |
| `cultistSacrifice` | name(7), icon(5), useConditionsForVisiblity(5) | model, beginTargets, endTargets, conditions | VAD | 7 | — | `V:Units/ChaosSpaceMarines/ChaosCultist.xml:136` |
| `heavyBombClusters` | consumedActionPoints(6), requiredActionPoints(6), weaponSlotName(6), cooldown(6) | model | VA· | 6 | — | `V:Units/Tau/SunSharkBomber.xml:111` |
| `masterOfMachines` | cooldown(6), name(6) | model, beginTargets | VA· | 6 | — | `V:Units/AdeptusMechanicus/TechPriestManipulus.xml:96` |
| `huntersFromHyperspace` | cooldown(6), consumedActionPoints(6), name(6), requiredActionPoints(6), consumedMovement(2) | model, modifiers, endTargets | VA· | 6 | — | `V:Units/Necrons/HexmarkDestroyer.xml:148` |
| `crucibleOfMalediction` | name(6), rank(6), rankMax(6), cooldown(5), cooldownMin(1), cooldownMax(1), elite(1), levelUpPriority(1), +2 | model, beginTargets, modifiers | VAD | 6 | — | `V:Units/Drukhari/Haemonculus.xml:248` |
| `infernalPower` | cooldown(6), name(6), consumedActionPoints(6), consumedMovement(6), icon(4), levelUpPriority(2), rank(2), rankMax(2), +1 | model, beginTargets, conditions | VAD | 6 | — | `V:Units/ChaosSpaceMarines/MasterOfPossession.xml:172` |
| `psychicScream` | name(6), rank(6), rankMax(6), cooldown(5), icon(3), levelUpPriority(1), cooldownMin(1), cooldownMax(1), +1 | model, beginTargets, modifiers | VAD | 6 | — | `V:Units/Tyranids/HiveTyrant.xml:220` |
| `litanyOfTheElectromancer` | cooldown(5), durationInSeconds(5), name(5), rankMax(5), requiredUpgrade(5), scaleInfluenceCost(5), interfaceSound(3) | modifiers, beginTargets, model | VA· | 5 | — | `V:Factions/AdeptusMechanicus.xml:437` |
| `canticle` | cooldown(5), durationInSeconds(5), interfaceSound(5), name(5), rankMax(5), requiredUpgrade(5), scaleInfluenceCost(5) | modifiers, unitModifiers | V·· | 5 | — | `V:Factions/AdeptusMechanicus.xml:475` |
| `awakenTheMachine` | cooldown(5), requiredUpgrade(3) | model, beginTargets | VA· | 5 | — | `V:Units/AstraMilitarum/TechpriestEnginseer.xml:189` |
| `auraOfDiscipline` | passive(5), rank(5), rankMax(5), levelUpPriority(5), name(3) | beginTargets | VA· | 5 | — | `V:Units/AstraMilitarum/LordCommissar.xml:124` |
| `healingSurge` | cooldown(5), name(3), levelUpPriority(2), rank(2), rankMax(2), requiredActionPoints(1), consumedActionPoints(1), consumedMovement(1) | model, conditions, beginTargets | VAD | 5 | — | `V:Units/SpaceMarines/Captain.xml:142` |
| `transdimensionalThunderbolt` | weaponSlotName(5), cooldown(5) | model | VA· | 5 | — | `V:Units/Necrons/TesseractVault.xml:141` |
| `skyOfFallingStars` | weaponSlotName(5), cooldown(5) | model | VA· | 5 | — | `V:Units/Necrons/TesseractVault.xml:149` |
| `seismicAssault` | weaponSlotName(5), cooldown(5), requiredUpgrade(4) | model | VA· | 5 | — | `V:Units/Necrons/TesseractVault.xml:156` |
| `constructNoctilithCrown` | icon(5), requiredUpgrade(5), cooldown(5) | model, modifiers, beginTargets | VAD | 5 | — | `V:Units/ChaosSpaceMarines/ChaosCultist.xml:177` |
| `giftOfContagion` | name(5), rank(5), rankMax(5), cooldown(3), cooldownMin(2), cooldownMax(2), icon(2), consumedActionPoints(1), +2 | model, beginTargets | VAD | 5 | — | `V:Units/ChaosSpaceMarines/DaemonPrince.xml:182` |
| `activateWebwayGate` | cooldown(4), name(4) | model, modifiers, beginTargets | VA· | 4 | — | `V:Factions/Eldar.xml:286` |
| `webwayRedoubt` | cooldown(4), costScalesWithCities(4), name(4), requiredUpgrade(4) | modifiers, beginTargets | VA· | 4 | — | `V:Factions/Eldar.xml:327` |
| `novaShield` | consumedActionPoints(4), consumedMovement(4), cooldown(4), name(4), requiredUpgrade(2) | model, beginTargets, sharedCooldowns | VA· | 4 | — | `V:Units/Tau/RVarnaBattlesuit.xml:97` |
| `novaBoost` | consumedActionPoints(4), consumedMovement(4), cooldown(4), name(4), requiredUpgrade(2) | model, beginTargets, sharedCooldowns | VA· | 4 | — | `V:Units/Tau/RVarnaBattlesuit.xml:126` |
| `novaFire` | consumedActionPoints(4), consumedMovement(4), cooldown(4), name(4), requiredUpgrade(2) | model, beginTargets, sharedCooldowns | VA· | 4 | — | `V:Units/Tau/RVarnaBattlesuit.xml:155` |
| `deployShieldedMissileDrone` | cooldown(4), name(4), requiredActionPoints(4), consumedActionPoints(4), consumedMovement(4), unitType(4) | model, beginTargets, modifiers | VA· | 4 | — | `V:Units/Tau/RVarnaBattlesuit.xml:221` |
| `moltenBeam` | cooldown(4), psychicPower(4), weaponSlotName(4), rank(3), rankMax(3), levelUpPriority(2) | model, modifiers | VAD | 4 | — | `V:Units/AstraMilitarum/PrimarisPsyker.xml:112` |
| `enfeeble` | cooldown(4), psychicPower(4), name(1) | model, beginTargets | VA· | 4 | — | `V:Units/AstraMilitarum/WyrdvanePsyker.xml:98` |
| `meksTools` | cooldown(4) | model, beginTargets | VA· | 4 | — | `V:Units/Orks/BigMek.xml:143` |
| `reprogramKastelanRobot` | cooldown(4), name(4) | model, modifiers, beginTargets | VA· | 4 | — | `V:Units/AdeptusMechanicus/CyberneticaDatasmith.xml:162` |
| `vectorDancer` | consumedActionPoints(4), consumedMovement(4), cooldown(4), requiredActionPoints(4), name(4) | model, beginTargets | VA· | 4 | — | `V:Units/Eldar/HemlockWraithfighter.xml:130` |
| `clusterMines` | consumedMovement(4), cooldown(4), icon(4), requiredUpgrade(4) | model, beginTargets | VA· | 4 | — | `V:Units/SpaceMarines/ScoutBiker.xml:185` |
| `objurationMechanicum` | rank(4), rankMax(4), cooldown(3), levelUpPriority(3), name(2), icon(2), cooldownMin(1), cooldownMax(1) | model, beginTargets | VAD | 4 | — | `V:Units/SpaceMarines/Librarian.xml:145` |
| `scarabHive` | cooldown(4), icon(4), name(4), requiredUpgrade(4) | model, modifiers, beginTargets | VA· | 4 | — | `V:Units/Necrons/CanoptekSpyder.xml:194` |
| `activate` | charges(4), requiredUpgrade(4) | model | VA· | 4 | — | `V:Units/Neutral/Artefacts/AncientExterminatusDevice.xml:30` |
| `sporeMine` | cooldown(4), icon(4), name(4), consumedActionPoints(3), consumedMovement(1), requiredActionPoints(1) | model, beginTargets, sharedCooldowns | VA· | 4 | — | `V:Units/Tyranids/Harpy.xml:219` |
| `theHorror` | cooldown(4), name(4), psychicPower(4) | model, beginTargets | VA· | 4 | — | `V:Units/Tyranids/Zoanthrope.xml:147` |
| `paroxysm` | cooldown(4), name(4), psychicPower(4), requiredUpgrade(3), requiredActionPoints(1), consumedActionPoints(1), consumedMovement(1) | model, beginTargets | VA· | 4 | — | `V:Units/Tyranids/Zoanthrope.xml:183` |
| `orbitalScan` | cooldown(3), requiredUpgrade(3) | model, modifiers, beginTargets | VA· | 3 | — | `V:Factions/SpaceMarines.xml:373` |
| `powerSurge` | cooldown(3), name(3), requiredUpgrade(1), icon(1) | model, modifiers, beginTargets | VA· | 3 | — | `V:Factions/AdeptusMechanicus.xml:399` |
| `markOfNurgle` | cooldown(3), name(3), requiredUpgrade(1), icon(1) | model, beginTargets | VAD | 3 | Выбор знака бога | `V:Factions/ChaosSpaceMarines.xml:291` |
| `markOfKhorne` | cooldown(3), name(3), requiredUpgrade(1), icon(1) | model, beginTargets | VAD | 3 | Выбор знака бога (фракция Chaos Space Marines) | `V:Factions/ChaosSpaceMarines.xml:325` |
| `markOfSlaanesh` | cooldown(3), name(3), requiredUpgrade(1), icon(1) | model, beginTargets | VAD | 3 | Выбор знака бога | `V:Factions/ChaosSpaceMarines.xml:360` |
| `markOfTzeentch` | cooldown(3), name(3), requiredUpgrade(1), icon(1) | model, beginTargets | VAD | 3 | Выбор знака бога | `V:Factions/ChaosSpaceMarines.xml:394` |
| `purchaseOre` | cooldown(3), costScalesWithPace(3), durationInSeconds(3), interfaceSound(3), name(3), requiredUpgrade(2) | modifiers, playerModifiers | VA· | 3 | — | `V:Factions/Tau.xml:399` |
| `purchaseEnergy` | cooldown(3), costScalesWithPace(3), durationInSeconds(3), interfaceSound(3), name(3), requiredUpgrade(2) | modifiers, playerModifiers | VA· | 3 | — | `V:Factions/Tau.xml:478` |
| `asuryaniArrivals` | cooldown(3), durationInSeconds(3), interfaceSound(3), name(3) | modifiers, actorModifiers, sharedCooldowns | VA· | 3 | — | `V:Cities/Eldar.xml:4` |
| `flameBreath` | cooldown(3), psychicPower(3), weaponSlotName(3) | model | VA· | 3 | — | `V:Units/AstraMilitarum/WyrdvanePsyker.xml:89` |
| `cyborkImplants` | cooldown(3), levelUpPriority(3), name(3), rank(3), rankMax(3), requiredActionPoints(2), consumedActionPoints(2), consumedMovement(2) | model, beginTargets | VA· | 3 | — | `V:Units/Orks/Painboy.xml:161` |
| `prophetOfTheWaaagh` | cooldown(3), elite(3), levelUpPriority(3), name(3), rank(3), rankMax(3), requiredActionPoints(3), consumedActionPoints(3), +2 | model, beginTargets | VAD | 3 | — | `V:Units/Orks/Warboss.xml:199` |
| `solaceInAnguish` | consumedActionPoints(3), consumedMovement(3), cooldown(3), name(3), requiredActionPoints(3) | model, modifiers, conditions, beginTargets | VA· | 3 | — | `V:Units/SistersOfBattle/SisterRepentia.xml:112` |
| `galvanicField` | name(3), rank(3), rankMax(3), cooldown(2), levelUpPriority(2), elite(1), cooldownMax(1), cooldownMin(1), +3 | beginTargets, model | VA· | 3 | — | `V:Units/AdeptusMechanicus/TechPriestManipulus.xml:164` |
| `electroShocked` | cooldownMax(3), cooldownMin(3), consumedActionPoints(3), consumedMovement(3), name(3), rank(3), rankMax(3), requiredActionPoints(3), +1 | model, beginTargets | VAD | 3 | — | `V:Units/AdeptusMechanicus/TechPriestManipulus.xml:194` |
| `command` | cooldown(3), consumedActionPoints(3), consumedMovement(3), name(3), rank(3), rankMax(3), requiredActionPoints(3) | model, beginTargets | VA· | 3 | — | `V:Units/Eldar/Autarch.xml:196` |
| `narthecium` | cooldown(3), name(1) | model, beginTargets | VA· | 3 | — | `V:Units/SpaceMarines/Apothecary.xml:106` |
| `canticlesOfWrath` | cooldown(3), requiredActionPoints(3), consumedActionPoints(3), consumedMovement(3), rank(3), rankMax(3), name(1) | model, beginTargets | VA· | 3 | — | `V:Units/SpaceMarines/Chaplain.xml:132` |
| `fabricatorClawArray` | cooldown(3), name(3) | model, beginTargets | VA· | 3 | — | `V:Units/Necrons/CanoptekSpyder.xml:232` |
| `constructGaussPylon` | icon(3), requiredUpgrade(3), cooldown(3) | model, modifiers, beginTargets | VA· | 3 | — | `V:Units/Necrons/Headquarters.xml:61` |
| `warpIn` | — | model | VAD | 3 | — | `V:Units/Neutral/LordOfSkulls.xml:132` |
| `warpOut` | — | model | VAD | 3 | — | `V:Units/Neutral/LordOfSkulls.xml:137` |
| `spaceSlip` | cooldown(3), consumedActionPoints(3), consumedMovement(3), requiredActionPoints(3) | model, beginTargets | VA· | 3 | — | `V:Units/Neutral/Psychneuein.xml:66` |
| `noEscape` | cooldown(3), consumedActionPoints(3), consumedMovement(3), name(3), rank(3), rankMax(3), requiredActionPoints(3) | model, beginTargets, modifiers | VA· | 3 | — | `V:Units/Drukhari/Succubus.xml:202` |
| `whirlingDeath` | cooldown(3), name(3), consumedMovement(3), consumedActionPoints(3), requiredActionPoints(3), levelUpPriority(3), rank(3), rankMax(3), +2 | model, beginTargets, modifiers | VAD | 3 | — | `V:Units/Drukhari/Succubus.xml:256` |
| `masterOfMechanisms` | cooldown(3), name(3), rank(3), rankMax(3) | model, beginTargets | VAD | 3 | — | `V:Units/ChaosSpaceMarines/Warpsmith.xml:130` |
| `shatterDefences` | cooldownMin(3), cooldownMax(3), name(3), rank(3), rankMax(3) | model, beginTargets | VAD | 3 | — | `V:Units/ChaosSpaceMarines/Warpsmith.xml:164` |
| `mechatendrils` | cooldown(3), icon(3), name(3), rank(3), rankMax(3), weaponSlotName(3) | model, modifiers | VAD | 3 | — | `V:Units/ChaosSpaceMarines/Warpsmith.xml:189` |
| `sacrifice` | cooldown(3), name(3), rank(3), rankMax(3) | model, beginTargets | VAD | 3 | — | `V:Units/ChaosSpaceMarines/MasterOfPossession.xml:128` |
| `incursion` | cooldown(3), elite(3), levelUpPriority(3), name(3), rank(3), rankMax(3), icon(1) | model, modifiers, beginTargets | VAD | 3 | — | `V:Units/ChaosSpaceMarines/MasterOfPossession.xml:228` |
| `cycleWeaponOnUse` | weaponSlotNames(3), enabled(3), visible(3) | — | VAD | 3 | — | `V:Units/ChaosSpaceMarines/Obliterator.xml:112` |
| `boonOfMutation` | cooldownMin(3), cooldownMax(3), name(3), rank(3), rankMax(3), consumedActionPoints(2), consumedMovement(2), requiredActionPoints(1), +1 | model, beginTargets | VAD | 3 | — | `V:Units/ChaosSpaceMarines/DaemonPrince.xml:150` |
| `scourgeOfTheBrood` | consumedActionPoints(3), consumedMovement(3), cooldown(3), name(3), rank(3), rankMax(3), requiredActionPoints(3), elite(1), +1 | model, beginTargets | VA· | 3 | — | `V:Units/Tyranids/TyranidPrime.xml:135` |
| `livingIncubator` | name(3), rank(3), rankMax(3), cooldown(2), cooldownMin(1), cooldownMax(1), consumedActionPoints(1), consumedMovement(1), +1 | model, modifiers, beginTargets | VA· | 3 | — | `V:Units/Tyranids/Tervigon.xml:171` |
| `constructFeature` | feature(2) | — | VA· | 2 | — | `V:Buildings/Orks/Construction.xml:57` |
| `deployCity` | charges(2) | model | VA· | 2 | — | `V:Factions/SpaceMarines.xml:308` |
| `deployFortress` | cooldown(2), cooldownScalesWithPace(2), icon(2), scaleInfluenceCost(2), unit(2) | model, modifiers, beginTargets | VA· | 2 | — | `V:Factions/SpaceMarines.xml:52` |
| `deployAquilaMacroCannon` | cooldown(2), icon(2), name(2), unit(2), requiredUpgrade(2) | model, modifiers, beginTargets | VA· | 2 | — | `V:Factions/SpaceMarines.xml:343` |
| `orbitalBombardment` | cooldown(2), requiredUpgrade(2) | model, modifiers, beginTargets | VA· | 2 | — | `V:Factions/SpaceMarines.xml:401` |
| `iconOfVengeance` | cooldown(2), name(2), requiredUpgrade(2) | model, beginTargets | VA· | 2 | — | `V:Factions/ChaosSpaceMarines.xml:428` |
| `iconOfWrath` | cooldown(2), name(2), requiredUpgrade(2) | model, beginTargets | VA· | 2 | — | `V:Factions/ChaosSpaceMarines.xml:462` |
| `iconOfDespair` | cooldown(2), name(2), requiredUpgrade(2) | model, beginTargets | VA· | 2 | — | `V:Factions/ChaosSpaceMarines.xml:491` |
| `iconOfExcess` | cooldown(2), name(2), requiredUpgrade(2) | model, beginTargets | VA· | 2 | — | `V:Factions/ChaosSpaceMarines.xml:520` |
| `iconOfFlame` | cooldown(2), name(2), requiredUpgrade(2) | model, beginTargets | VA· | 2 | — | `V:Factions/ChaosSpaceMarines.xml:549` |
| `archonsInspection` | icon(2), cooldown(2), name(2), interfaceSound(2), requiredUpgrade(2) | modifiers, beginTargets | VA· | 2 | — | `V:Factions/Drukhari.xml:463` |
| `webwayArtillery` | cooldown(2), durationInSeconds(2), name(2), interfaceSound(2), requiredUpgrade(2) | modifiers, beginTargets | VA· | 2 | — | `V:Factions/Drukhari.xml:604` |
| `convertWildlife` | cooldown(2), name(2) | model, beginTargets | VA· | 2 | — | `V:Factions/Tau.xml:55` |
| `forTheGreaterGood` | cooldown(2), name(2), requiredUpgrade(1) | model, modifiers, beginTargets | VA· | 2 | — | `V:Factions/Tau.xml:317` |
| `purchaseResearch` | cooldown(2), costScalesWithPace(2), durationInSeconds(2), interfaceSound(2), name(2), requiredUpgrade(2) | modifiers, playerModifiers | VA· | 2 | — | `V:Factions/Tau.xml:378` |
| `purchaseFood` | cooldown(2), costScalesWithPace(2), durationInSeconds(2), interfaceSound(2), name(2), requiredUpgrade(1) | modifiers, playerModifiers | VA· | 2 | — | `V:Factions/Tau.xml:420` |
| `purchasePopulation` | cooldown(2), costScalesWithPace(2), name(2), requiredUpgrade(2) | model, modifiers, beginTargets | VA· | 2 | — | `V:Factions/Tau.xml:441` |
| `riteOfChange` | cooldown(2), durationInSeconds(2), interfaceSound(2), name(2), requiredUpgrade(2) | modifiers, actorModifiers | V·D | 2 | — | `V:Cities/ChaosSpaceMarines.xml:4` |
| `riteOfPestilence` | cooldown(2), durationInSeconds(2), interfaceSound(2), name(2), requiredUpgrade(2) | modifiers, actorModifiers | V·D | 2 | — | `V:Cities/ChaosSpaceMarines.xml:24` |
| `riteOfBlood` | cooldown(2), durationInSeconds(2), interfaceSound(2), name(2), requiredUpgrade(2) | modifiers, actorModifiers | V·D | 2 | — | `V:Cities/ChaosSpaceMarines.xml:44` |
| `riteOfUnholyPleasure` | cooldown(2), durationInSeconds(2), interfaceSound(2), name(2), requiredUpgrade(2) | modifiers, actorModifiers | V·D | 2 | — | `V:Cities/ChaosSpaceMarines.xml:64` |
| `calmOfTides` | cooldown(2), levelUpPriority(2), rank(2), rankMax(2), name(2) | model, beginTargets | VA· | 2 | — | `V:Units/Tau/Ethereal.xml:297` |
| `holophotonCountermeasures` | cooldown(2), consumedActionPoints(2), consumedMovement(2), requiredActionPoints(2), name(2) | model, beginTargets | VA· | 2 | — | `V:Units/Tau/GhostkeelBattlesuit.xml:134` |
| `deployStealthDrone` | cooldown(2), name(2), requiredActionPoints(2), consumedActionPoints(2), consumedMovement(2), unitType(2) | model, beginTargets, modifiers | VA· | 2 | — | `V:Units/Tau/GhostkeelBattlesuit.xml:165` |
| `pulseAccelerator` | cooldown(2), name(2) | model, beginTargets | VA· | 2 | — | `V:Units/Tau/PulseAcceleratorDrone.xml:68` |
| `novaElectromagneticShockwave` | consumedActionPoints(2), consumedMovement(2), cooldown(2), name(2) | model, beginTargets, sharedCooldowns | VA· | 2 | — | `V:Units/Tau/RVarnaBattlesuit.xml:184` |
| `gravityWaveProjector` | cooldown(2), name(2) | model, beginTargets | VA· | 2 | — | `V:Units/Tau/GravInhibitorDrone.xml:68` |
| `montka` | cooldown(2), levelUpPriority(2), rank(2), rankMax(2), requiredActionPoints(2), consumedActionPoints(2), consumedMovement(2), name(2) | model, modifiers, beginTargets, sharedCooldowns | VA· | 2 | — | `V:Units/Tau/Commander.xml:217` |
| `kauyon` | cooldown(2), levelUpPriority(2), rank(2), rankMax(2), requiredActionPoints(2), consumedActionPoints(2), consumedMovement(2), name(2) | model, modifiers, beginTargets, sharedCooldowns | VA· | 2 | — | `V:Units/Tau/Commander.xml:278` |
| `rinyon` | levelUpPriority(2), rank(2), rankMax(2), requiredActionPoints(2), consumedActionPoints(2), consumedMovement(2), name(2), cooldown(1), +2 | model, modifiers, beginTargets, sharedCooldowns | VA· | 2 | — | `V:Units/Tau/Commander.xml:339` |
| `deployInterceptorDrone` | cooldown(2), name(2), requiredActionPoints(2), consumedActionPoints(2), consumedMovement(2), unitType(2) | model, beginTargets | VA· | 2 | — | `V:Units/Tau/SunSharkBomber.xml:118` |
| `projectShield` | cooldown(2), name(2) | model, beginTargets | VA· | 2 | — | `V:Units/Tau/ShieldDrone.xml:68` |
| `stealthField` | cooldown(2), name(2) | model, beginTargets | VA· | 2 | — | `V:Units/Tau/StealthDrone.xml:68` |
| `breakComposure` | levelUpPriority(2), rank(2), rankMax(2), name(2), cooldown(1), requiredActionPoints(1), consumedActionPoints(1), consumedMovement(1), +1 | model, beginTargets | VA· | 2 | — | `V:Units/Tau/CadreFireblade.xml:281` |
| `preciseShot` | cooldown(2), icon(2), rank(2), rankMax(2), weaponSlotName(2), name(2) | model, modifiers | VA· | 2 | — | `V:Units/Tau/CadreFireblade.xml:318` |
| `deployReconDrone` | cooldown(2), name(2), requiredActionPoints(2), consumedActionPoints(2), consumedMovement(2), unitType(2), requiredUpgrade(1) | model, beginTargets, sharedCooldowns, modifiers | VA· | 2 | — | `V:Units/Tau/Pathfinder.xml:168` |
| `deployPulseAcceleratorDrone` | cooldown(2), name(2), requiredActionPoints(2), consumedActionPoints(2), consumedMovement(2), unitType(2), requiredUpgrade(1) | model, beginTargets, sharedCooldowns, modifiers | VA· | 2 | — | `V:Units/Tau/Pathfinder.xml:213` |
| `deployGravInhibitorDrone` | cooldown(2), name(2), requiredActionPoints(2), consumedActionPoints(2), consumedMovement(2), unitType(2), requiredUpgrade(1) | model, beginTargets, sharedCooldowns, modifiers | VA· | 2 | — | `V:Units/Tau/Pathfinder.xml:258` |
| `repair` | cooldown(2) | model, beginTargets | VA· | 2 | — | `V:Units/Tau/BuilderDrone.xml:104` |
| `constructTidewallGunrig` | cooldown(2), icon(2), requiredUpgrade(2) | model, modifiers, beginTargets | VA· | 2 | — | `V:Units/Tau/BuilderDrone.xml:136` |
| `constructVoidShieldGenerator` | icon(2), requiredUpgrade(2), cooldown(2) | model, modifiers, beginTargets | VA· | 2 | — | `V:Units/AstraMilitarum/TechpriestEnginseer.xml:261` |
| `lifeLeech` | cooldown(2), levelUpPriority(2), psychicPower(2), rank(2), rankMax(2), weaponSlotName(2) | model, modifiers | VA· | 2 | — | `V:Units/AstraMilitarum/PrimarisPsyker.xml:132` |
| `sciersGaze` | cooldownMin(1), cooldownMax(1), psychicPower(1), rank(1), rankMax(1), cooldown(1) | model, beginTargets | VA· | 2 | — | `V:Units/AstraMilitarum/PrimarisPsyker.xml:151` |
| `psychicMaelstrom` | cooldown(2), psychicPower(2), weaponSlotName(2), elite(1), levelUpPriority(1), rank(1), rankMax(1) | model | V·D | 2 | — | `V:Units/AstraMilitarum/PrimarisPsyker.xml:176` |
| `fullThrottle` | cooldown(2), rank(2), rankMax(2), requiredActionPoints(2), consumedActionPoints(2), consumedMovement(2), shoutString(2) | model, beginTargets | VA· | 2 | — | `V:Units/AstraMilitarum/TankCommander.xml:128` |
| `gunnersKillOnSight` | cooldown(2), levelUpPriority(2), rank(2), rankMax(2), requiredActionPoints(2), consumedActionPoints(2), consumedMovement(2), shoutString(2) | model, beginTargets | VA· | 2 | — | `V:Units/AstraMilitarum/TankCommander.xml:163` |
| `rollOverThem` | cooldown(2), levelUpPriority(2), rank(2), rankMax(2), shoutString(2), weaponSlotName(2) | model, modifiers | VA· | 2 | — | `V:Units/AstraMilitarum/TankCommander.xml:197` |
| `strikeAndShroud` | cooldownMin(2), cooldownMax(2), elite(2), levelUpPriority(2), rank(2), rankMax(2), requiredActionPoints(2), consumedActionPoints(2), +2 | model, beginTargets | VA· | 2 | — | `V:Units/AstraMilitarum/TankCommander.xml:216` |
| `misfortune` | cooldown(2), psychicPower(2), requiredUpgrade(1) | model, beginTargets | VA· | 2 | — | `V:Units/AstraMilitarum/WyrdvanePsyker.xml:126` |
| `bringItDown` | cooldown(2), levelUpPriority(2), rank(2), rankMax(2), requiredActionPoints(2), consumedActionPoints(2), consumedMovement(2), shoutString(2) | model, beginTargets | VA· | 2 | — | `V:Units/AstraMilitarum/LordCommissar.xml:141` |
| `summaryExecution` | cooldown(2), requiredActionPoints(2), consumedActionPoints(2), consumedMovement(2), rank(1), rankMax(1) | model, beginTargets | VA· | 2 | — | `V:Units/AstraMilitarum/LordCommissar.xml:179` |
| `ironWill` | beginOnDisappear(2), cooldown(2), elite(2), levelUpPriority(2), passive(2), rank(2), rankMax(2) | model, beginTargets | VA· | 2 | — | `V:Units/AstraMilitarum/LordCommissar.xml:231` |
| `doksTools` | cooldown(2), levelUpPriority(2), name(2), rank(2), rankMax(2) | model, beginTargets | VA· | 2 | — | `V:Units/Orks/Painboy.xml:108` |
| `extraBitz` | name(2), rank(2), rankMax(2), passive(1), cooldown(1) | beginTargets, model | VA· | 2 | — | `V:Units/Orks/Painboy.xml:141` |
| `experimentalProcedure` | cooldown(2), elite(2), levelUpPriority(2), name(2), rank(2), rankMax(2) | model, beginTargets | VA· | 2 | — | `V:Units/Orks/Painboy.xml:194` |
| `burnaBomb` | consumedActionPoints(2), requiredActionPoints(2), weaponSlotName(2), cooldown(2) | model | VA· | 2 | — | `V:Units/Orks/BurnaBommer.xml:131` |
| `frazzle` | cooldown(2), levelUpPriority(2), name(2), psychicPower(2), rank(2), rankMax(2), weaponSlotName(2) | model, modifiers | VA· | 2 | — | `V:Units/Orks/Weirdboy.xml:110` |
| `warpath` | cooldown(2), name(2), consumedActionPoints(1), levelUpPriority(1), rank(1), rankMax(1) | model, beginTargets | VA· | 2 | — | `V:Units/Orks/Weirdboy.xml:130` |
| `daJump` | cooldownMin(2), cooldownMax(2), elite(2), levelUpPriority(2), name(2), radius(2), rank(2), rankMax(2) | model | VA· | 2 | Дальний телепорт (Weirdboy) | `V:Units/Orks/Weirdboy.xml:183` |
| `grabbinKlaw` | cooldown(2), requiredUpgrade(2) | model, beginTargets | VA· | 2 | — | `V:Units/Orks/Battlewagon.xml:118` |
| `sacredHealing` | cooldown(2), name(2) | model, beginTargets | VA· | 2 | — | `V:Units/SistersOfBattle/Hospitaller.xml:169` |
| `divineGuidance` | consumedActionPoints(2), consumedMovement(2), cooldown(2), name(2), requiredActionPoints(2) | model, modifiers, conditions, beginTargets | V·· | 2 | — | `V:Units/SistersOfBattle/Zephyrim.xml:158` |
| `thePassion` | consumedActionPoints(2), consumedMovement(2), cooldown(2), name(2), requiredActionPoints(2) | model, conditions, modifiers, beginTargets | VA· | 2 | — | `V:Units/SistersOfBattle/Canoness.xml:147` |
| `leadTheRighteous` | cooldown(2), consumedActionPoints(2), consumedMovement(2), name(2), requiredActionPoints(2), rank(2), rankMax(2) | model, beginTargets | VA· | 2 | — | `V:Units/SistersOfBattle/Canoness.xml:202` |
| `righteousJudgement` | cooldown(2), elite(2), name(2), levelUpPriority(2), rank(2), rankMax(2) | model, beginTargets | VA· | 2 | — | `V:Units/SistersOfBattle/Canoness.xml:290` |
| `miraculousIntervention` | beginOnDisappear(2), cooldown(2), name(2), passive(2) | model, modifiers, beginTargets | VA· | 2 | — | `V:Units/SistersOfBattle/SaintCelestine.xml:148` |
| `beaconOfFaith` | cooldown(2), consumedActionPoints(2), consumedMovement(2), name(2), rank(2), rankMax(2), requiredActionPoints(2) | model, beginTargets | VA· | 2 | — | `V:Units/SistersOfBattle/SaintCelestine.xml:188` |
| `healingTears` | cooldown(2), consumedActionPoints(2), consumedMovement(2), name(2), requiredActionPoints(2), rank(2), rankMax(2) | model, beginTargets | VA· | 2 | — | `V:Units/SistersOfBattle/SaintCelestine.xml:220` |
| `theEmperorsVengeance` | cooldown(2), consumedActionPoints(2), consumedMovement(2), requiredActionPoints(2), elite(2), levelUpPriority(2), rank(2), rankMax(2), +1 | model, beginTargets | VA· | 2 | — | `V:Units/SistersOfBattle/SaintCelestine.xml:272` |
| `taleOfTheWarrior` | consumedActionPoints(2), consumedMovement(2), cooldown(2), name(2), requiredActionPoints(2) | model, beginTargets | VA· | 2 | — | `V:Units/SistersOfBattle/Imagifier.xml:87` |
| `taleOfTheStoic` | consumedActionPoints(2), consumedMovement(2), cooldown(2), name(2), requiredActionPoints(2) | model, beginTargets | VA· | 2 | — | `V:Units/SistersOfBattle/Imagifier.xml:120` |
| `taleOfTheFaithful` | consumedActionPoints(2), consumedMovement(2), cooldown(2), name(2), requiredActionPoints(2) | model, beginTargets | VA· | 2 | — | `V:Units/SistersOfBattle/Imagifier.xml:153` |
| `virtueOfIntolerance` | consumedActionPoints(2), consumedMovement(2), cooldown(2), name(2), requiredActionPoints(2) | model, modifiers, conditions, beginTargets | VA· | 2 | — | `V:Units/SistersOfBattle/CelestianInsidiant.xml:115` |
| `techAdept` | cooldown(2), name(2), rank(2), rankMax(2) | model, beginTargets | VA· | 2 | — | `V:Units/AdeptusMechanicus/TechPriestManipulus.xml:129` |
| `scryerskull` | cooldownMin(2), cooldownMax(2), name(2), rank(2), rankMax(2) | model, beginTargets | VA· | 2 | — | `V:Units/AdeptusMechanicus/TechPriestDominus.xml:130` |
| `aggressionOverride` | cooldown(2), consumedActionPoints(2), consumedMovement(2), name(2), rank(2), rankMax(2), requiredActionPoints(2), icon(1) | model, beginTargets | V·D | 2 | — | `V:Units/AdeptusMechanicus/SkitariiMarshal.xml:123` |
| `enrichedRounds` | cooldown(2), consumedActionPoints(2), consumedMovement(2), elite(2), levelUpPriority(2), name(2), rank(2), rankMax(2), +1 | model, beginTargets | VA· | 2 | — | `V:Units/AdeptusMechanicus/SkitariiMarshal.xml:178` |
| `shrouding` | consumedActionPoints(2), cooldown(2), requiredActionPoints(2), name(2) | model, beginTargets | VA· | 2 | — | `V:Units/Eldar/HemlockWraithfighter.xml:154` |
| `dominate` | consumedActionPoints(2), cooldown(2), name(2), requiredActionPoints(2), requiredUpgrade(2) | model, beginTargets | VA· | 2 | — | `V:Units/Eldar/HemlockWraithfighter.xml:182` |
| `warShout` | consumedActionPoints(2), consumedMovement(2), cooldown(2), name(2), requiredActionPoints(2), requiredUpgrade(2) | model, beginTargets, modifiers | VA· | 2 | — | `V:Units/Eldar/HowlingBanshee.xml:128` |
| `destructorRenewer` | cooldown(2), name(2), rank(2), rankMax(2) | model, modifiers, beginTargets | VA· | 2 | — | `V:Units/Eldar/Spiritseer.xml:125` |
| `protectJinx` | cooldown(2), name(2), rank(2), rankMax(2) | model, beginTargets | VA· | 2 | — | `V:Units/Eldar/Spiritseer.xml:174` |
| `emboldenHorrify` | cooldown(2), name(2), rank(2), rankMax(2) | model, beginTargets | VA· | 2 | — | `V:Units/Eldar/Spiritseer.xml:216` |
| `hallucination` | cooldown(2), elite(2), levelUpPriority(2), name(2), rank(2), rankMax(2) | model, beginTargets | VA· | 2 | — | `V:Units/Eldar/Spiritseer.xml:258` |
| `khainesMight` | cooldown(2), name(2), rank(2), rankMax(2), consumedActionPoints(1), consumedMovement(1), requiredActionPoints(1), passive(1) | model, beginTargets | VA· | 2 | — | `V:Units/Eldar/Autarch.xml:168` |
| `warpJumpGenerator` | consumedActionPoints(2), consumedMovement(2), cooldown(2), name(2), range(2), requiredActionPoints(2), requiredMovement(2) | model, endTargets | VA· | 2 | Прыжок на клетку; пользовательский фильтр цели не ограничил выбор — движок предлагал все видимые клетки (опыт пользователя) | `V:Units/Eldar/WarpSpider.xml:96` |
| `serpentShield` | weaponSlotName(2), consumedActionPoints(2), consumedMovement(2), cooldown(2), requiredActionPoints(2) | model | VA· | 2 | — | `V:Units/Eldar/WaveSerpent.xml:125` |
| `gateOfInfinity` | cooldown(2), name(2), psychicPower(2) | model, modifiers | VA· | 2 | — | `V:Units/Eldar/Warlock.xml:118` |
| `hammerhand` | consumedActionPoints(2), consumedMovement(2), cooldown(2), requiredActionPoints(2), name(2), psychicPower(2) | model, beginTargets | VA· | 2 | — | `V:Units/Eldar/Warlock.xml:133` |
| `mindWar` | cooldown(2), name(2), rank(2), rankMax(2) | model, beginTargets | VA· | 2 | — | `V:Units/Eldar/FarseerSkyrunner.xml:184` |
| `doom` | cooldown(2), name(2), rank(2), rankMax(2) | model, beginTargets | VA· | 2 | — | `V:Units/Eldar/FarseerSkyrunner.xml:215` |
| `eldritchStorm` | cooldown(2), elite(2), levelUpPriority(2), psychicPower(2), rank(2), rankMax(2), weaponSlotName(2) | model | VA· | 2 | — | `V:Units/Eldar/FarseerSkyrunner.xml:278` |
| `linkedFire` | cooldown(2), name(2) | model, beginTargets | VA· | 2 | — | `V:Units/Eldar/FirePrism.xml:128` |
| `vectoredAfterburners` | consumedActionPoints(2), consumedMovement(2), cooldown(2) | model, beginTargets | VA· | 2 | — | `V:Units/SpaceMarines/StormtalonGunship.xml:100` |
| `shockwave` | cooldown(2), levelUpPriority(2), rank(2), rankMax(2) | model, modifiers, beginTargets | VA· | 2 | — | `V:Units/SpaceMarines/Librarian.xml:189` |
| `levitate` | cooldownMin(2), cooldownMax(2), rank(2), rankMax(2) | model, modifiers | VA· | 2 | — | `V:Units/SpaceMarines/Librarian.xml:227` |
| `telekineDome` | cooldown(2), elite(2), levelUpPriority(2), rank(2), rankMax(2) | model, beginTargets | VA· | 2 | — | `V:Units/SpaceMarines/Librarian.xml:244` |
| `bolsterDefences` | cooldown(2), requiredUpgrade(1) | model, beginTargets | VA· | 2 | — | `V:Units/SpaceMarines/ThunderfireCannon.xml:164` |
| `powerStrike` | cooldown(2), icon(2), rank(2), rankMax(2), weaponSlotName(2) | model, modifiers | VA· | 2 | — | `V:Units/SpaceMarines/Captain.xml:123` |
| `orbitalStrike` | cooldown(2), elite(2), levelUpPriority(2), rank(2), rankMax(2) | model, beginTargets | VA· | 2 | — | `V:Units/SpaceMarines/Captain.xml:192` |
| `ritesOfWar` | levelUpPriority(2), rank(2), rankMax(2), cooldown(1), requiredActionPoints(1), consumedActionPoints(1), consumedMovement(1), passive(1) | beginTargets, model | VA· | 2 | — | `V:Units/SpaceMarines/Chaplain.xml:100` |
| `orationOfRestoration` | cooldown(2), elite(2), levelUpPriority(2), rank(2), rankMax(2) | model, beginTargets | VA· | 2 | — | `V:Units/SpaceMarines/Chaplain.xml:193` |
| `theBoundCoalescent` | name(2), icon(2), requiredUpgrade(2) | model, beginTargets, endTargets | VA· | 2 | — | `V:Units/Necrons/TranscendentCtan.xml:204` |
| `jetCharge` | cooldown(2), name(2), rank(2), rankMax(2) | model, modifiers, beginTargets | VA· | 2 | — | `V:Units/Necrons/DestroyerLord.xml:158` |
| `bloodyCrusade` | name(2), levelUpPriority(2), passive(2), rank(2), rankMax(2) | beginTargets | VA· | 2 | — | `V:Units/Necrons/DestroyerLord.xml:194` |
| `destructionProtocols` | name(2), levelUpPriority(2), passive(2), rank(2), rankMax(2) | beginTargets | VA· | 2 | — | `V:Units/Necrons/DestroyerLord.xml:215` |
| `reaper` | cooldown(2), requiredActionPoints(2), consumedActionPoints(2), consumedMovement(2), elite(2), levelUpPriority(2), name(2), rank(2), +1 | model, beginTargets | VA· | 2 | — | `V:Units/Necrons/DestroyerLord.xml:236` |
| `resurrectionOrb` | cooldown(2), levelUpPriority(2), name(2), rank(2), rankMax(2) | model, beginTargets | VA· | 2 | — | `V:Units/Necrons/Cryptek.xml:156` |
| `chronometron` | cooldown(2), levelUpPriority(2), name(2), rank(2), rankMax(2) | model, beginTargets | VA· | 2 | — | `V:Units/Necrons/Cryptek.xml:187` |
| `mindshackleScarabs` | cooldown(2), name(2), rank(2), rankMax(2) | model, beginTargets | VA· | 2 | — | `V:Units/Necrons/Cryptek.xml:217` |
| `solarPulse` | cooldown(2), elite(2), levelUpPriority(2), name(2), rank(2), rankMax(2) | model, beginTargets | VA· | 2 | — | `V:Units/Necrons/Cryptek.xml:251` |
| `voidStrike` | cooldown(2), name(2), rank(2), rankMax(2), weaponSlotName(2) | model, modifiers | VA· | 2 | — | `V:Units/Necrons/Lord.xml:169` |
| `defensiveProtocols` | cooldown(2), levelUpPriority(2), name(2), rank(2), rankMax(2), requiredActionPoints(2), consumedActionPoints(2), consumedMovement(2) | model, beginTargets | VA· | 2 | — | `V:Units/Necrons/Lord.xml:185` |
| `royalGuard` | cooldown(2), elite(2), levelUpPriority(2), name(2), rank(2), rankMax(2) | model, beginTargets | VA· | 2 | — | `V:Units/Necrons/Lord.xml:242` |
| `mindControl` | passive(2) | beginTargets | VA· | 2 | — | `V:Units/Neutral/Enslaver.xml:65` |
| `enslavement` | cooldown(2) | model, beginTargets | VA· | 2 | — | `V:Units/Neutral/Enslaver.xml:82` |
| `returnToTheShadows` | cooldown(2), consumedActionPoints(2), consumedMovement(2), requiredActionPoints(2) | model, beginTargets | VA· | 2 | — | `V:Units/Neutral/NeophyteHybrid.xml:82` |
| `spawnUnits` | unit(2), icon(2), cooldown(2), cooldownRemaining(2), cooldownScalesWithPace(2), countMax(2), visible(2) | — | VA· | 2 | — | `V:Units/Neutral/CatachanDevilLair.xml:35` |
| `splinteredGenius` | cooldown(2), consumedActionPoints(2), consumedMovement(2), name(2), elite(2), rank(2), rankMax(2), requiredActionPoints(2), +1 | model, conditions, beginTargets | V·D | 2 | — | `V:Units/Drukhari/Archon.xml:284` |
| `fadeAway` | cooldown(2), consumedMovement(2), requiredMovement(2), name(2), requiredActionPoints(2) | model, modifiers | VA· | 2 | — | `V:Units/Drukhari/Mandrake.xml:171` |
| `ichorBlood` | cooldown(2), name(2), rank(2), rankMax(2), requiredActionPoints(2), consumedActionPoints(2), consumedMovement(2) | model, beginTargets | VA· | 2 | — | `V:Units/ChaosSpaceMarines/ChaosLord.xml:138` |
| `exaltedStrike` | cooldown(2), elite(2), levelUpPriority(2), name(2), rank(2), rankMax(2), weaponSlotName(2) | model, modifiers, beginTargets | VA· | 2 | — | `V:Units/ChaosSpaceMarines/ChaosLord.xml:205` |
| `infernalFusillade` | cooldown(2), name(2), consumedActionPoints(2), consumedMovement(2), requiredActionPoints(2) | model, beginTargets | VA· | 2 | — | `V:Units/ChaosSpaceMarines/RubricMarine.xml:91` |
| `hiveCommander` | consumedActionPoints(2), consumedMovement(2), cooldown(2), elite(2), name(2), rank(2), rankMax(2), requiredActionPoints(2) | model, beginTargets | VA· | 2 | — | `V:Units/Tyranids/HiveTyrant.xml:322` |
| `exploitWeaknesses` | consumedActionPoints(2), consumedMovement(2), cooldown(2), elite(2), name(2), rank(2), rankMax(2), requiredActionPoints(2) | model, beginTargets | VA· | 2 | — | `V:Units/Tyranids/TyranidPrime.xml:202` |
| `catalyst` | cooldown(2), name(2), rank(2), rankMax(2), icon(1) | model, beginTargets | V·D | 2 | — | `V:Units/Tyranids/Tervigon.xml:214` |
| `massIncubation` | cooldown(2), elite(2), name(2), rank(2), rankMax(2), consumedActionPoints(1), consumedMovement(1), levelUpPriority(1) | model, beginTargets | VA· | 2 | — | `V:Units/Tyranids/Tervigon.xml:278` |
| `consumeTile` | icon(2), name(2), costScalesWithPace(2) | model, modifiers, beginTargets | VA· | 2 | — | `V:Units/Tyranids/Malanthrope.xml:119` |
| `graspingTail` | cooldown(2), name(2) | model, beginTargets | VA· | 2 | — | `V:Units/Tyranids/Malanthrope.xml:173` |
| `singularPurpose` | cooldown(2), consumedActionPoints(2), consumedMovement(2), requiredActionPoints(2), name(2), icon(2) | model, beginTargets | VA· | 2 | — | `V:Units/Tyranids/NornEmissary.xml:167` |
| `rapaciousHunger` | consumedActionPoints(2), consumedMovement(2), cooldown(2), name(2), requiredActionPoints(2) | model, beginTargets | VA· | 2 | — | `V:Units/Tyranids/Haruspex.xml:127` |
| `poweredBolas` | consumedActionPoints(2), consumedMovement(2), requiredActionPoints(2), cooldown(1), charges(1) | model, beginTargets | V·· | 2 | — | `V:Items/ManCatcher.xml:4` |
| `subvertCity` | cooldown(1), name(1) | model, beginTargets | V·· | 1 | — | `V:Factions/Tau.xml:351` |
| `transcendentBliss` | cooldown(1), durationInSeconds(1), interfaceSound(1), name(1), requiredUpgrade(1) | modifiers, actorModifiers | V·· | 1 | — | `V:Cities/Eldar.xml:33` |
| `senseOfStone` | cooldown(1), levelUpPriority(1), rank(1), rankMax(1), requiredActionPoints(1), consumedActionPoints(1), consumedMovement(1), name(1) | model, beginTargets, sharedCooldowns | V·· | 1 | — | `V:Units/Tau/Ethereal.xml:217` |
| `stormOfFire` | cooldown(1), levelUpPriority(1), rank(1), rankMax(1), requiredActionPoints(1), consumedActionPoints(1), consumedMovement(1), name(1) | model, beginTargets, sharedCooldowns | V·· | 1 | — | `V:Units/Tau/Ethereal.xml:257` |
| `zephyrsGrace` | cooldown(1), elite(1), levelUpPriority(1), rank(1), rankMax(1), name(1) | model, beginTargets | V·· | 1 | — | `V:Units/Tau/Ethereal.xml:331` |
| `attackSquig` | levelUpPriority(1), rank(1), rankMax(1), weaponSlotName(1) | modifiers | V·· | 1 | — | `V:Units/Orks/Warboss.xml:138` |
| `bigBoss` | name(1), passive(1), rank(1), rankMax(1), levelUpPriority(1) | beginTargets | V·· | 1 | — | `V:Units/Orks/Warboss.xml:150` |
| `bustHeads` | cooldown(1), name(1), rank(1), rankMax(1), requiredActionPoints(1), consumedActionPoints(1), consumedMovement(1) | model, beginTargets | V·· | 1 | — | `V:Units/Orks/Warboss.xml:168` |
| `channelMentalEmissions` | name(1), levelUpPriority(1), passive(1), rank(1), rankMax(1) | beginTargets | V·· | 1 | — | `V:Units/Orks/Weirdboy.xml:162` |
| `flankSpeed` | consumedActionPoints(1), consumedMovement(1), cooldown(1), name(1), requiredActionPoints(1) | model, beginTargets | V·· | 1 | — | `V:Units/SistersOfBattle/CerastusKnightLancer.xml:113` |
| `deathBeforeDisgrace` | cooldown(1), consumedActionPoints(1), consumedMovement(1), name(1), requiredActionPoints(1), rank(1), rankMax(1) | model, beginTargets | V·· | 1 | — | `V:Units/SistersOfBattle/Canoness.xml:237` |
| `theEmperorsDeliverance` | consumedActionPoints(1), consumedMovement(1), cooldown(1), name(1), requiredActionPoints(1) | model, modifiers, conditions, beginTargets | V·· | 1 | — | `V:Units/SistersOfBattle/Seraphim.xml:145` |
| `agile` | name(1), consumedMovement(1), cooldown(1), consumedActionPoints(1), requiredActionPoints(1) | model, beginTargets | V·· | 1 | — | `V:Units/SistersOfBattle/LightningFighter.xml:77` |
| `verseOfHolyPiety` | cooldown(1), consumedActionPoints(1), consumedMovement(1), name(1), requiredActionPoints(1), rank(1), rankMax(1) | model, beginTargets | V·· | 1 | — | `V:Units/SistersOfBattle/Dialogus.xml:175` |
| `catechismOfRepugnance` | cooldown(1), consumedActionPoints(1), consumedMovement(1), name(1), requiredActionPoints(1), rank(1), rankMax(1) | model, beginTargets | V·· | 1 | — | `V:Units/SistersOfBattle/Dialogus.xml:229` |
| `warHymn` | cooldown(1), elite(1), name(1), consumedMovement(1), consumedActionPoints(1), requiredActionPoints(1), levelUpPriority(1), rank(1), +1 | model, beginTargets | V·· | 1 | — | `V:Units/SistersOfBattle/Dialogus.xml:282` |
| `dataBlessedAutosermon` | cooldown(1), consumedActionPoints(1), consumedMovement(1), elite(1), levelUpPriority(1), name(1), rank(1), rankMax(1), +1 | model, beginTargets | V·· | 1 | — | `V:Units/AdeptusMechanicus/TechPriestManipulus.xml:230` |
| `wrathOfMars` | cooldown(1), name(1), rank(1), rankMax(1), requiredActionPoints(1), consumedActionPoints(1), consumedMovement(1) | model, beginTargets | V·· | 1 | — | `V:Units/AdeptusMechanicus/TechPriestDominus.xml:175` |
| `controlEdict` | cooldown(1), name(1), rank(1), rankMax(1) | model, beginTargets | V·· | 1 | — | `V:Units/AdeptusMechanicus/SkitariiMarshal.xml:91` |
| `willOfAsuryan` | cooldown(1), consumedActionPoints(1), consumedMovement(1), name(1), rank(1), rankMax(1), requiredActionPoints(1) | model, beginTargets | V·· | 1 | — | `V:Units/Eldar/FarseerSkyrunner.xml:246` |
| `deedsOfGlory` | passive(1), levelUpPriority(1), rank(1), rankMax(1) | beginTargets | V·· | 1 | — | `V:Units/SpaceMarines/Captain.xml:172` |
| `dogmaAstrates` | passive(1), levelUpPriority(1), rank(1), rankMax(1) | beginTargets | V·· | 1 | — | `V:Units/SpaceMarines/Chaplain.xml:173` |
| `dynasty` | name(1), levelUpPriority(1), passive(1), rank(1), rankMax(1) | beginTargets | V·· | 1 | — | `V:Units/Necrons/Lord.xml:221` |
| `ancientEvil` | cooldown(1), consumedActionPoints(1), consumedMovement(1), name(1), rank(1), rankMax(1), requiredActionPoints(1) | model, beginTargets | V·· | 1 | — | `V:Units/Drukhari/Archon.xml:218` |
| `soulHarvest` | cooldown(1), consumedActionPoints(1), consumedMovement(1), name(1), rank(1), rankMax(1), requiredActionPoints(1) | model, beginTargets | V·· | 1 | — | `V:Units/Drukhari/Archon.xml:251` |
| `bloodDancer` | cooldown(1), consumedActionPoints(1), consumedMovement(1), name(1), rank(1), rankMax(1), requiredActionPoints(1) | model, beginTargets | V·· | 1 | — | `V:Units/Drukhari/Succubus.xml:175` |
| `destroyerBlades` | cooldown(1), weaponSlotName(1), visible(1) | model | V·· | 1 | — | `V:Units/ChaosSpaceMarines/ChaosRhino.xml:134` |
| `diffusionField` | cooldown(1), consumedActionPoints(1), consumedMovement(1), name(1), requiredActionPoints(1) | model, beginTargets | V·· | 1 | — | `V:Units/Tyranids/Maleceptor.xml:167` |
| `onslaught` | consumedActionPoints(1), consumedMovement(1), cooldown(1), name(1), rank(1), rankMax(1), requiredActionPoints(1) | model, beginTargets | V·· | 1 | — | `V:Units/Tyranids/HiveTyrant.xml:260` |
| `blindGrenade` | charges(1), consumedActionPoints(1), consumedMovement(1), requiredActionPoints(1) | model, beginTargets | V·· | 1 | — | `V:Items/BlindGrenade.xml:4` |
| `forbiddenKnowledge` | charges(1), consumedActionPoints(1), consumedMovement(1), requiredActionPoints(1) | model, beginTargets | V·· | 1 | — | `V:Items/ForbiddenKnowledge.xml:4` |
| `blightGrenade` | charges(1), consumedActionPoints(1), consumedMovement(1), requiredActionPoints(1) | model, beginTargets | V·· | 1 | — | `V:Items/BlightGrenade.xml:4` |
| `combatStimulant` | charges(1), consumedActionPoints(1), consumedMovement(1), requiredActionPoints(1) | model, beginTargets | V·· | 1 | — | `V:Items/CombatStimulant.xml:4` |
| `dimensionalKey` | cooldown(1) | model | V·· | 1 | — | `V:Items/DimensionalKey.xml:4` |
| `jokaeroDigitalWeapon` | consumedActionPoints(1), consumedMovement(1), cooldown(1), icon(1), requiredActionPoints(1) | model, beginTargets | V·· | 1 | — | `V:Items/JokaeroDigitalWeapon.xml` |
| `uncreatorGauntlet` | consumedActionPoints(1), consumedMovement(1), cooldown(1), icon(1), requiredActionPoints(1) | model, beginTargets | V·· | 1 | — | `V:Items/UncreatorGauntlet.xml` |
| `stunGrenade` | charges(1), consumedActionPoints(1), consumedMovement(1), icon(1), requiredActionPoints(1) | model, beginTargets | V·· | 1 | — | `V:Items/StunGrenade.xml:4` |
| `laurelsOfCommand` | cooldown(1), consumedActionPoints(1), consumedMovement(1), icon(1), requiredActionPoints(1) | model, beginTargets | V·· | 1 | — | `V:Items/LaurelsOfCommand.xml:4` |
| `faolchusWing` | cooldown(1), consumedMovement(1) | model, beginTargets | V·· | 1 | — | `V:Items/FaolchusWing.xml:4` |
| `temporaryShield` | charges(1), consumedActionPoints(1), consumedMovement(1), requiredActionPoints(1) | model, beginTargets | V·· | 1 | — | `V:Items/TemporaryShield.xml:4` |