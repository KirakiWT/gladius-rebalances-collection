# Каталог контейнеров и событий

> Сгенерировано `tools/build_catalogs.py` (HEAD `92df7c0`), вручную не править. Легенда и пути слоёв — `README.md` этой папки.

Момент срабатывания событий (`on…`) не подтверждён, кроме отмеченного.

| Контейнер | Родитель | Внутри | Атрибуты | Где | Всего | Назначение | Пример |
|---|---|---|---|---|---:|---|---|
| `modifiers` | area, trait, weapon | modifier | endure | VAD | 6469 | Основной блок эффектов объекта и блока `<area>` [ОБРАЗЕЦ] | `V:Buildings/AdeptusMechanicus/Aircraft.xml:3` |
| `strategyModifiers` | unit, upgrade, building | modifier | — | VAD | 1390 | Стратегический слой: юниты, здания, технологии; здесь же `increase*Score` [ОБРАЗЕЦ] | `V:Buildings/AdeptusMechanicus/Aircraft.xml:29` |
| `productionModifiers` | building | modifier | — | VAD | 128 | Модификаторы производства у здания [ОБРАЗЕЦ] | `V:Buildings/AdeptusMechanicus/Aircraft.xml:22` |
| `perTurnModifiers` | trait | modifier | endure | VAD | 96 | Периодические модификаторы трейта, `endure="0"` [ОБРАЗЕЦ]; ограничения — `14` | `V:Traits/Blighted.xml:3` |
| `unitModifiers` | doctrina, soulHunger, canticle | modifier | endure | VAD | 38 | У тактик и доктрин; модификаторы юнитов игрока [ОБРАЗЕЦ] | `V:Factions/AdeptusMechanicus.xml:489` |
| `playerModifiers` | tactic, purchaseEnergy, soulHunger | modifier | — | VAD | 44 | У тактик и покупок; модификаторы игрока [ОБРАЗЕЦ] | `V:Factions/Drukhari.xml:596` |
| `actorModifiers` | tactic, asuryaniArrivals, riteOfBlood | modifier | — | VAD | 36 | У тактик и способностей; модификаторы исполнителя [ОБРАЗЕЦ] | `V:Cities/AstraMilitarum.xml:16` |
| `defaultModifiers` | cityTypeManager, unitTypeManager | modifier | — | V·· | 2 | Значения по умолчанию в менеджере типов (`UnitTypeManager.xml`) [ОБРАЗЕЦ] | `V:Blueprints/CityTypeManager.xml:3` |
| `opponentModifiers` | trait | modifier | — | V·D | 2 | Модификаторы противника в трейте [ОБРАЗЕЦ] | `V:Traits/Lance.xml:3` |
| `onCombatOpponentModifiers` | trait | modifier | — | VAD | 32 | Событие боя, противник — по названию [НЕ ПРОВЕРЕНО] | `V:Traits/Blight.xml:3` |
| `onCombatSelfModifiers` | trait | modifier | — | V·D | 4 | Событие боя, носитель — по названию [НЕ ПРОВЕРЕНО] | `V:Traits/AdeptusMechanicus/Transonic.xml:3` |
| `onEnemyKilledSelfModifiers` | trait | modifier | — | VAD | 8 | Событие убийства врага, носитель — по названию [НЕ ПРОВЕРЕНО] | `V:Traits/AdeptusMechanicus/SiphonVigour.xml:4` |
| `onEnemyKilledOpponentTileModifiers` | trait | modifier | — | V·D | 2 | Событие убийства врага, клетка убитого — по названию [НЕ ПРОВЕРЕНО] | `V:Traits/ChaosSpaceMarines/Possession.xml:3` |
| `onEnemyKilledSelf` | trait | area | — | VA· | 3 | Событие убийства врага: блок `<area>` — по названию [НЕ ПРОВЕРЕНО] | `V:Traits/Eldar/AutarchsAssaultPassive.xml:6` |
| `onUnitDisappeared` | trait | area | — | VAD | 9 | Событие исчезновения юнита: блок `<area>` [ОБРАЗЕЦ: `LastStandDoctrine`, `SynapticBacklash`] | `V:Traits/Eldar/SpiritPreservation.xml:3` |
| `onUnitDisappearedModifiers` | trait | modifier | — | VAD | 11 | Событие исчезновения юнита — по названию [НЕ ПРОВЕРЕНО] | `V:Traits/PsychneueinInfestation.xml:3` |
| `onTraitAddedModifiers` | trait | modifier | — | V·D | 2 | При добавлении трейта — по названию [НЕ ПРОВЕРЕНО] | `V:Traits/ChaosSpaceMarines/Bloated.xml:3` |
| `onTraitRemovedModifiers` | trait | modifier | — | VA· | 3 | При снятии трейта [ОБРАЗЕЦ] | `V:Traits/Summon.xml:15` |
| `onTileEnteredModifiers` | trait | modifier | — | VAD | 3 | При входе на клетку — по названию [НЕ ПРОВЕРЕНО] | `V:Traits/ClusterMines.xml:20` |
| `onUnitDisembarked` | trait | area | — | V·· | 2 | Событие высадки: блок `<area>` — по названию [НЕ ПРОВЕРЕНО] | `V:Traits/Drukhari/RaidersTactics.xml:3` |
| `onTransportEmbarked` | trait | area | — | V·· | 1 | Событие посадки в транспорт: блок `<area>` — по названию [НЕ ПРОВЕРЕНО] | `V:Traits/Tau/MobileDefencePlatform.xml:15` |
| `onTransportDisembarked` | trait | area | — | V·· | 1 | Событие высадки из транспорта: блок `<area>` — по названию [НЕ ПРОВЕРЕНО] | `V:Traits/Tau/MobileDefencePlatform.xml:31` |
| `targetConditions` | trait | unit | — | VA· | 5 | Условия цели внутри трейта — по названию [НЕ ПРОВЕРЕНО] | `V:Traits/AerialAttack.xml:3` |
| `perTurnProcessUseConditions` | quantumShielding, genericUnitAbility | unit | — | VAD | 62 | Условия «обработки» пассивной способности за ход [ОБРАЗЕЦ: `A:Units/ChaosSpaceMarines/KhorneBerzerker.xml`] | `V:Units/Drukhari/Archon.xml:177` |
| `combatEndedProcessUseConditions` | genericUnitAbility | unit | — | V·· | 1 | Условия обработки после боя — по названию [НЕ ПРОВЕРЕНО] | `V:Items/LightningGauntlet.xml:6` |
| `exploreConditions` | feature | player, unit | — | VA· | 2 | Условия исследования Feature — по названию [НЕ ПРОВЕРЕНО] | `V:Features/HolySite.xml:6` |
| `beginUnitModifiers` | surviveInvasion, infiltrateCamp | modifier | — | VA· | 6 | У квестов, начало — по названию [НЕ ПРОВЕРЕНО] | `V:Factions/AdeptusMechanicus.xml:203` |
| `endUnitModifiers` | surviveInvasion, infiltrateCamp | modifier | — | VA· | 6 | У квестов, конец — по названию [НЕ ПРОВЕРЕНО] | `V:Factions/AdeptusMechanicus.xml:215` |
| `beginTargets` | genericUnitAbility, hammerOfWrath, auraOfFear | selfTarget, target | — | VAD | 2034 | Цели способности при применении: `selfTarget`, `target` [ОБРАЗЕЦ] | `V:Factions/AdeptusMechanicus.xml:416` |
| `endTargets` | webwayTravel, cultistSacrifice, jumpPack | target, selfTarget | — | VAD | 58 | Цели в точке завершения (прыжки, проходы) [ОБРАЗЕЦ] | `V:Units/ChaosSpaceMarines/ChaosCultist.xml:161` |
| `sharedCooldowns` | combatDrugs, deployGunDrone, deployMarkerDrone | action | — | VAD | 188 | Общая перезарядка группы способностей, дочерние `<action>` [ОБРАЗЕЦ] | `V:Units/Tau/BroadsideBattlesuit.xml:169` |
