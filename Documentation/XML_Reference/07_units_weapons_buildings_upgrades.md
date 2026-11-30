# 07. Юнит, оружие, здание, технология, фракция

> Назначение: скелеты основных объектов и где смотреть образец. Атрибуты и блоки — `12_object_types_catalog.md`. Правка — только по `../DOC_RULES.md`.

## Юнит — `V:Units/Tau/Ethereal.xml`

- Порядок блоков: `model` → `weapons` → `modifiers` → `strategyModifiers` → `actions` → `traits` [ОБРАЗЕЦ].
- `modifiers` с `visible="0"` — базовые статы (`armor`, `hitpointsMax`, `movementMax`, `moraleMax`, точность, атаки, стоимость, содержание); значения по умолчанию — `defaultModifiers` в `V:Blueprints/UnitTypeManager.xml` [ОБРАЗЕЦ].
- `strategyModifiers` — очки ИИ `increase*Score` [ОБРАЗЕЦ]. `weapons/weapon` — ссылка на оружие по имени [ОБРАЗЕЦ].
- Комментарии `<!-- %armor base … -->` в оригинале смысла для игры не несут [НЕ ПРОВЕРЕНО].

## Оружие — `V:Weapons/Boltgun.xml`

`model` (тип анимации выстрела), `modifiers` (атаки, урон, пробитие), `target` (`rangeMax`), `traits` [ОБРАЗЕЦ].

## Здание — `V:Buildings/Tau/Aircraft.xml`

`modifiers` (стоимость с `visible="0"`, затем отдача), `productionModifiers`, `strategyModifiers`, `actions` (`produceUnit`, `constructBuilding`), `traits` [ОБРАЗЕЦ].

## Технология — `V:Upgrades/Tau/Ethereal.xml`

`<upgrade position icon>`, `requiredUpgrades/upgrade name` (предшествующие технологии), `strategyModifiers` (эффекты) [ОБРАЗЕЦ]. Смысл `position` не проверялся [НЕ ПРОВЕРЕНО]. Неверные ссылки в `Upgrades` и отсутствие нужного числа предшественников ведут к вылету при открытии «Исследований» [ВИКИ]; у нового элемента нужны `Description` и `Flavor` в локализации [ВИКИ].

## Фракция — `V:Factions/Tau.xml`

Корень: множители ресурсов, стартовые ресурсы, `playable`, `buildingVariations`, `webwayGate`, `startingCity` [ОБРАЗЕЦ]; дети: `music`, `startingUnits`, `quests`, `actions` [ОБРАЗЕЦ].

- `webwayGate` — строковый атрибут: юнит-портал, за которым нужна видимость и которого ИИ не атакует (образец Eldar); `startingCity` — фракция начинает с готовым городом [ВИКИ].
- Отсутствие стартового города или юнитов, нужных видео или базовых картинок фракции — вылеты при запуске партии или нажатии «Новая игра» [ВИКИ].

## Город и предмет

`city`: `traits`, `actions`; `item` (только оригинал): `actions`, `traits` [ОБРАЗЕЦ].
