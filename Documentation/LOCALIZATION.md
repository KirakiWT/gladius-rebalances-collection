# LOCALIZATION — тексты

> Назначение: формат файлов локализации и правила игровых текстов. Правка — только по `DOC_RULES.md`.

## Формат

Файлы `Data/Core/Languages/<Язык>/<Раздел>.xml`:

```xml
<language>
  <entry name="Tyranids/SynapseCreature" value="Synapse Creature"/>
  <entry name="Tyranids/SynapseCreatureDescription" value="…"/>
  <entry name="Tyranids/SynapseCreatureFlavor" value="…"/>
</language>
```

Образцы: `ORIGINAL VANILLA FILES/Core/Languages/English/Actions.xml` (стр. ~1164), `Upgrades.xml` (~2135), `Units.xml` (~823).

- Ключ = имя объекта; `Description` — краткое описание, `Flavor` — лор. Объекты разных типов лежат в своих файлах: способности — `Actions.xml`, трейты — `Traits.xml`, технологии — `Upgrades.xml`, юниты — `Units.xml`, здания — `Buildings.xml`, оружие — `Weapons.xml`, Feature — `Features.xml`.
- Имя юнита в подсказке берётся из `Units.xml`; там ключ юнита ссылается на ключ `Buildings.xml` [ОБРАЗЕЦ] `ORIGINAL VANILLA FILES/Core/Languages/English/Units.xml` (стр. 195), `Buildings.xml` (стр. 105).
- Новому юниту, в том числе второму типу штаба, нужны ключи в обоих файлах; запись только в `Buildings.xml` оставила «?» в подсказке [ТЕСТ].
- Ключ способности и ключ трейта могут совпадать: они лежат в разных файлах [ОБРАЗЕЦ] `ORIGINAL VANILLA FILES/Core/Languages/English/Actions.xml` (стр. 983), `Traits.xml` (стр. 1871).
- Значение может ссылаться на другой ключ: `value="<string name='Traits/BlastDescription'/>"` (в значении допускается сырой тег `<string …/>`; строгие XML-парсеры такие файлы не принимают, игра принимает [ОБРАЗЕЦ]).
- Список языков — `Languages.xml` (`English`, `Russian`, `French`, `German`, `SimplifiedChinese`, `Spanish`). В AIO есть English, French, Russian; в Rework — по составу пакета.
- Нет `Description`/`Flavor` у нового элемента: вылет при открытии компендиума [ВИКИ].
- Ссылки `<string>` разрешаются после загрузки всех языковых файлов всех модов [ВИКИ].

## Правила

1. RU и EN править парой; ключи сверять по обоим файлам.
2. Новый объект — добавить ключи в соответствующий раздел; удалённый — убрать ключи (проверить, что нигде не используются).
3. Текст короткий, игровой; без отчётных пояснений, формулировок «как реализовано», числовых выкладок. При сомнении сокращать существующее.
4. Числа в описании должны совпадать с XML; при смене значения обновлять текст.
5. Не копировать чужой лор и названия других фракций в описания своей.
6. Внутри `value` двойные кавычки не использовать: в оригинале внутренние кавычки одинарные (`<string name='…'/>`), экранирующих сущностей (`&amp;`, `&quot;`) там нет.
