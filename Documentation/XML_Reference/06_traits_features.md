# 06. Трейты и Feature

## Трейт (`Traits/<Фракция>/<Имя>.xml`)

```xml
<trait category="Buff" rankMax="2" icon="Actions/Tau/Kauyon" alwaysVisible="1" stacking="1">
  <modifiers> ... </modifiers>
  <perTurnModifiers endure="0"> ... </perTurnModifiers>
  <onTraitRemovedModifiers> ... </onTraitRemovedModifiers>
</trait>
```

Корневые атрибуты (V+A+D): `category` (`Buff` 781 / `Debuff` 142), `icon`, `alwaysVisible`, `visibilityCategory` (`Building`, `Weapon`, `Tile`, `Unit`, `None`), `rankMax`, `visible`, `alwaysColored`, `stacking` (11, образец `V:Traits/AdeptusMechanicus/RadSaturation.xml:4`).

- Трейт выдаётся эффектом `addTrait` (с `duration` или навсегда) или перечислением в `<traits>` юнита, оружия, здания, Feature, предмета, города. В перечислении `requiredUpgrade` ограничивает трейт технологией.
- Действие трейта — его `modifiers`. Пустой трейт-метка (без блоков) тоже допустим и используется как маркер для условий (`unit/trait`).
- Без `stacking="1"` повторная выдача того же трейта — не складывается (по назначению атрибута; поведение не тестировалось).
- `perTurnModifiers endure="0"` — периодический эффект носителя; образец: `V:Traits/Tau/AutomatedRepairSystem.xml:3` (`hitpoints add=2`). Попытка запускать из `perTurnModifiers` обновление `addFeature` территорий в конце хода в тесте пользователя не сработала (в проверенной конфигурации).
- Сводка событий `on…` — `11_containers_catalog.md`. Образец удаления юнита при снятии трейта: `V:Traits/Summon.xml:15`. Идея «временный трейт — истечение — `onTraitRemovedModifiers` — `processUse`» обсуждалась как кандидат для периодического запуска, в игре не проверялась.

## Feature (`Features/<Имя>.xml`)

```xml
<feature category="Resource" explorable="1">
  <model><simpleModel mesh="…" material="…" groundMaterial="…"/></model>
  <areas><area affects="Tile" radius="1"> … </area></areas>
  <modifiers> … </modifiers>
  <traits> … </traits>
</feature>
```

Образец `A:Features/FermentationPool.xml:10`. Корневые атрибуты: `category` (`Resource`, `Building`, `Ground`, `HolySite`, `River`, `Rocks`, `NecronTomb`), `explorable`, `blockingSight`, `ambientSound*`, `audioEffectSystem`, `icon`, `visible`, `removeOnExplore`, `exploreCooldown`. Дети: `model`, `traits`, `modifiers`, `areas`, `vegetation`, `rewards`, `rocks`, `ground`, `decals`, `exploreConditions`, `items`.

- Feature размещается на клетке эффектом `addFeature name duration`. Для проверок «на клетке есть/нет» — условия `tile/feature`, `tile/noFeature`, `tile/noFeatureCategory`.
- `modifiers` Feature задают эффекты самой клетки (образец: ресурсы, лояльность, рост); `areas` — эффекты окрестности.
- Новые Feature требуют корректных `model`/`simpleModel` с существующими ресурсами; создавать модели и текстуры нельзя (папка `Video` не изменяется).
- После правки Feature проверять в новой партии: игра могла хранить прежние объекты в сохранениях (практика, не подтверждено документацией).
