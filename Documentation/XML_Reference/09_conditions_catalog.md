# Каталог условий (`<conditions>`)

> Сгенерировано `Documentation/tools/build_catalogs.py` (2026-12-01, HEAD `8ccd4aa`). Вручную не править. Пояснения — в `tools/gloss.json`. Правила — `../DOC_RULES.md`.

Колонка «Где»: V — оригинал игры, A — AllInOne, D — Chaos Demons Rework; `·` — нет в этом источнике. Число в скобках у атрибута — сколько раз он встречается. Примеры: `V:`/`A:`/`D:` + путь внутри `World/` соответствующего пакета + номер строки. Если путь или строка изменились, ищите тег в указанном XML-контексте. Образцами правильности служат только V и A. Метки в «Назначении» — по `../DOC_RULES.md`, §2.
Учитываются только файлы `.xml` под `World/` в V+A+D, которые разбирает строгий парсер. Файлы `.xml.ext` и ошибки разбора в подсчёт не входят.

Запись `unit/allied` = тег `<allied/>` внутри `<unit>` внутри `<conditions>`.

| Условие | Атрибуты | Дочерние | Где | Всего | Назначение | Пример |
|---|---|---|---|---:|---|---|
| `building/energy` | greater(7) | — | VAD | 7 | — | `V:Traits/AdeptusMechanicus/LucianSpecialisation.xml:10` |
| `building/food` | greater(6) | — | VA· | 6 | — | `V:Traits/AdeptusMechanicus/LucianSpecialisation.xml:11` |
| `building/growth` | greater(20) | — | V·· | 20 | — | `V:Traits/Drukhari/CorsairOutposts.xml:11` |
| `building/influence` | greater(7) | — | VAD | 7 | — | `V:Traits/AdeptusMechanicus/FidorumVossPrime.xml:7` |
| `building/loyalty` | greater(19) | — | VA· | 19 | — | `V:Traits/AdeptusMechanicus/IconsOfTheOmnissiah.xml:7` |
| `building/noTrait` | name(10) | — | VA· | 10 | — | `V:Traits/AdeptusMechanicus/LucianSpecialisation.xml:7` |
| `building/ore` | greater(7) | — | VAD | 7 | — | `V:Traits/AdeptusMechanicus/LucianSpecialisation.xml:14` |
| `building/populationLimit` | greater(2) | — | VA· | 2 | — | `V:Traits/Orks/CityPopulationLimit.xml:7` |
| `building/production` | greater(6) | — | VA· | 6 | — | `V:Traits/AdeptusMechanicus/LucianSpecialisation.xml:15` |
| `building/research` | greater(8) | — | VA· | 8 | — | `V:Traits/AdeptusMechanicus/AdjacencyIntegration.xml:7` |
| `building/trait` | name(2) | — | V·· | 2 | — | `V:Traits/Tau/SubvertCity.xml:7` |
| `building/type` | name(254) | — | VAD | 254 | — | `V:Traits/AstraMilitarumAircraftProductionEdict.xml:7` |
| `encounter/opponent` | match(32) | trait, noTrait, noAttacking, attacking, faction | VAD | 130 | — | `V:Traits/AversionToLight.xml:8` |
| `encounter/opponentTile` | — | land | V·D | 4 | — | `V:Traits/ChaosSpaceMarines/Possession.xml:10` |
| `encounter/self` | — | attacking, allied, destroyed, faction, firingMeleeWeapons | VA· | 24 | — | `V:Traits/Blinding.xml:7` |
| `encounter/weapon` | match(2) | noTrait, trait, additionalMembersHit | V·· | 7 | — | `V:Traits/AversionToLight.xml:11` |
| `player/aiControlled` | — | — | ··D | 47 | — | `D:Traits/Reinforcements_MT/MeleeHero.xml:6` |
| `player/faction` | name(37) | — | VA· | 37 | — | `V:Factions/Drukhari.xml:354` |
| `player/influence` | greater(10), less(10) | — | V·· | 20 | — | `V:Traits/Drukhari/BetrayalCulture.xml:7` |
| `player/noFaction` | name(17) | — | VA· | 17 | — | `V:Features/Forest.xml:24` |
| `player/noTrait` | name(42) | — | VA· | 42 | — | `V:Factions/SistersOfBattle.xml:398` |
| `player/notAIControlled` | — | — | ··D | 28 | — | `D:Units/ChaosDaemons_MT/BeastOfNurgle.xml:60` |
| `player/outposts` | equal(19), greater(1) | — | V·· | 20 | — | `V:Traits/Drukhari/CorsairOutposts.xml:7` |
| `player/trait` | name(14) | — | VA· | 14 | — | `V:Factions/SistersOfBattle.xml:421` |
| `player/upgrade` | name(100) | — | VAD | 100 | — | `V:Factions/SistersOfBattle.xml:397` |
| `quests/completed` | name(110) | — | VA· | 110 | — | `V:Factions/AdeptusMechanicus.xml:79` |
| `tile/affiliatedCity` | — | — | VA· | 5 | — | `V:Factions/AdeptusMechanicus.xml:420` |
| `tile/feature` | name(22) | — | VAD | 22 | — | `V:Traits/ForestStealth.xml:7` |
| `tile/land` | — | — | VAD | 59 | — | `V:Factions/Drukhari.xml:434` |
| `tile/noEnemyCity` | — | — | VAD | 251 | — | `V:Factions/Drukhari.xml:435` |
| `tile/noEnemyPlayer` | — | — | VA· | 2 | — | `V:Units/Tyranids/Malanthrope.xml:143` |
| `tile/noEnemyUnit` | — | — | VA· | 6 | — | `V:Units/SpaceMarines/ScoutBiker.xml:197` |
| `tile/noFeature` | name(3227) | — | VAD | 3227 | — | `V:Factions/Drukhari.xml:437` |
| `tile/noFeatureCategory` | name(58) | — | VAD | 58 | — | `V:Factions/Drukhari.xml:432` |
| `tile/noUnit` | — | — | VAD | 140 | — | `V:Factions/Drukhari.xml:436` |
| `unit/actionPoints` | greater(4), equal(3) | — | VAD | 7 | — | `V:Traits/SistersOfBattle/KeepersOfTheFaith.xml:7` |
| `unit/affiliate` | — | — | VAD | 16 | Условие в `Factions/*.xml`; смысл не выяснен. Записи об обновлениях упоминают условие «юнит того же игрока» без названия тега [ВИКИ]; связь с `affiliate` не проверена [НЕ ПРОВЕРЕНО] | `V:Factions/AdeptusMechanicus.xml:207` |
| `unit/allied` | — | — | VAD | 377 | Цель — союзник [ВИКИ] | `V:Factions/ChaosSpaceMarines.xml:301` |
| `unit/attackedThisTurn` | — | — | VA· | 3 | — | `V:Units/Drukhari/Cronos.xml:158` |
| `unit/cargoSlotsTaken` | equal(2), greater(1) | — | V·· | 3 | — | `V:Traits/MannedWeapon.xml:7` |
| `unit/cooldownAction` | name(39) | — | VA· | 39 | — | `V:Traits/SistersOfBattle/DenunciaOratory.xml:9` |
| `unit/damaged` | — | — | VAD | 142 | — | `V:Items/RecoveryPackage.xml:15` |
| `unit/damagedThisTurn` | — | — | VA· | 2 | — | `V:Traits/Tyranids/AdaptiveBiology.xml:7` |
| `unit/destroyed` | — | — | VAD | 7 | — | `V:Traits/Necrons/VengeanceOfTheEnchained.xml:7` |
| `unit/enemy` | — | — | VAD | 201 | Цель — противник [ВИКИ] | `V:Factions/AdeptusMechanicus.xml:458` |
| `unit/enemyMajorityInRange` | range(4) | — | VAD | 4 | — | `V:Traits/Rampage.xml:7` |
| `unit/faction` | name(168) | — | VAD | 168 | — | `V:Factions/ChaosSpaceMarines.xml:302` |
| `unit/hitpointsFraction` | less(5), greater(2), equal(1) | — | VAD | 8 | — | `V:Traits/AntiGravUpwash.xml:7` |
| `unit/level` | greater(22) | — | V·D | 22 | — | `V:Traits/Drukhari/PowerFromPain.xml:7` |
| `unit/missingBoonOfChaos` | — | — | VA· | 2 | — | `V:Units/ChaosSpaceMarines/DaemonPrince.xml:165` |
| `unit/morale` | greater(181), less(2) | — | VAD | 183 | — | `V:Units/Neutral/Enslaver.xml:92` |
| `unit/moraleMax` | greater(4) | — | VA· | 4 | — | `V:Factions/Tau.xml:334` |
| `unit/movedThisTurn` | — | — | V·D | 7 | — | `V:Traits/HeavyWeapon.xml:7` |
| `unit/movement` | greater(10), equal(1) | — | VAD | 11 | — | `V:Traits/Ordnance.xml:7` |
| `unit/movementMax` | greater(1) | — | V·· | 1 | — | `V:Traits/Ordnance.xml:8` |
| `unit/noCooldownAction` | name(2) | — | V·· | 2 | — | `V:Traits/Eldar/SerpentShield.xml:9` |
| `unit/noFaction` | name(14) | — | V·D | 14 | — | `V:Traits/ChaosSpaceMarines/MalevolentLocus.xml:8` |
| `unit/noTrait` | name(870) | — | VAD | 870 | — | `V:Factions/ChaosSpaceMarines.xml:303` |
| `unit/noType` | name(6) | — | ·AD | 6 | — | `A:Traits/Tyranids/AlphaWarrior.xml:21` |
| `unit/notAttackedThisTurn` | — | — | VAD | 102 | — | `V:Units/AdeptusMechanicus/ArchaeopterStratoraptor.xml:95` |
| `unit/notMovedThisTurn` | — | — | VA· | 11 | — | `V:Traits/LowPower.xml:7` |
| `unit/overwatching` | — | — | VA· | 8 | — | `V:Traits/CultAmbush.xml:7` |
| `unit/supportSystemSlots` | greater(30) | — | VA· | 30 | — | `V:Factions/Tau.xml:510` |
| `unit/token` | name(4) | — | VA· | 4 | — | `V:Factions/AdeptusMechanicus.xml:262` |
| `unit/trait` | name(715) | — | VAD | 715 | — | `V:Factions/AdeptusMechanicus.xml:493` |
| `unit/transport` | — | — | V·· | 1 | — | `V:Traits/Drukhari/RaidersTacticsHealingRate.xml:7` |
| `unit/type` | name(122) | — | VAD | 122 | — | `V:Factions/Drukhari.xml:357` |
| `unit/unitsInRange` | count(95), range(95) | trait, allied, noTrait, type, enemy | VAD | 95 | Считает юнитов в радиусе `range`, подходящих под дочерние фильтры; `count` — порог [ОБРАЗЕЦ]. В расчёте найма для юнита вне карты вызвал вылет [ТЕСТ]. Фильтр «тот же владелец» внутри не найден [НЕ ПРОВЕРЕНО] | `V:Traits/ConvergentTargeting.xml:7` |
| `weapon/additionalMembersHit` | equal(1), greater(1) | — | V·· | 2 | — | `V:Traits/RepulsorGrid.xml:14` |
| `weapon/noTrait` | name(11) | — | V·D | 11 | — | `V:Traits/GetsHot.xml:7` |
| `weapon/trait` | name(29) | — | VAD | 29 | — | `V:Traits/BolterDrill.xml:7` |
| `weapon/type` | name(25) | — | VAD | 25 | — | `V:Traits/ChaosSpaceMarines/MultiLeggedTerror.xml:7` |
