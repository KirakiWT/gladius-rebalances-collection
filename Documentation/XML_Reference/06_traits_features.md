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
- Статус при атаке накладывается явным `addTrait` в `onCombatOpponentModifiers` [ОБРАЗЕЦ] `V:Traits/SoulBlaze.xml:3`; прямой `weaponDamage` поверхности статус оружия сам не наложил [ТЕСТ].
- Если статус дают несколько источников (атака, клетка), проверять оба порядка событий; причина повторных значков [НЕ ПРОВЕРЕНО].
- `perTurnModifiers endure="0"` — периодические эффекты носителя [ОБРАЗЕЦ: `V:Traits/Tau/AutomatedRepairSystem.xml:3`]; не все эффекты отсюда срабатывают (`14`).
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
- Новым Feature брать только существующие ресурсы `model`.
