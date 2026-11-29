# 07. Юнит, оружие, здание, технология, фракция, город, предмет

## Юнит (`Units/<Фракция>/<Имя>.xml`) — образец `V:Units/Tau/Ethereal.xml`

Порядок блоков в образце: `model` → `weapons` → `modifiers` (базовые статы, `visible="0"`) → `strategyModifiers` (очки ИИ `increase*Score`) → `actions` → `traits`. Корневые атрибуты: `dlc`, `icon`, `productionWeight`, `spawnCountMax`, `spawnWeight`, `spawnDistanceMin`, `strengthModifier`, `faction`, `visible`.

Блок базовых статов: `armor`, `hitpointsMax`, `movementMax`, `moraleMax`, `meleeAccuracy`, `rangedAccuracy`, `meleeAttacks`, `strengthDamage`, `itemSlots`, `levelMax`, стоимость (`productionCost`, `oreCost`, `energyCost`, `foodCost`, `influenceCost`, …) и содержание (`energyUpkeep`, `influenceUpkeep`, …). Значения по умолчанию — `defaultModifiers` (`V:Blueprints/UnitTypeManager.xml`). Комментарии `<!-- %armor base … -->` в оригинале — метки генератора, смысла для игры не несут.

`group size/rowSize/memberDeltaX/Y` — построение отряда в модели. `weapons/weapon name slotName` — оружие юнита (имя ссылается на `Weapons/`).

## Оружие (`Weapons/<Имя>.xml`) — образец `V:Weapons/Boltgun.xml`

`model` (тип анимации выстрела: `projectileWeapon`, `beamWeapon`, `grenadeWeapon`, `missileWeapon`, `flamerWeapon`, `powerWeapon`), `modifiers` (`attacks`, `rangedDamage`, `rangedArmorPenetration`, `strengthDamage`), `target` (`rangeMax`), `traits` (трейты-свойства и технологические усиления).

## Здание (`Buildings/<Фракция>/<Имя>.xml`) — образец `V:Buildings/Tau/Aircraft.xml`

`modifiers` (стоимость с `visible="0"`, затем отдача), `productionModifiers`, `strategyModifiers`, `actions` (`produceUnit`, `constructBuilding`), `traits`. Корневой `disablable="0"` — у части зданий (34).

## Технология (`Upgrades/<Фракция>/<Имя>.xml`) — образец `V:Upgrades/Tau/Ethereal.xml`

`<upgrade position icon dlc visible>` + `requiredUpgrades/upgrade name` (предшествующие технологии) + `strategyModifiers` (эффекты). `position` — по названию, расположение в древе; в репозитории не проверялось. Новая технология без записи локализации (имя, `Description`) может привести к ошибке компендиума (интернет).

## Фракция (`Factions/<Имя>.xml`) — образец `V:Factions/Tau.xml`

Корень: множители ресурсов (`energy`, `food`, `influence`, `ore`, `production`, `research`, `loyalty`), стартовые ресурсы (`startingEnergy`, …), `playable`, `dlc`, `actionsTitle`, `buildingVariations`, `constructSound`, `webwayGate`, `startingCity`. Дети: `music`, `startingUnits`, `quests`, `actions`. Правки состава стартовых юнитов и города чувствительны: отсутствие стартового города/юнитов приводит к вылету при запуске партии (интернет).

## Город и предмет

`city`: `traits`, `actions`; `item` (только в оригинале): `actions`, `traits`. См. `12_object_types_catalog.md`.
