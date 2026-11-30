# 03. Условия

> Назначение: блок `conditions`, логика И/ИЛИ, условие `unitsInRange`. Каталог условий — `09_conditions_catalog.md`. Правка — только по `../DOC_RULES.md`.

## Структура

Условия лежат в `<conditions>`: внутри модификатора, `target`, способности, квеста. Внутри — группы по объекту проверки: `unit`, `tile`, `player`, `building`, `encounter`, `weapon`, `quests` [ОБРАЗЕЦ].

```xml
<conditions>
  <unit>
    <allied/>
  </unit>
</conditions>
```

[ОБРАЗЕЦ: `V:Traits/SistersOfBattle/SaintlyBlessings.xml:6`].

## Логика

- Несколько условий в блоке: должны выполняться все (И) [ВИКИ].
- `match="Any"` на блоке условий или на группе (`unit`, `tile`, …): достаточно одного (ИЛИ); по умолчанию `match="All"` [ВИКИ].
- Теги `noX` — отрицание (`noTrait`, `noFeature`, `noUnit`, `noType`, `noFaction`) [ОБРАЗЕЦ].

## `unitsInRange`

- Форма: `<unitsInRange count="N" range="R">` с дочерними фильтрами (`enemy`, `allied`, `trait`, `noTrait`, `type`) [ОБРАЗЕЦ: `V:Traits/Tyranids/InstinctiveFire.xml:7`].
- `count="0" range="999"` — «ни одного такого на карте» [ОБРАЗЕЦ: `V:Traits/Tyranids/SynapticBacklash.xml:24`].
- Фильтр «тот же владелец» внутри не найден [НЕ ПРОВЕРЕНО]. Записи об обновлениях упоминают условие «юнит того же игрока» без названия тега [ВИКИ]: искать в образцах до утверждения, что фильтра нет.
- В блоке стоимости/содержания найма условие, зависящее от юнита на карте, вызвало вылет [ТЕСТ]. Такое условие переносить в трейт, который выдан юниту на поле (процедура).
