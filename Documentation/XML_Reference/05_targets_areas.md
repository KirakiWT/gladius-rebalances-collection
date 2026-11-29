# 05. Цели и области

## Блоки целей способности

- `beginTargets` — цели в момент применения. Дети: `selfTarget` (сам носитель) и `target` (выбираемая цель).
- `endTargets` — цели в точке завершения (прыжки, проходы: `webwayTravel`, `jumpPack`, `cultistSacrifice`).
- В оружии `target` лежит прямо в `weapon` (`<target rangeMax="2"/>`, образец `V:Weapons/Boltgun.xml:17`).

## Атрибуты `target`

По данным: `rangeMax` (1…12, `-1` у 125 случаев), `rangeMin`, `range`, `lineOfSight` (23), `sighted="0"` (7). Внутри — `conditions` (фильтр цели) и `areas`.

## Области (`areas/area`)

```xml
<selfTarget>
  <areas>
    <area affects="Tile" radius="1" excludeRadius="0">
      <modifiers><modifier><effects> ... </effects></modifier></modifiers>
    </area>
  </areas>
</selfTarget>
```

| Атрибут | Значения в данных |
|---|---|
| `affects` | `Unit` (1372), `Tile` (917), `City` (12), `UnitAction` (4), `Player` (3) |
| `radius` | радиус в клетках; без атрибута — одна клетка/цель (по примерам) |
| `excludeRadius` | `0` (242), `1`, `2` — исключить центр или внутренний круг; образец `V:Units/Tyranids/Zoanthrope.xml:109` |
| `radiusMin`/`radiusMax` | 10 случаев; смысл по образцам не выяснен |

Внутри `area` — `modifiers` с обычными модификаторами; условия на модификаторе фильтруют, к кому из попавших применять эффект.

Где встречаются `areas`: `selfTarget`, `target`, `feature` (область вокруг объекта на клетке), трейт (1 случай). Блок событий `onUnitDisappeared`, `onEnemyKilledSelf`, `onUnitDisembarked`, `onTransportEmbarked` содержит `area` напрямую.

## Практика

- Аура юнитов: `affects="Unit"` + `addTrait`. Аура клеток/территории: `affects="Tile"` + `addFeature`/`removeFeature`.
- Эффект уровня `Tile`, который требует юнита (например, эффект трейта-метки), на пустой клетке приводил к вылету (опыт пользователя): ограничивать такой эффект условиями на юнита (`unit/...`) или выбирать `affects="Unit"`.
- Фильтры дальности `target` у прыжков движок мог игнорировать (см. `04`).
