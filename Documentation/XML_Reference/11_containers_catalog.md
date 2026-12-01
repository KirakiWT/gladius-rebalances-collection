# Каталог контейнеров и событий

> Сгенерировано `Documentation/tools/build_catalogs.py` (2026-12-01, HEAD `323f454`). Вручную не править. Пояснения — в `tools/gloss.json`. Правила — `../DOC_RULES.md`.

Колонка «Где»: V — оригинал игры, A — AllInOne, D — Chaos Demons Rework; `·` — нет в этом источнике. Число в скобках у атрибута — сколько раз он встречается. Примеры: `V:`/`A:`/`D:` + путь внутри `World/` соответствующего пакета + номер строки. Если путь или строка изменились, ищите тег в указанном XML-контексте. Образцами правильности служат только V и A. Метки в «Назначении» — по `../DOC_RULES.md`, §2.
Учитываются только файлы `.xml` под `World/` в V+A+D, которые разбирает строгий парсер. Файлы `.xml.ext` и ошибки разбора в подсчёт не входят.

Контейнер — тег, внутри которого лежат `<modifier>`, `<area>`, цели или условия. «Назначение» — выводы из названия и примеров; фактический момент срабатывания событий (`on…`) в репозитории не подтверждён, кроме отмеченных случаев.

| Контейнер | Родитель | Внутри | Атрибуты | Где | Всего | Назначение | Пример |
|---|---|---|---|---|---:|---|---|
| `modifiers` | area, trait, weapon | modifier | endure(1) | VAD | 6427 | Основной блок эффектов объекта и блока `<area>` [ОБРАЗЕЦ] | `V:Buildings/AdeptusMechanicus/Aircraft.xml:3` |
| `strategyModifiers` | unit, upgrade, building | modifier | — | VAD | 1388 | Стратегический слой: юниты, здания, технологии; здесь же `increase*Score` [ОБРАЗЕЦ] | `V:Buildings/AdeptusMechanicus/Aircraft.xml:29` |
| `productionModifiers` | building | modifier | — | VAD | 128 | Модификаторы производства у здания [ОБРАЗЕЦ] | `V:Buildings/AdeptusMechanicus/Aircraft.xml:22` |
| `perTurnModifiers` | trait | modifier | endure(95) | VAD | 95 | Периодические модификаторы трейта, всегда `endure="0"` [ОБРАЗЕЦ: `V:Traits/Tau/AutomatedRepairSystem.xml`]. Обновление территорий `addFeature` отсюда в конце хода не сработало [ТЕСТ] | `V:Traits/Blighted.xml:3` |
| `unitModifiers` | doctrina, soulHunger, canticle | modifier | endure(2) | VAD | 38 | У тактик и доктрин; модификаторы юнитов игрока [ОБРАЗЕЦ] | `V:Factions/AdeptusMechanicus.xml:489` |
| `playerModifiers` | tactic, soulHunger, purchaseEnergy | modifier | — | VA· | 41 | У тактик и покупок; модификаторы игрока [ОБРАЗЕЦ] | `V:Factions/Drukhari.xml:596` |
| `actorModifiers` | tactic, asuryaniArrivals, riteOfBlood | modifier | — | VAD | 36 | У тактик и способностей; модификаторы исполнителя [ОБРАЗЕЦ] | `V:Cities/AstraMilitarum.xml:16` |
| `defaultModifiers` | cityTypeManager, unitTypeManager | modifier | — | V·· | 2 | Значения по умолчанию в менеджере типов (`UnitTypeManager.xml`) [ОБРАЗЕЦ] | `V:Blueprints/CityTypeManager.xml:3` |
| `opponentModifiers` | trait | modifier | — | V·D | 2 | Модификаторы противника в трейте [ОБРАЗЕЦ] | `V:Traits/Lance.xml:3` |
| `onCombatOpponentModifiers` | trait | modifier | — | VAD | 32 | Событие боя, противник — по названию [НЕ ПРОВЕРЕНО] | `V:Traits/Blight.xml:3` |
| `onCombatSelfModifiers` | trait | modifier | — | V·D | 4 | Событие боя, носитель — по названию [НЕ ПРОВЕРЕНО] | `V:Traits/AdeptusMechanicus/Transonic.xml:3` |
| `onEnemyKilledSelfModifiers` | trait | modifier | — | VAD | 8 | Событие убийства врага, носитель — по названию [НЕ ПРОВЕРЕНО] | `V:Traits/AdeptusMechanicus/SiphonVigour.xml:4` |
| `onEnemyKilledOpponentTileModifiers` | trait | modifier | — | V·D | 2 | Событие убийства врага, клетка убитого — по названию [НЕ ПРОВЕРЕНО] | `V:Traits/ChaosSpaceMarines/Possession.xml:3` |
| `onEnemyKilledSelf` | trait | area | — | VA· | 3 | Событие убийства врага: блок `<area>` — по названию [НЕ ПРОВЕРЕНО] | `V:Traits/Eldar/AutarchsAssaultPassive.xml:6` |
| `onUnitDisappeared` | trait | area | — | VAD | 9 | Событие исчезновения юнита: блок `<area>` [ОБРАЗЕЦ: `LastStandDoctrine`, `SynapticBacklash`] | `V:Traits/Eldar/SpiritPreservation.xml:3` |
| `onUnitDisappearedModifiers` | trait | modifier | — | VAD | 9 | Событие исчезновения юнита — по названию [НЕ ПРОВЕРЕНО] | `V:Traits/PsychneueinInfestation.xml:3` |
| `onTraitAddedModifiers` | trait | modifier | — | V·D | 2 | При добавлении трейта — по названию [НЕ ПРОВЕРЕНО] | `V:Traits/ChaosSpaceMarines/Bloated.xml:3` |
| `onTraitRemovedModifiers` | trait | modifier | — | VA· | 3 | При снятии трейта [ОБРАЗЕЦ: `V:Traits/Summon.xml`]. Как инициатор периодического запуска не проверялся [НЕ ПРОВЕРЕНО] | `V:Traits/Summon.xml:15` |
| `onTileEnteredModifiers` | trait | modifier | — | V·D | 2 | При входе на клетку — по названию [НЕ ПРОВЕРЕНО] | `V:Traits/ClusterMines.xml:20` |
| `onUnitDisembarked` | trait | area | — | V·· | 2 | Событие высадки: блок `<area>` — по названию [НЕ ПРОВЕРЕНО] | `V:Traits/Drukhari/RaidersTactics.xml:3` |
| `onTransportEmbarked` | trait | area | — | V·· | 1 | Событие посадки в транспорт: блок `<area>` — по названию [НЕ ПРОВЕРЕНО] | `V:Traits/Tau/MobileDefencePlatform.xml:15` |
| `onTransportDisembarked` | trait | area | — | V·· | 1 | Событие высадки из транспорта: блок `<area>` — по названию [НЕ ПРОВЕРЕНО] | `V:Traits/Tau/MobileDefencePlatform.xml:31` |
| `targetConditions` | trait | unit | — | VA· | 5 | Условия цели внутри трейта — по названию [НЕ ПРОВЕРЕНО] | `V:Traits/AerialAttack.xml:3` |
| `perTurnProcessUseConditions` | quantumShielding, genericUnitAbility | unit | — | VAD | 61 | Условия «обработки» пассивной способности за ход [ОБРАЗЕЦ: `A:Units/ChaosSpaceMarines/KhorneBerzerker.xml`] | `V:Units/Drukhari/Archon.xml:177` |
| `combatEndedProcessUseConditions` | genericUnitAbility | unit | — | V·· | 1 | Условия обработки после боя — по названию [НЕ ПРОВЕРЕНО] | `V:Items/LightningGauntlet.xml:6` |
| `exploreConditions` | feature | player, unit | — | VA· | 2 | Условия исследования Feature — по названию [НЕ ПРОВЕРЕНО] | `V:Features/HolySite.xml:6` |
| `beginUnitModifiers` | surviveInvasion, infiltrateCamp | modifier | — | VA· | 6 | У квестов, начало — по названию [НЕ ПРОВЕРЕНО] | `V:Factions/AdeptusMechanicus.xml:203` |
| `endUnitModifiers` | surviveInvasion, infiltrateCamp | modifier | — | VA· | 6 | У квестов, конец — по названию [НЕ ПРОВЕРЕНО] | `V:Factions/AdeptusMechanicus.xml:215` |
| `beginTargets` | genericUnitAbility, hammerOfWrath, auraOfFear | selfTarget, target | — | VAD | 2020 | Цели способности при применении: `selfTarget`, `target` [ОБРАЗЕЦ] | `V:Factions/AdeptusMechanicus.xml:416` |
| `endTargets` | webwayTravel, cultistSacrifice, jumpPack | target, selfTarget | — | VAD | 60 | Цели в точке завершения (прыжки, проходы) [ОБРАЗЕЦ] | `V:Units/ChaosSpaceMarines/ChaosCultist.xml:161` |
| `sharedCooldowns` | combatDrugs, deployGunDrone, deployMarkerDrone | action | — | VAD | 188 | Общая перезарядка группы способностей, дочерние `<action>` [ОБРАЗЕЦ] | `V:Units/Tau/BroadsideBattlesuit.xml:169` |
