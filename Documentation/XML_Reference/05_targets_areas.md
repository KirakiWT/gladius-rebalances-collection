# 05. Цели и области

> Назначение: `beginTargets`, `endTargets`, `target`, `areas`, `area`. Правка — только по `../DOC_RULES.md`.

## Блоки целей

- `beginTargets` — цели в момент применения: `selfTarget` (носитель) и `target` (выбираемая цель) [ОБРАЗЕЦ].
- `endTargets` — цели в точке завершения (прыжки, проходы) [ОБРАЗЕЦ].
- В оружии `target` лежит прямо в `weapon` [ОБРАЗЕЦ: `V:Weapons/Boltgun.xml:17`].

## Атрибуты `target`

`rangeMax`, `rangeMin`, `range`, `lineOfSight`, `sighted="0"` (цель не требует видимости [ВИКИ]); внутри — `conditions` (фильтр цели) и `areas` [ОБРАЗЕЦ]. Значения и частоты — `12_object_types_catalog.md`, `10_actions_catalog.md`.

## Области (`areas/area`)

```xml
<selfTarget>
  <areas>
    <area affects="Tile" radius="1" excludeRadius="0">
      <modifiers><modifier><effects> … </effects></modifier></modifiers>
    </area>
  </areas>
</selfTarget>
```

| Атрибут | Значения по данным |
|---|---|
| `affects` | `Unit`, `Tile`, `City`, `UnitAction`, `Player` [ОБРАЗЕЦ] |
| `radius` | радиус в клетках [ОБРАЗЕЦ]; без атрибута — смысл по примерам не выяснен [НЕ ПРОВЕРЕНО] |
| `excludeRadius` | `0`, `1`, `2`; образец `0` — `V:Units/Tyranids/Zoanthrope.xml:109`; смысл «исключить центр/внутренний круг» — [НЕ ПРОВЕРЕНО] |
| `radiusMin`/`radiusMax` | редкая пара; смысл не выяснен [НЕ ПРОВЕРЕНО] |

Внутри `area` — `modifiers` с обычными модификаторами; условия модификатора фильтруют, к кому применять эффект [ОБРАЗЕЦ]. Блоки событий (`onUnitDisappeared`, `onEnemyKilledSelf`, `onUnitDisembarked`, `onTransportEmbarked`) содержат `area` напрямую [ОБРАЗЕЦ].

## Практика

- Аура юнитов: `affects="Unit"` и `addTrait`; территория: `affects="Tile"` и `addFeature`/`removeFeature` [ОБРАЗЕЦ].
- Эффект уровня `Tile`, требующий юнита, на пустой клетке закончился вылетом [ТЕСТ]; причина [НЕ ПРОВЕРЕНО]. Ограничивать условиями на юнита или выбирать `affects="Unit"` (процедура).
- Фильтры дальности у прыжков движок мог игнорировать [ТЕСТ].
