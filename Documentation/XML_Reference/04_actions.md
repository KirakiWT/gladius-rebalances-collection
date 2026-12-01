# 04. Действия (`<actions>`)

> Назначение: блок `actions`, пассивки, перезарядка, ограничения движка. Каталог типов — `10_actions_catalog.md`. Правка — только по `../DOC_RULES.md`.

## Общее

- Тег — тип действия (`attack`, `produceUnit`, `genericUnitAbility`…); логика типа в движке, XML задаёт параметры и блоки [ОБРАЗЕЦ] [ВИКИ].
- Где какой тип встречается (здания, города, фракции, предметы) — раздел «По корням» в `10_actions_catalog.md`. Тип вне корней с образцом — `[НЕТ ОБРАЗЦА]`.
- Общие атрибуты способностей: `name` (ключ локализации), `icon`, `cooldown`, `consumedActionPoints`, `consumedMovement`, `requiredUpgrade`, `passive`, `rank`/`rankMax`, `weaponSlotName` [ОБРАЗЕЦ].
- Служебные действия юнита `attack`, `move`, `die`, `idle` задают анимации и звуки в `<model><action/>` [ОБРАЗЕЦ: `V:Units/Tau/Ethereal.xml`]. Пути брать только из существующих образцов; ресурсы в `Video` не создавать.

## Пассивные способности

- Пассивный `genericUnitAbility` без эффектов в оригинале сохраняет `beginTargets/selfTarget/areas` с пустым `areas`. Пример отключён и скрыт [ОБРАЗЕЦ] `V:Units/Necrons/TriarchStalker.xml:149`.
- Отображение включённой пассивной подсказки с пустым `areas` требует отдельной проверки в игре [НЕ ПРОВЕРЕНО].
- `passive="1"` — применяется без нажатия [ОБРАЗЕЦ: `V:Units/Tyranids/Zoanthrope.xml:88`: `genericUnitAbility` → `beginTargets/selfTarget/areas/area` → `addTrait`].
- Условия запуска по ходу — `perTurnProcessUseConditions`, носитель — `quantumShielding` [ОБРАЗЕЦ: `A:Units/ChaosSpaceMarines/KhorneBerzerker.xml:122`].
- Пассивка в конце хода с `cooldown="1"` срабатывала раз в два хода; без `cooldown` — только при перемещении; `cooldown add="-1"` и `notMovedThisTurn` не помогли [ТЕСТ]. Способа «каждый ход» не найдено; не обещать.
- Записи об обновлениях говорят о пассивках, «выходящих из перезарядки» [ВИКИ]; связь срабатывания пассивки с перезарядкой — вывод [НЕ ПРОВЕРЕНО].

## Перезарядка

`cooldown="N"`; `sharedCooldowns` — общая перезарядка группы [ОБРАЗЕЦ]; эффект `cooldown` (`add`, `mul`, `max`) меняет её [ВИКИ]; условия `cooldownAction`/`noCooldownAction` — `09_conditions_catalog.md`.

## Порядок объявления

В `unit` блок `<actions>` идёт после `<modifiers>`, `<strategyModifiers>` и модели [ОБРАЗЕЦ: `V:Units/Tau/Ethereal.xml`]. Влияние порядка способностей на меню повышения уровня относительно `shop`/`levelUp` — [НЕ ПРОВЕРЕНО].

## Движковые типы

- `jumpPack`, `daJump`, `webwayTravel`, `dimensionalCorridor`, `warpJumpGenerator` — встроенные перемещения. Фильтр цели `warpJumpGenerator` не ограничивал выбор клеток [ТЕСТ]; `dimensionalCorridor` работал с точкой назначения, помеченной трейтом [ТЕСТ].
- `useWeapon` выбирает цели-противники, пустую клетку не принимает [ТЕСТ].
- `target sighted="0"` — цель не требует видимости [ВИКИ].
- `genericUnitAbility` в зданиях, городах и фракциях в V/A не встречается [ОБРАЗЕЦ].
