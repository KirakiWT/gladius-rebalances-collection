# Каталог условий (`<conditions>`)

> Сгенерировано `tools/build_catalogs.py`, вручную не править. Легенда и пути слоёв — `README.md` этой папки.

Запись `unit/allied` = тег `<allied/>` внутри `<unit>` внутри `<conditions>`.

| Условие | Атрибуты | Дочерние | Где | Назначение |
|---|---|---|---|---|
| `building/energy` | greater | — | VAD | — |
| `building/food` | greater | — | VA· | — |
| `building/growth` | greater | — | V·· | — |
| `building/influence` | greater | — | VAD | — |
| `building/loyalty` | greater | — | VA· | — |
| `building/noTrait` | name | — | VA· | — |
| `building/ore` | greater | — | VAD | — |
| `building/populationLimit` | greater | — | VA· | — |
| `building/production` | greater | — | VA· | — |
| `building/research` | greater | — | VA· | — |
| `building/trait` | name | — | V·· | — |
| `building/type` | name | — | VAD | — |
| `encounter/opponent` | match | trait, noTrait, noAttacking, attacking, faction | VAD | — |
| `encounter/opponentTile` | — | land | V·D | — |
| `encounter/self` | — | attacking, allied, destroyed, faction, firingMeleeWeapons | VA· | — |
| `encounter/weapon` | match | noTrait, trait, additionalMembersHit | V·· | — |
| `player/aiControlled` | — | — | ··D | — |
| `player/faction` | name | — | VAD | — |
| `player/influence` | greater, less | — | V·· | — |
| `player/noFaction` | name | — | VA· | — |
| `player/noTrait` | name | — | VA· | — |
| `player/notAIControlled` | — | — | ··D | — |
| `player/outposts` | equal, greater | — | V·· | — |
| `player/trait` | name | — | VA· | — |
| `player/upgrade` | name | — | VAD | — |
| `quests/completed` | name | — | VA· | — |
| `tile/affiliatedCity` | — | — | VA· | — |
| `tile/feature` | name | — | VAD | — |
| `tile/land` | — | — | VAD | — |
| `tile/noEnemyCity` | — | — | VAD | — |
| `tile/noEnemyPlayer` | — | — | VA· | — |
| `tile/noEnemyUnit` | — | — | VA· | — |
| `tile/noFeature` | name | — | VAD | — |
| `tile/noFeatureCategory` | name | — | VAD | — |
| `tile/noUnit` | — | — | VAD | — |
| `unit/actionPoints` | greater, equal | — | VAD | — |
| `unit/affiliate` | — | — | VAD | Смысл не выяснен [НЕ ПРОВЕРЕНО] |
| `unit/allied` | — | — | VAD | Цель — союзник [ВИКИ] |
| `unit/attackedThisTurn` | — | — | VA· | — |
| `unit/cargoSlotsTaken` | equal, greater | — | V·· | — |
| `unit/cooldownAction` | name | — | VA· | — |
| `unit/damaged` | — | — | VAD | — |
| `unit/damagedThisTurn` | — | — | VA· | — |
| `unit/destroyed` | — | — | VAD | — |
| `unit/enemy` | — | — | VAD | Цель — противник [ВИКИ] |
| `unit/enemyMajorityInRange` | range | — | VAD | — |
| `unit/faction` | name | — | VAD | — |
| `unit/hitpointsFraction` | less, greater, equal | — | VAD | — |
| `unit/level` | greater | — | V·D | — |
| `unit/missingBoonOfChaos` | — | — | VA· | — |
| `unit/morale` | greater, less | — | VAD | — |
| `unit/moraleMax` | greater | — | VA· | — |
| `unit/movedThisTurn` | — | — | V·D | — |
| `unit/movement` | greater, equal | — | VAD | — |
| `unit/movementMax` | greater | — | V·· | — |
| `unit/noCooldownAction` | name | — | V·· | — |
| `unit/noFaction` | name | — | VAD | — |
| `unit/noTrait` | name | — | VAD | — |
| `unit/noType` | name | — | ·AD | — |
| `unit/notAttackedThisTurn` | — | — | VAD | — |
| `unit/notMovedThisTurn` | — | — | VA· | — |
| `unit/overwatching` | — | — | VA· | — |
| `unit/supportSystemSlots` | greater | — | VA· | — |
| `unit/token` | name | — | VA· | — |
| `unit/trait` | name | — | VAD | — |
| `unit/transport` | — | — | V·· | — |
| `unit/type` | name | — | VAD | — |
| `unit/unitsInRange` | count, range | trait, allied, noTrait, type, enemy | VAD | Юниты в радиусе `range` по дочерним фильтрам; `count` — порог [ОБРАЗЕЦ]; см. `03` |
| `weapon/additionalMembersHit` | equal, greater | — | V·· | — |
| `weapon/noTrait` | name | — | V·D | — |
| `weapon/trait` | name | — | VAD | — |
| `weapon/type` | name | — | VAD | — |
