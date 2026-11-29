# 03. Условия

## Структура

Условия живут в `<conditions>`: внутри модификатора, внутри `target` (фильтр цели), внутри способности, квестов. Внутри — группа по объекту проверки: `unit`, `tile`, `player`, `building`, `encounter`, `weapon`, `quests`.

```xml
<conditions>
  <unit>
    <allied/>
    <faction name="ChaosDaemons_MT"/>
  </unit>
</conditions>
```
Образец: `D:Traits/ChaosSpaceMarines/PrinceOfChaos.xml.ext`; такая же форма в `V:Traits/SistersOfBattle/SaintlyBlessings.xml`.

## Правила чтения

- Условия внутри одной группы — совместное требование (в примерах несколько условий подряд работают как «и»).
- Режим `match="Any"` на группе (`unit` 153, `opponent` 32, `weapon` 10, `tile` 2) — по названию «любое из»; в репозитории режим не проверялся тестами.
- Теги вида `noX` — отрицание (`noTrait`, `noFeature`, `noUnit`, `noType`, `noFaction`).
- Условия, зависящие от наличия юнита на карте (`unitsInRange`, `unit/trait`), нельзя безопасно ставить в блоки, вычисляемые до появления юнита (стоимость найма, содержание): один случай завершился вылетом (по разбору лога в чате: стек в `UnitsInRangeCondition` при подсказке найма). Такое условие переносить в трейт, который выдаётся юниту уже на поле.

## `unitsInRange`

`<unitsInRange count="N" range="R">` с дочерними фильтрами (`enemy`, `allied`, `trait`, `noTrait`, `type`). Образцы: `V:Traits/Tyranids/InstinctiveFire.xml:7` (соседи, `range=1`), `V:Traits/Tyranids/SynapticBacklash.xml:24` (`count="0" range="999"` — «нет ни одного такого на карте»). Фильтра «тот же владелец» в данных не обнаружено; не подтверждено, что он отсутствует.

## Каталог

Полный перечень условий с атрибутами и примерами — `09_conditions_catalog.md`.
