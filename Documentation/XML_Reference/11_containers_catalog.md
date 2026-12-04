# Каталог контейнеров и событий

> Сгенерировано `tools/build_catalogs.py`, вручную не править. Легенда и пути слоёв — `README.md` этой папки.

Момент срабатывания событий (`on…`) не подтверждён, кроме отмеченного.

| Контейнер | Родитель | Внутри | Атрибуты | Где | Назначение |
|---|---|---|---|---|---|
| `modifiers` | area, trait, weapon | modifier | endure | VAD | Основной блок эффектов объекта и блока `<area>` [ОБРАЗЕЦ] |
| `strategyModifiers` | unit, upgrade, building | modifier | — | VAD | Стратегический слой: юниты, здания, технологии; здесь же `increase*Score` [ОБРАЗЕЦ] |
| `productionModifiers` | building | modifier | — | VAD | Модификаторы производства у здания [ОБРАЗЕЦ] |
| `perTurnModifiers` | trait | modifier | endure | VAD | Периодические модификаторы трейта, `endure="0"` [ОБРАЗЕЦ]; ограничения — `14` |
| `unitModifiers` | doctrina, soulHunger, canticle | modifier | endure | VAD | У тактик и доктрин; модификаторы юнитов игрока [ОБРАЗЕЦ] |
| `playerModifiers` | tactic, purchaseEnergy, soulHunger | modifier | — | VAD | У тактик и покупок; модификаторы игрока [ОБРАЗЕЦ] |
| `actorModifiers` | tactic, asuryaniArrivals, riteOfBlood | modifier | — | VAD | У тактик и способностей; модификаторы исполнителя [ОБРАЗЕЦ] |
| `defaultModifiers` | cityTypeManager, unitTypeManager | modifier | — | V·· | Значения по умолчанию в менеджере типов (`UnitTypeManager.xml`) [ОБРАЗЕЦ] |
| `opponentModifiers` | trait | modifier | — | V·D | Модификаторы противника в трейте [ОБРАЗЕЦ] |
| `onCombatOpponentModifiers` | trait | modifier | — | VAD | Событие боя, противник — по названию [НЕ ПРОВЕРЕНО] |
| `onCombatSelfModifiers` | trait | modifier | — | V·D | Событие боя, носитель — по названию [НЕ ПРОВЕРЕНО] |
| `onEnemyKilledSelfModifiers` | trait | modifier | — | VAD | Событие убийства врага, носитель — по названию [НЕ ПРОВЕРЕНО] |
| `onEnemyKilledOpponentTileModifiers` | trait | modifier | — | V·D | Событие убийства врага, клетка убитого — по названию [НЕ ПРОВЕРЕНО] |
| `onEnemyKilledSelf` | trait | area | — | VA· | Событие убийства врага: блок `<area>` — по названию [НЕ ПРОВЕРЕНО] |
| `onUnitDisappeared` | trait | area | — | VAD | Событие исчезновения юнита: блок `<area>` [ОБРАЗЕЦ: `LastStandDoctrine`, `SynapticBacklash`] |
| `onUnitDisappearedModifiers` | trait | modifier | — | VAD | Событие исчезновения юнита — по названию [НЕ ПРОВЕРЕНО] |
| `onTraitAddedModifiers` | trait | modifier | — | V·D | При добавлении трейта — по названию [НЕ ПРОВЕРЕНО] |
| `onTraitRemovedModifiers` | trait | modifier | — | VA· | При снятии трейта [ОБРАЗЕЦ] |
| `onTileEnteredModifiers` | trait | modifier | — | VAD | При входе на клетку — по названию [НЕ ПРОВЕРЕНО] |
| `onUnitDisembarked` | trait | area | — | V·· | Событие высадки: блок `<area>` — по названию [НЕ ПРОВЕРЕНО] |
| `onTransportEmbarked` | trait | area | — | V·· | Событие посадки в транспорт: блок `<area>` — по названию [НЕ ПРОВЕРЕНО] |
| `onTransportDisembarked` | trait | area | — | V·· | Событие высадки из транспорта: блок `<area>` — по названию [НЕ ПРОВЕРЕНО] |
| `targetConditions` | trait | unit | — | VA· | Условия цели внутри трейта — по названию [НЕ ПРОВЕРЕНО] |
| `perTurnProcessUseConditions` | quantumShielding, genericUnitAbility | unit | — | VAD | Условия «обработки» пассивной способности за ход [ОБРАЗЕЦ] |
| `combatEndedProcessUseConditions` | genericUnitAbility | unit | — | V·· | Условия обработки после боя — по названию [НЕ ПРОВЕРЕНО] |
| `exploreConditions` | feature | player, unit | — | VA· | Условия исследования Feature — по названию [НЕ ПРОВЕРЕНО] |
| `beginUnitModifiers` | surviveInvasion, infiltrateCamp | modifier | — | VA· | У квестов, начало — по названию [НЕ ПРОВЕРЕНО] |
| `endUnitModifiers` | surviveInvasion, infiltrateCamp | modifier | — | VA· | У квестов, конец — по названию [НЕ ПРОВЕРЕНО] |
| `beginTargets` | genericUnitAbility, hammerOfWrath, auraOfFear | selfTarget, target | — | VAD | Цели способности при применении: `selfTarget`, `target` [ОБРАЗЕЦ] |
| `endTargets` | webwayTravel, cultistSacrifice, jumpPack | target, selfTarget | — | VAD | Цели в точке завершения (прыжки, проходы) [ОБРАЗЕЦ] |
| `sharedCooldowns` | combatDrugs, deployGunDrone, deployMarkerDrone | action | — | VAD | Общая перезарядка группы способностей, дочерние `<action>` [ОБРАЗЕЦ] |
