# 04. Действия (`<actions>`)

> Назначение: блок `actions`, пассивки, перезарядка, ограничения движка. Каталог типов — `10_actions_catalog.md`. Правка — только по `../DOC_RULES.md`.

## Общее

- Тег — тип действия (`attack`, `produceUnit`, `genericUnitAbility`…); логика типа в движке, XML задаёт параметры и блоки [ОБРАЗЕЦ] [ВИКИ].
- Где какой тип встречается (здания, города, фракции, предметы) — раздел «По корням» в `10_actions_catalog.md`. Тип вне корней с образцом — `[НЕТ ОБРАЗЦА]`.
- Общие атрибуты способностей: `name` (ключ локализации), `icon`, `cooldown`, `consumedActionPoints`, `consumedMovement`, `requiredUpgrade`, `passive`, `rank`/`rankMax`, `weaponSlotName` [ОБРАЗЕЦ].
- Служебные действия юнита `attack`, `move`, `die`, `idle` задают анимации и звуки в `<model><action/>` [ОБРАЗЕЦ: `V:Units/Tau/Ethereal.xml`]. Пути брать только из существующих образцов; ресурсы в `Video` не создавать.

## Пассивные способности

- `passive="1"` — применяется без нажатия [ОБРАЗЕЦ: `V:Units/Tyranids/Zoanthrope.xml:88`: `genericUnitAbility` → `beginTargets/selfTarget/areas/area` → `addTrait`].
- Пассивка без эффектов сохраняет `beginTargets/selfTarget` с пустым `areas` (образец отключён и скрыт) [ОБРАЗЕЦ] `V:Units/Necrons/TriarchStalker.xml:149`; включённая подсказка с пустым `areas` [НЕ ПРОВЕРЕНО].
- Запуск по ходу — `quantumShielding` с `perTurnProcessUseConditions` [ОБРАЗЕЦ: `A:Units/ChaosSpaceMarines/KhorneBerzerker.xml:122`]. Срабатывания «каждый ход» не найдено — не обещать (`14`).
- Связь срабатывания пассивки с «выходом из перезарядки» из записей об обновлениях [ВИКИ] — вывод [НЕ ПРОВЕРЕНО].

## Перезарядка

`cooldown="N"`; `sharedCooldowns` — общая перезарядка группы [ОБРАЗЕЦ]; эффект `cooldown` (`add`, `mul`, `max`) меняет её [ВИКИ]; условия `cooldownAction`/`noCooldownAction` — `09_conditions_catalog.md`.

## Порядок объявления

В `unit` блок `<actions>` идёт после `<modifiers>`, `<strategyModifiers>` и модели [ОБРАЗЕЦ: `V:Units/Tau/Ethereal.xml`]. Влияние порядка способностей на меню повышения уровня относительно `shop`/`levelUp` — [НЕ ПРОВЕРЕНО].

## Движковые типы

- `jumpPack`, `daJump`, `webwayTravel`, `dimensionalCorridor`, `warpJumpGenerator` — встроенные перемещения; фильтры целей и дальности движок может не соблюдать [ТЕСТ] (`14`).
- `target sighted="0"` — цель не требует видимости [ВИКИ].
- `genericUnitAbility` в зданиях, городах и фракциях V/A не встречается [ОБРАЗЕЦ].
