# 06. Трейты и Feature

> Назначение: структура трейта и Feature, события, периодические модификаторы. Контейнеры — `11_containers_catalog.md`. Правка — только по `../DOC_RULES.md`.

## Трейт (`Traits/<Фракция>/<Имя>.xml`)

```xml
<trait category="Buff" rankMax="2" icon="…" alwaysVisible="1" stacking="1">
  <modifiers> … </modifiers>
  <perTurnModifiers endure="0"> … </perTurnModifiers>
  <onTraitRemovedModifiers> … </onTraitRemovedModifiers>
</trait>
```

- Корневые атрибуты: `category` (`Buff`/`Debuff`), `icon`, `alwaysVisible`, `visibilityCategory`, `rankMax`, `visible`, `alwaysColored`, `stacking` [ОБРАЗЕЦ]; перечень и частоты — `12_object_types_catalog.md`.
- Трейт выдаётся эффектом `addTrait` или перечисляется в `<traits>` юнита, оружия, здания, Feature, предмета, города; `requiredUpgrade` в перечислении ограничивает трейт технологией [ОБРАЗЕЦ].
- Пустой трейт-метка допустим и служит маркером для условий (`unit/trait`) [ОБРАЗЕЦ]; руководство Steam: трейты — основной «язык» моддера [ФОРУМ].
- `stacking="1"`: [ОБРАЗЕЦ: `V:Traits/AdeptusMechanicus/RadSaturation.xml:4`]; поведение при повторной выдаче без него — [НЕ ПРОВЕРЕНО].
- Обычная атака накладывает `SoulBlazed` через явный `addTrait` в `onCombatOpponentModifiers` [ОБРАЗЕЦ] `V:Traits/SoulBlaze.xml:3`.
- В игровом тесте прямой урон поверхности через `weaponDamage` сам по себе не наложил `SoulBlazed` [ТЕСТ], результат пользователя.
- Если атакой и клеткой можно наложить один статус, проверять оба порядка событий. Причина ранее наблюдавшихся повторных значков горения не установлена [НЕ ПРОВЕРЕНО].
- `perTurnModifiers endure="0"` — периодические эффекты носителя [ОБРАЗЕЦ: `V:Traits/Tau/AutomatedRepairSystem.xml:3`]. Запуск отсюда обновления территорий `addFeature` в конце хода не сработал [ТЕСТ].
- `onTraitRemovedModifiers` [ОБРАЗЕЦ: `V:Traits/Summon.xml:15`: `removeUnit` при снятии]. Как инициатор периодического запуска — [НЕ ПРОВЕРЕНО].

## Feature (`Features/<Имя>.xml`)

```xml
<feature category="Resource" explorable="1">
  <model><simpleModel mesh="…" material="…"/></model>
  <areas><area affects="Tile" radius="1"> … </area></areas>
  <modifiers> … </modifiers>
  <traits> … </traits>
</feature>
```

[ОБРАЗЕЦ: `A:Features/FermentationPool.xml:10`]. Корневые атрибуты и дети — `12_object_types_catalog.md`.

- Feature ставится эффектом `addFeature name duration`; проверка — условия `tile/feature`, `tile/noFeature` [ОБРАЗЕЦ].
- `modifiers` Feature задают эффекты клетки, `areas` — окрестности [ОБРАЗЕЦ].
- Новым Feature нужны существующие ресурсы `model`; модели и текстуры не создавать (`Video` не менять).
- Начинать новую партию после правок: часть данных мира хранится в сохранениях [ВИКИ].
