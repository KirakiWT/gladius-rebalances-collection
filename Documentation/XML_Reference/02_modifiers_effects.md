# 02. Модификаторы и эффекты

> Назначение: структура `modifier`/`effects`, атрибуты значений, ранги. Правка — только по `../DOC_RULES.md`.

## Структура

```xml
<modifiers>
  <modifier visible="0" requiredUpgrade="Фракция/Технология">
    <conditions> … </conditions>   <!-- необязательно -->
    <effects>    … </effects>
  </modifier>
</modifiers>
```

[ОБРАЗЕЦ: `V:Units/Tau/Ethereal.xml` (базовые значения), `V:Traits/Tyranids/InstinctiveFire.xml:4` (условие и эффект)].

- `visible="0"` стоит почти на всех служебных модификаторах (базовые статы). Что он скрывает в подсказке, не проверялось [НЕ ПРОВЕРЕНО].
- `requiredUpgrade` — модификатор действует при изученной технологии [ОБРАЗЕЦ].
- `randomEffects count="N"` вместо `effects` — случайный выбор N эффектов [ОБРАЗЕЦ: `V:Units/ChaosSpaceMarines/MasterOfPossession.xml:263`].
- Контейнеры и события (`modifiers`, `strategyModifiers`, `perTurnModifiers`, `on…`) — `11_containers_catalog.md`.

## Атрибуты значений

| Атрибут | Смысл |
|---|---|
| `base` | базовое значение; заменил устаревший `set` [ВИКИ] |
| `set` | устарел в пользу `base`; не перекрывает `add` [ВИКИ]; встречается в AIO [ОБРАЗЕЦ] |
| `add` | прибавка (отрицательная — вычитание) [ВИКИ] |
| `mul` | процент от базового значения; все `mul` складываются между собой: `+0.5` и `-0.5` дают ноль [ВИКИ]; совместная формула с `add` не описана [НЕ ПРОВЕРЕНО] |
| `min` / `max` | нижняя / верхняя граница; можно указать одну [ВИКИ] |
| `addMin`+`addMax`, `mulMin`+`mulMax`, `minMin`+`minMax` | значение зависит от ранга (способности героев) [ВИКИ] |
| `durationMin`+`durationMax` | встречается у `addTrait`; зависимость от ранга [НЕ ПРОВЕРЕНО] |

### Ранги

Трейт задаёт `rankMax`, эффект — пару Min/Max: `V:Traits/SistersOfBattle/SaintlyBlessings.xml:12` [ОБРАЗЕЦ]. Способность, выдающая такой трейт, держит `rank="-1" rankMax="N"` [ОБРАЗЕЦ: `V:Units/SistersOfBattle/SaintCelestine.xml:253`]. Линейность изменения между рангами [НЕ ПРОВЕРЕНО].

Число в Min может быть больше числа в Max: `addMin="-2" addMax="-6"` [ОБРАЗЕЦ: `V:Units/SpaceMarines/Chaplain.xml:164`]. При правке сохранять задуманное направление изменения эффекта по рангам.

`addUnit` принимает `levelMin`/`levelMax` [ОБРАЗЕЦ] `V:Units/Tyranids/Tervigon.xml:205`. Смена `levelMax` меняет уровень призыва на старшем ранге [НЕ ПРОВЕРЕНО].

## Эффекты-действия

`addTrait`, `removeTrait`, `addFeature`, `removeFeature`, `addUnit`, `removeUnit`, `changePlayer`, `foundCity`, `processUse`, `consumeResources`, `reveal`, `effect` — описание в `08_effects_catalog.md`.

- `addTrait duration="N"` — временный трейт, без `duration` — постоянный [ОБРАЗЕЦ].
- Ванильный `V:Units/Tyranids/Malanthrope.xml:154` удаляет одни Feature и добавляет другой; повтор того же имени ванилью не подтверждён [ОБРАЗЕЦ]. Пара `removeFeature` и `addFeature` того же имени в пассивке с областью обновляла территорию при перемещении [ТЕСТ].
- Эффект уровня клетки (`affects="Tile"`) на пустой клетке дважды закончился вылетом `tile.getUnit()` [ТЕСТ]; причина [НЕ ПРОВЕРЕНО].
- `effect` (`blueprint`, `bone`, `position`) — визуальный эффект [ОБРАЗЕЦ].
- Стоимость и содержание модифицируются трейтами и технологиями [ВИКИ].

## Итоговое значение

Результат — база, модификаторы всех источников и настройки партии. При сверке цифр пересчитывать от базы; целевое число, названное пользователем, важнее расчёта.
