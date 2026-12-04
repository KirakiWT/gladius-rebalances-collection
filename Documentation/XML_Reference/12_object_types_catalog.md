# Корневые типы объектов: атрибуты и блоки

> Сгенерировано `tools/build_catalogs.py`, вручную не править. Легенда и пути слоёв — `README.md` этой папки.

Назначение блоков — `01`, `06`. Порядок по убыванию частоты.

| Корень | Атрибуты корня | Дочерние блоки |
|---|---|---|
| `unit` | dlc, icon, spawnCountMax, productionWeight, spawnDistanceMin, spawnWeight, visible, faction, strengthModifier | actions, model, modifiers, traits, weapons, strategyModifiers, group, responses |
| `weapon` | icon, attributesModifiedByUnit, visible | traits, modifiers, model, target |
| `trait` | category, icon, alwaysVisible, visibilityCategory, rankMax, visible, alwaysColored, stacking | modifiers, perTurnModifiers, onCombatOpponentModifiers, onUnitDisappearedModifiers, onUnitDisappeared, onEnemyKilledSelfModifiers, targetConditions, onCombatSelfModifiers, onEnemyKilledSelf, onTileEnteredModifiers, onTraitRemovedModifiers, onEnemyKilledOpponentTileModifiers, onTraitAddedModifiers, onUnitDisembarked, opponentModifiers, areas, onTransportDisembarked, onTransportEmbarked |
| `building` | disablable, icon | modifiers, strategyModifiers, actions, productionModifiers, traits |
| `city` | actionsTitle | traits, actions, modifiers |
| `faction` | playable, constructSound, influence, loyalty, production, research, startingInfluence, energy, startingEnergy, startingFood, startingOre, energyPooling, ore, actionsTitle, startingRequisitions, dlc, food, foodPooling, buildingVariations, secondaryHeadquarters, requisitions, startingCity, webwayGate, auxiliary, biomass, monolithicBuildings, orePooling, orePopulationUpkeep, startingBiomass, utopia, walls, icon, image, visible | music, startingUnits, quests, actions, traits |
| `feature` | category, blockingSight, icon, ambientSound, ambientSoundLayer, ambientSoundPriority, audioEffectSystem, visible, explorable, exploreCooldown, exploreSound, removeOnExplore | model, traits, modifiers, areas, rewards, vegetation, rocks, decals, ground, exploreConditions, items |
| `upgrade` | icon, position, visible, dlc | requiredUpgrades, strategyModifiers |
| `item` | — | actions, modifiers, traits |
| `unitTypeManager` | — | defaultModifiers |
