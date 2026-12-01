# Корневые типы объектов: атрибуты и блоки

> Сгенерировано `Documentation/tools/build_catalogs.py` (2026-12-01, HEAD `8ccd4aa`). Вручную не править. Пояснения — в `tools/gloss.json`. Правила — `../DOC_RULES.md`.

Учитываются только файлы `.xml` под `World/` в V+A+D, которые разбирает строгий парсер. Файлы `.xml.ext` и ошибки разбора в подсчёт не входят.
Учтены корневые атрибуты и прямые дочерние блоки с числом вхождений. Назначение блоков — в `01_file_types.md`, `06`, `07`.

| Корень | Файлов | Атрибуты корня | Дочерние блоки |
|---|---:|---|---|
| `unit` | 740 | dlc(486), icon(46), spawnCountMax(26), productionWeight(20), spawnDistanceMin(20), spawnWeight(14), visible(10), faction(8), strengthModifier(2) | actions(740), model(740), modifiers(740), traits(738), weapons(715), strategyModifiers(666), group(364), responses(10) |
| `weapon` | 774 | icon(131), attributesModifiedByUnit(26), visible(3) | traits(771), modifiers(765), model(735), target(583) |
| `trait` | 1430 | category(928), icon(759), alwaysVisible(246), visibilityCategory(203), rankMax(153), visible(57), alwaysColored(30), stacking(11) | modifiers(1228), perTurnModifiers(95), onCombatOpponentModifiers(32), onUnitDisappeared(9), onUnitDisappearedModifiers(9), onEnemyKilledSelfModifiers(8), targetConditions(5), onCombatSelfModifiers(4), onEnemyKilledSelf(3), onTraitRemovedModifiers(3), onEnemyKilledOpponentTileModifiers(2), onTileEnteredModifiers(2), onTraitAddedModifiers(2), onUnitDisembarked(2), opponentModifiers(2), areas(1), onTransportDisembarked(1), onTransportEmbarked(1) |
| `building` | 329 | disablable(34), icon(2) | modifiers(329), strategyModifiers(294), actions(157), productionModifiers(128), traits(121) |
| `city` | 18 | actionsTitle(6) | traits(11), actions(6), modifiers(1) |
| `faction` | 27 | playable(24), constructSound(23), influence(23), loyalty(23), production(23), research(23), startingInfluence(23), energy(21), startingEnergy(21), startingFood(21), startingOre(21), energyPooling(19), ore(17), actionsTitle(16), startingRequisitions(16), dlc(15), food(15), foodPooling(15), buildingVariations(13), secondaryHeadquarters(11), requisitions(4), startingCity(4), webwayGate(4), auxiliary(2), biomass(2), monolithicBuildings(2), orePooling(2), orePopulationUpkeep(2), startingBiomass(2), utopia(2), walls(2), icon(1), image(1), visible(1) | music(24), startingUnits(23), quests(22), actions(18), traits(2) |
| `feature` | 97 | category(97), blockingSight(53), icon(44), ambientSound(34), ambientSoundLayer(34), ambientSoundPriority(34), audioEffectSystem(31), visible(18), explorable(13), exploreCooldown(2), exploreSound(2), removeOnExplore(2) | model(75), traits(52), modifiers(34), areas(26), rewards(13), vegetation(13), rocks(8), decals(6), ground(6), exploreConditions(2), items(2) |
| `upgrade` | 1649 | icon(1554), position(1306), visible(345), dlc(162) | requiredUpgrades(619), strategyModifiers(423) |
| `item` | 31 | — | actions(31), modifiers(31), traits(23) |
| `unitTypeManager` | 1 | — | defaultModifiers(1) |
