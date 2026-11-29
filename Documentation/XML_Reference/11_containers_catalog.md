# Каталог контейнеров и событий

Колонка «Где»: V — оригинал игры, A — AllInOne, D — Chaos Demons Rework; `·` — нет в этом источнике. Число в скобках у атрибута — сколько раз он встречается. Примеры: `V:`/`A:`/`D:` + путь внутри `World/` соответствующего пакета + номер строки.

Контейнер — тег, внутри которого лежат `<modifier>`, `<area>`, цели или условия. Столбец «Внутри» показывает дочерние теги по данным. «Назначение» — выводы из названия и примеров; для событий (`on…`) фактический момент срабатывания в игре в репозитории не подтверждён, кроме отмеченных случаев.

| Контейнер | Родитель | Внутри | Атрибуты | Где | Всего | Назначение | Пример |
|---|---|---|---|---|---:|---|---|
| `modifiers` | area, trait, weapon | modifier | endure(1) | VAD | 6502 | Основной блок эффектов объекта (трейт, юнит, оружие, здание, Feature) и блока `<area>` | `V:Buildings/Tau/Ore.xml:3` |
| `strategyModifiers` | unit, upgrade, building | modifier | — | VAD | 1387 | Модификаторы стратегического слоя у юнита, здания, апгрейда; именно здесь у апгрейдов лежат эффекты и очки оценки ИИ (`increase*Score`) | `V:Buildings/Tau/Ore.xml:19` |
| `productionModifiers` | building | modifier | — | VAD | 128 | Модификаторы производства у здания | `V:Buildings/Tau/Infantry.xml:21` |
| `perTurnModifiers` | trait | modifier | endure(97) | VAD | 97 | Периодические модификаторы трейта; везде `endure="0"`. Тест пользователя: обновление территорий `addFeature` отсюда в конце хода не сработало (в проверенной конфигурации) | `V:Traits/GrotRiggers.xml:3` |
| `unitModifiers` | doctrina, soulHunger, canticle | modifier | endure(2) | VAD | 38 | У тактик и доктрин: модификаторы, применяемые к юнитам игрока (`endure="0"` у 2 случаев) | `V:Factions/AdeptusMechanicus.xml:489` |
| `playerModifiers` | tactic, soulHunger, purchaseOre | modifier | — | VA· | 41 | У тактик и покупок: модификаторы игрока | `V:Factions/SpaceMarines.xml:446` |
| `actorModifiers` | tactic, asuryaniArrivals, riteOfChange | modifier | — | VAD | 35 | У тактик и способностей: модификаторы исполнителя | `V:Factions/SistersOfBattle.xml:780` |
| `defaultModifiers` | unitTypeManager, cityTypeManager | modifier | — | V·· | 2 | Блок значений по умолчанию в менеджере типов (Blueprints), напр. `UnitTypeManager.xml` | `V:Blueprints/UnitTypeManager.xml:3` |
| `opponentModifiers` | trait | modifier | — | V·D | 2 | Модификаторы противника в трейте (2 случая) | `V:Traits/Lance.xml:3` |
| `onCombatOpponentModifiers` | trait | modifier | — | VAD | 32 | Событие боя: модификаторы противника | `V:Traits/Deathshriek.xml:5` |
| `onCombatSelfModifiers` | trait | modifier | — | V·D | 4 | Событие боя: модификаторы самого носителя | `V:Traits/Tau/TargetAcquired.xml:19` |
| `onEnemyKilledSelfModifiers` | trait | modifier | — | VAD | 8 | Событие убийства врага: модификаторы носителя | `V:Traits/AdeptusMechanicus/SiphonVigour.xml:4` |
| `onEnemyKilledOpponentTileModifiers` | trait | modifier | — | V·D | 2 | Событие убийства врага: модификаторы клетки убитого | `V:Traits/ChaosSpaceMarines/Possession.xml:3` |
| `onEnemyKilledSelf` | trait | area | — | VA· | 3 | Событие убийства врага: блок `<area>` | `V:Traits/SistersOfBattle/DenunciaOratory.xml:3` |
| `onUnitDisappeared` | trait | area | — | VAD | 9 | Событие исчезновения юнита: блок `<area>` (образцы `LastStandDoctrine`, `SynapticBacklash`) | `V:Traits/SistersOfBattle/Martyrdom.xml:3` |
| `onUnitDisappearedModifiers` | trait | modifier | — | VAD | 7 | Событие исчезновения юнита: модификаторы | `V:Traits/PsychneueinInfestation.xml:3` |
| `onTraitAddedModifiers` | trait | modifier | — | V·D | 2 | Срабатывает при добавлении трейта | `V:Traits/ChaosSpaceMarines/Bloated.xml:3` |
| `onTraitRemovedModifiers` | trait | modifier | — | VA· | 3 | Срабатывает при снятии трейта (образец `Summon.xml`, `FireFrenzy.xml`). Как инициатор периодического запуска в игре не проверялся | `V:Traits/Summon.xml:15` |
| `onTileEnteredModifiers` | trait | modifier | — | V·· | 1 | Срабатывает при входе на клетку | `V:Traits/ClusterMines.xml:20` |
| `onUnitDisembarked` | trait | area | — | V·· | 2 | Событие высадки: блок `<area>` | `V:Traits/Drukhari/RaidersTactics.xml:3` |
| `onTransportEmbarked` | trait | area | — | V·· | 1 | Событие посадки в транспорт: блок `<area>` | `V:Traits/Tau/MobileDefencePlatform.xml:15` |
| `onTransportDisembarked` | trait | area | — | V·· | 1 | Событие высадки из транспорта: блок `<area>` | `V:Traits/Tau/MobileDefencePlatform.xml:31` |
| `targetConditions` | trait | unit | — | VA· | 5 | Условия цели внутри трейта | `V:Traits/GroundAttack.xml:3` |
| `perTurnProcessUseConditions` | quantumShielding, genericUnitAbility | unit | — | VAD | 61 | Условия «обработки» пассивной способности за ход (образцы BloodRage, у демонов — основа обновления территорий) | `V:Units/Necrons/AnnihilationBarge.xml:150` |
| `combatEndedProcessUseConditions` | genericUnitAbility | unit | — | V·· | 1 | Условия обработки после боя | `V:Items/LightningGauntlet.xml:6` |
| `exploreConditions` | feature | unit, player | — | VA· | 2 | Условия исследования Feature | `V:Features/HolySite.xml:6` |
| `beginUnitModifiers` | surviveInvasion, infiltrateCamp | modifier | — | VA· | 6 | У квестов: модификаторы в начале | `V:Factions/AdeptusMechanicus.xml:203` |
| `endUnitModifiers` | surviveInvasion, infiltrateCamp | modifier | — | VA· | 6 | У квестов: модификаторы в конце | `V:Factions/AdeptusMechanicus.xml:215` |
| `beginTargets` | genericUnitAbility, hammerOfWrath, auraOfFear | selfTarget, target | — | VAD | 2059 | Блок целей способности (до применения): `selfTarget`, `target` | `V:Factions/SpaceMarines.xml:328` |
| `endTargets` | webwayTravel, cultistSacrifice, jumpPack | target, selfTarget | — | VAD | 60 | Блок целей в точке завершения (прыжки, проходы): `target`, `selfTarget` | `V:Units/Eldar/WarpSpider.xml:106` |
| `sharedCooldowns` | combatDrugs, deployGunDrone, deployShieldDrone | action | — | VAD | 188 | Общая перезарядка группы способностей (дочерние `<action>`) | `V:Units/Tau/Ethereal.xml:120` |