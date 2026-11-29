# Каталог условий (`<conditions>`)

Колонка «Где»: V — оригинал игры, A — AllInOne, D — Chaos Demons Rework; `·` — нет в этом источнике. Число в скобках у атрибута — сколько раз он встречается. Примеры: `V:`/`A:`/`D:` + путь внутри `World/` соответствующего пакета + номер строки.

Запись `unit/allied` = тег `<allied/>` внутри `<unit>` внутри `<conditions>`. Условия внутри одного блока `<unit>`/`<tile>` и т.д. объединяются по «И» (подтверждено примерами с несколькими условиями подряд; атрибут `match` у некоторых блоков меняет режим, см. `03_conditions.md`).

| Условие | Атрибуты | Дочерние | Где | Всего | Назначение | Пример |
|---|---|---|---|---:|---|---|
| `building/energy` | greater(7) | — | VAD | 7 | — | `V:Traits/AdeptusMechanicus/LucianSpecialisation.xml:10` |
| `building/food` | greater(6) | — | VA· | 6 | — | `V:Traits/AdeptusMechanicus/LucianSpecialisation.xml:11` |
| `building/growth` | greater(20) | — | V·· | 20 | — | `V:Traits/Drukhari/CorsairOutposts.xml:11` |
| `building/influence` | greater(7) | — | VAD | 7 | — | `V:Traits/AdeptusMechanicus/LucianSpecialisation.xml:12` |
| `building/loyalty` | greater(19) | — | VA· | 19 | — | `V:Traits/Orks/CityLoyalty.xml:7` |
| `building/noTrait` | name(10) | — | VA· | 10 | — | `V:Traits/AdeptusMechanicus/LucianSpecialisation.xml:7` |
| `building/ore` | greater(7) | — | VAD | 7 | — | `V:Traits/AdeptusMechanicus/LucianSpecialisation.xml:14` |
| `building/populationLimit` | greater(2) | — | VA· | 2 | — | `V:Traits/Orks/CityPopulationLimit.xml:7` |
| `building/production` | greater(6) | — | VA· | 6 | — | `V:Traits/AdeptusMechanicus/LucianSpecialisation.xml:15` |
| `building/research` | greater(8) | — | VA· | 8 | — | `V:Traits/Orks/CityResearch.xml:7` |
| `building/trait` | name(2) | — | V·· | 2 | — | `V:Traits/Tau/SubvertCity.xml:2` |
| `building/type` | name(244) | — | VAD | 244 | — | `V:Traits/AstraMilitarumAircraftProductionEdict.xml:7` |
| `encounter/opponent` | match(32) | trait, noTrait, noAttacking, attacking, faction | VAD | 130 | — | `V:Traits/Deathshriek.xml:12` |
| `encounter/opponentTile` | — | land | V·D | 4 | — | `V:Traits/ChaosSpaceMarines/Possession.xml:10` |
| `encounter/self` | — | attacking, destroyed, allied, faction, firingMeleeWeapons | VA· | 24 | — | `V:Traits/Deathshriek.xml:9` |
| `encounter/weapon` | match(2) | noTrait, trait, additionalMembersHit | V·· | 7 | — | `V:Traits/AversionToLight.xml:11` |
| `player/aiControlled` | — | — | ··D | 46 | Игрок управляется ИИ | `D:Units/ChaosDaemons_MT/SoulGrinderNurgle.xml:50` |
| `player/faction` | name(37) | — | VA· | 37 | Игрок играет за фракцию `name` | `V:Factions/Eldar.xml:2` |
| `player/influence` | less(10), greater(10) | — | V·· | 20 | — | `V:Traits/Drukhari/BetrayalCulture.xml:7` |
| `player/noFaction` | name(17) | — | VA· | 17 | — | `V:Units/AdeptusMechanicus/CyberneticaDatasmith.xml:172` |
| `player/noTrait` | name(42) | — | VA· | 42 | У игрока нет трейта `name` | `V:Factions/SistersOfBattle.xml:398` |
| `player/notAIControlled` | — | — | ··D | 27 | Игрок — человек | `D:Units/ChaosDaemons_MT/SoulGrinderNurgle.xml:59` |
| `player/outposts` | equal(19), greater(1) | — | V·· | 20 | — | `V:Traits/Drukhari/CorsairOutposts.xml:7` |
| `player/trait` | name(14) | — | VA· | 14 | У игрока есть трейт `name` | `V:Factions/SistersOfBattle.xml:409` |
| `player/upgrade` | name(100) | — | VAD | 100 | Игрок изучил технологию `name` | `V:Factions/SistersOfBattle.xml:397` |
| `quests/completed` | name(110) | — | VA· | 110 | — | `V:Factions/Necrons.xml:85` |
| `tile/affiliatedCity` | — | — | VA· | 5 | — | `V:Factions/AdeptusMechanicus.xml:420` |
| `tile/feature` | name(218) | — | VAD | 218 | На клетке есть Feature `name` | `V:Units/Necrons/CanoptekSpyder.xml:150` |
| `tile/land` | — | — | VAD | 58 | Клетка — суша | `V:Factions/SpaceMarines.xml:334` |
| `tile/noEnemyCity` | — | — | VAD | 247 | Клетка не принадлежит вражескому городу | `V:Factions/SpaceMarines.xml:335` |
| `tile/noEnemyPlayer` | — | — | VA· | 2 | — | `V:Units/Tyranids/Malanthrope.xml:143` |
| `tile/noEnemyUnit` | — | — | VA· | 6 | — | `V:Units/SpaceMarines/ScoutBiker.xml:197` |
| `tile/noFeature` | name(5478) | — | VAD | 5478 | На клетке нет Feature `name` | `V:Factions/SpaceMarines.xml:337` |
| `tile/noFeatureCategory` | name(58) | — | VAD | 58 | — | `V:Factions/SpaceMarines.xml:332` |
| `tile/noUnit` | — | — | VAD | 139 | Клетка свободна от юнитов | `V:Factions/SpaceMarines.xml:336` |
| `unit/actionPoints` | greater(4), equal(3) | — | VAD | 7 | — | `V:Units/SistersOfBattle/CelestianSacresant.xml:126` |
| `unit/affiliate` | — | — | VAD | 16 | — | `V:Factions/AdeptusMechanicus.xml:207` |
| `unit/allied` | — | — | VAD | 378 | Условие союзности цели | `V:Factions/ChaosSpaceMarines.xml:301` |
| `unit/attackedThisTurn` | — | — | VA· | 3 | Юнит атаковал в этом ходу | `V:Units/Drukhari/Cronos.xml:158` |
| `unit/cargoSlotsTaken` | equal(2), greater(1) | — | V·· | 3 | — | `V:Traits/MannedWeapon.xml:7` |
| `unit/cooldownAction` | name(39) | — | VA· | 39 | Способность `name` на перезарядке | `V:Units/SistersOfBattle/Dialogus.xml:193` |
| `unit/damaged` | — | — | VAD | 142 | — | `V:Units/Tau/BuilderDrone.xml:114` |
| `unit/damagedThisTurn` | — | — | VA· | 2 | Юнит получил урон в этом ходу (образец BloodRage) | `V:Traits/Tyranids/AdaptiveBiology.xml:7` |
| `unit/destroyed` | — | — | VA· | 5 | — | `V:Units/AstraMilitarum/LordCommissar.xml:257` |
| `unit/enemy` | — | — | VAD | 197 | Условие вражеской цели | `V:Factions/SpaceMarines.xml:417` |
| `unit/enemyMajorityInRange` | range(4) | — | VAD | 4 | — | `V:Traits/Rampage.xml:7` |
| `unit/faction` | name(159) | — | VAD | 159 | Юнит фракции `name` | `V:Factions/ChaosSpaceMarines.xml:2` |
| `unit/hitpointsFraction` | less(5), greater(2), equal(1) | — | VAD | 8 | — | `V:Units/ChaosSpaceMarines/ChaosLord.xml:231` |
| `unit/level` | greater(22) | — | V·D | 22 | — | `V:Traits/Drukhari/PowerFromPain.xml:7` |
| `unit/missingBoonOfChaos` | — | — | VA· | 2 | — | `V:Units/ChaosSpaceMarines/DaemonPrince.xml:165` |
| `unit/morale` | greater(177), less(2) | — | VAD | 179 | — | `V:Units/Neutral/Enslaver.xml:92` |
| `unit/moraleMax` | greater(4) | — | VA· | 4 | — | `V:Factions/Tau.xml:334` |
| `unit/movedThisTurn` | — | — | V·D | 7 | Юнит двигался в этом ходу | `V:Traits/HighPower.xml:7` |
| `unit/movement` | greater(10), equal(1) | — | VAD | 11 | — | `V:Units/AstraMilitarum/TankCommander.xml:149` |
| `unit/movementMax` | greater(1) | — | V·· | 1 | — | `V:Traits/Ordnance.xml:8` |
| `unit/noCooldownAction` | name(2) | — | V·· | 2 | Способность `name` не на перезарядке | `V:Traits/SistersOfBattle/MiraculousIntervention.xml:7` |
| `unit/noFaction` | name(6) | — | V·D | 6 | Юнит не фракции `name` | `V:Traits/ChaosSpaceMarines/MalevolentLocus.xml:8` |
| `unit/noTrait` | name(870) | — | VAD | 870 | У юнита нет трейта `name` | `V:Factions/ChaosSpaceMarines.xml:303` |
| `unit/noType` | name(6) | — | ·AD | 6 | Юнит не указанного типа | `A:Traits/Tyranids/AlphaWarrior.xml:21` |
| `unit/notAttackedThisTurn` | — | — | VAD | 102 | Юнит не атаковал в этом ходу | `V:Units/Tau/Piranha.xml:131` |
| `unit/notMovedThisTurn` | — | — | VA· | 11 | Юнит не двигался в этом ходу | `V:Traits/LowPower.xml:7` |
| `unit/overwatching` | — | — | VA· | 8 | — | `V:Traits/CultAmbush.xml:7` |
| `unit/supportSystemSlots` | greater(30) | — | VA· | 30 | — | `V:Factions/Tau.xml:510` |
| `unit/token` | name(4) | — | VA· | 4 | — | `V:Factions/AdeptusMechanicus.xml:262` |
| `unit/trait` | name(704) | — | VAD | 704 | У юнита есть трейт `name` | `V:Factions/AdeptusMechanicus.xml:493` |
| `unit/transport` | — | — | V·· | 1 | — | `V:Traits/Drukhari/RaidersTacticsHealingRate.xml:7` |
| `unit/type` | name(124) | — | VAD | 124 | Юнит указанного типа | `V:Factions/Eldar.xml:310` |
| `unit/unitsInRange` | count(95), range(95) | trait, allied, noTrait, type, enemy | VAD | 95 | Считает юнитов в радиусе `range`, подходящих под дочерние фильтры; `count` — порог. Не подтверждено, что внутри есть фильтр «тот же владелец»; при расчёте стоимости найма для юнита вне карты вызывал вылет (по разбору лога в чате) | `V:Traits/Outflank.xml:7` |
| `weapon/additionalMembersHit` | equal(1), greater(1) | — | V·· | 2 | — | `V:Traits/RepulsorGrid.xml:14` |
| `weapon/noTrait` | name(11) | — | V·D | 11 | — | `V:Traits/Template.xml:12` |
| `weapon/trait` | name(29) | — | VAD | 29 | — | `V:Units/SistersOfBattle/Dialogus.xml:154` |
| `weapon/type` | name(25) | — | VAD | 25 | — | `V:Units/Tau/PulseAcceleratorDrone.xml:82` |