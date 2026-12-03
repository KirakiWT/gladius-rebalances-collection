# Каталог условий (`<conditions>`)

> Сгенерировано `tools/build_catalogs.py` (HEAD `92df7c0`), вручную не править. Легенда и пути слоёв — `README.md` этой папки.

Запись `unit/allied` = тег `<allied/>` внутри `<unit>` внутри `<conditions>`.

| Условие | Атрибуты | Дочерние | Где | Всего | Назначение | Пример |
|---|---|---|---|---:|---|---|
| `building/energy` | greater | — | VAD | 7 | — | `V:Traits/AdeptusMechanicus/LucianSpecialisation.xml:10` |
| `building/food` | greater | — | VA· | 6 | — | `V:Traits/AdeptusMechanicus/LucianSpecialisation.xml:11` |
| `building/growth` | greater | — | V·· | 20 | — | `V:Traits/Drukhari/CorsairOutposts.xml:11` |
| `building/influence` | greater | — | VAD | 7 | — | `V:Traits/AdeptusMechanicus/FidorumVossPrime.xml:7` |
| `building/loyalty` | greater | — | VA· | 19 | — | `V:Traits/AdeptusMechanicus/IconsOfTheOmnissiah.xml:7` |
| `building/noTrait` | name | — | VA· | 10 | — | `V:Traits/AdeptusMechanicus/LucianSpecialisation.xml:7` |
| `building/ore` | greater | — | VAD | 7 | — | `V:Traits/AdeptusMechanicus/LucianSpecialisation.xml:14` |
| `building/populationLimit` | greater | — | VA· | 2 | — | `V:Traits/Orks/CityPopulationLimit.xml:7` |
| `building/production` | greater | — | VA· | 6 | — | `V:Traits/AdeptusMechanicus/LucianSpecialisation.xml:15` |
| `building/research` | greater | — | VA· | 8 | — | `V:Traits/AdeptusMechanicus/AdjacencyIntegration.xml:7` |
| `building/trait` | name | — | V·· | 2 | — | `V:Traits/Tau/SubvertCity.xml:7` |
| `building/type` | name | — | VAD | 254 | — | `V:Traits/AstraMilitarumAircraftProductionEdict.xml:7` |
| `encounter/opponent` | match | trait, noTrait, noAttacking, attacking, faction | VAD | 130 | — | `V:Traits/AversionToLight.xml:8` |
| `encounter/opponentTile` | — | land | V·D | 4 | — | `V:Traits/ChaosSpaceMarines/Possession.xml:10` |
| `encounter/self` | — | attacking, allied, destroyed, faction, firingMeleeWeapons | VA· | 24 | — | `V:Traits/Blinding.xml:7` |
| `encounter/weapon` | match | noTrait, trait, additionalMembersHit | V·· | 7 | — | `V:Traits/AversionToLight.xml:11` |
| `player/aiControlled` | — | — | ··D | 48 | — | `D:Traits/Reinforcements_MT/MeleeHero.xml:6` |
| `player/faction` | name | — | VAD | 39 | — | `V:Factions/Drukhari.xml:354` |
| `player/influence` | greater, less | — | V·· | 20 | — | `V:Traits/Drukhari/BetrayalCulture.xml:7` |
| `player/noFaction` | name | — | VA· | 17 | — | `V:Features/Forest.xml:24` |
| `player/noTrait` | name | — | VA· | 42 | — | `V:Factions/SistersOfBattle.xml:398` |
| `player/notAIControlled` | — | — | ··D | 29 | — | `D:Units/ChaosDaemons_MT/BeastOfNurgle.xml:60` |
| `player/outposts` | equal, greater | — | V·· | 20 | — | `V:Traits/Drukhari/CorsairOutposts.xml:7` |
| `player/trait` | name | — | VA· | 14 | — | `V:Factions/SistersOfBattle.xml:421` |
| `player/upgrade` | name | — | VAD | 106 | — | `V:Factions/SistersOfBattle.xml:397` |
| `quests/completed` | name | — | VA· | 110 | — | `V:Factions/AdeptusMechanicus.xml:79` |
| `tile/affiliatedCity` | — | — | VA· | 5 | — | `V:Factions/AdeptusMechanicus.xml:420` |
| `tile/feature` | name | — | VAD | 22 | — | `V:Traits/ForestStealth.xml:7` |
| `tile/land` | — | — | VAD | 57 | — | `V:Factions/Drukhari.xml:434` |
| `tile/noEnemyCity` | — | — | VAD | 254 | — | `V:Factions/Drukhari.xml:435` |
| `tile/noEnemyPlayer` | — | — | VA· | 2 | — | `V:Units/Tyranids/Malanthrope.xml:143` |
| `tile/noEnemyUnit` | — | — | VA· | 6 | — | `V:Units/SpaceMarines/ScoutBiker.xml:197` |
| `tile/noFeature` | name | — | VAD | 3290 | — | `V:Factions/Drukhari.xml:437` |
| `tile/noFeatureCategory` | name | — | VAD | 54 | — | `V:Factions/Drukhari.xml:432` |
| `tile/noUnit` | — | — | VAD | 138 | — | `V:Factions/Drukhari.xml:436` |
| `unit/actionPoints` | greater, equal | — | VAD | 7 | — | `V:Traits/SistersOfBattle/KeepersOfTheFaith.xml:7` |
| `unit/affiliate` | — | — | VAD | 16 | Смысл не выяснен [НЕ ПРОВЕРЕНО] | `V:Factions/AdeptusMechanicus.xml:207` |
| `unit/allied` | — | — | VAD | 375 | Цель — союзник [ВИКИ] | `V:Factions/ChaosSpaceMarines.xml:301` |
| `unit/attackedThisTurn` | — | — | VA· | 3 | — | `V:Units/Drukhari/Cronos.xml:158` |
| `unit/cargoSlotsTaken` | equal, greater | — | V·· | 3 | — | `V:Traits/MannedWeapon.xml:7` |
| `unit/cooldownAction` | name | — | VA· | 39 | — | `V:Traits/SistersOfBattle/DenunciaOratory.xml:9` |
| `unit/damaged` | — | — | VAD | 142 | — | `V:Items/RecoveryPackage.xml:15` |
| `unit/damagedThisTurn` | — | — | VA· | 2 | — | `V:Traits/Tyranids/AdaptiveBiology.xml:7` |
| `unit/destroyed` | — | — | VAD | 11 | — | `V:Traits/Necrons/VengeanceOfTheEnchained.xml:7` |
| `unit/enemy` | — | — | VAD | 207 | Цель — противник [ВИКИ] | `V:Factions/AdeptusMechanicus.xml:458` |
| `unit/enemyMajorityInRange` | range | — | VAD | 4 | — | `V:Traits/Rampage.xml:7` |
| `unit/faction` | name | — | VAD | 168 | — | `V:Factions/ChaosSpaceMarines.xml:302` |
| `unit/hitpointsFraction` | less, greater, equal | — | VAD | 8 | — | `V:Traits/AntiGravUpwash.xml:7` |
| `unit/level` | greater | — | V·D | 22 | — | `V:Traits/Drukhari/PowerFromPain.xml:7` |
| `unit/missingBoonOfChaos` | — | — | VA· | 2 | — | `V:Units/ChaosSpaceMarines/DaemonPrince.xml:165` |
| `unit/morale` | greater, less | — | VAD | 188 | — | `V:Units/Neutral/Enslaver.xml:92` |
| `unit/moraleMax` | greater | — | VA· | 4 | — | `V:Factions/Tau.xml:334` |
| `unit/movedThisTurn` | — | — | V·D | 7 | — | `V:Traits/HeavyWeapon.xml:7` |
| `unit/movement` | greater, equal | — | VAD | 11 | — | `V:Traits/Ordnance.xml:7` |
| `unit/movementMax` | greater | — | V·· | 1 | — | `V:Traits/Ordnance.xml:8` |
| `unit/noCooldownAction` | name | — | V·· | 2 | — | `V:Traits/Eldar/SerpentShield.xml:9` |
| `unit/noFaction` | name | — | VAD | 22 | — | `V:Traits/ChaosSpaceMarines/MalevolentLocus.xml:8` |
| `unit/noTrait` | name | — | VAD | 875 | — | `V:Factions/ChaosSpaceMarines.xml:303` |
| `unit/noType` | name | — | ·AD | 6 | — | `A:Traits/Tyranids/AlphaWarrior.xml:21` |
| `unit/notAttackedThisTurn` | — | — | VAD | 102 | — | `V:Units/AdeptusMechanicus/ArchaeopterStratoraptor.xml:95` |
| `unit/notMovedThisTurn` | — | — | VA· | 11 | — | `V:Traits/LowPower.xml:7` |
| `unit/overwatching` | — | — | VA· | 8 | — | `V:Traits/CultAmbush.xml:7` |
| `unit/supportSystemSlots` | greater | — | VA· | 30 | — | `V:Factions/Tau.xml:510` |
| `unit/token` | name | — | VA· | 4 | — | `V:Factions/AdeptusMechanicus.xml:262` |
| `unit/trait` | name | — | VAD | 736 | — | `V:Factions/AdeptusMechanicus.xml:493` |
| `unit/transport` | — | — | V·· | 1 | — | `V:Traits/Drukhari/RaidersTacticsHealingRate.xml:7` |
| `unit/type` | name | — | VAD | 124 | — | `V:Factions/Drukhari.xml:357` |
| `unit/unitsInRange` | count, range | trait, allied, noTrait, type, enemy | VAD | 95 | Юниты в радиусе `range` по дочерним фильтрам; `count` — порог [ОБРАЗЕЦ]; см. `03` | `V:Traits/ConvergentTargeting.xml:7` |
| `weapon/additionalMembersHit` | equal, greater | — | V·· | 2 | — | `V:Traits/RepulsorGrid.xml:14` |
| `weapon/noTrait` | name | — | V·D | 11 | — | `V:Traits/GetsHot.xml:7` |
| `weapon/trait` | name | — | VAD | 29 | — | `V:Traits/BolterDrill.xml:7` |
| `weapon/type` | name | — | VAD | 25 | — | `V:Traits/ChaosSpaceMarines/MultiLeggedTerror.xml:7` |
