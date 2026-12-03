# LOCALIZATION — тексты

> Назначение: формат локализации и правила игровых текстов. Правка — только по `DOC_RULES.md`.

## Формат

`Data/Core/Languages/<Язык>/<Раздел>.xml`:

```xml
<language>
  <entry name="Tyranids/SynapseCreature" value="Synapse Creature"/>
  <entry name="Tyranids/SynapseCreatureDescription" value="…"/>
  <entry name="Tyranids/SynapseCreatureFlavor" value="…"/>
</language>
```

Образцы — `ORIGINAL VANILLA FILES/Core/Languages/English/`.

- Ключ = имя объекта; `Description` — краткое описание, `Flavor` — лор. Раздел по типу: `Actions`, `Traits`, `Upgrades`, `Units`, `Buildings`, `Weapons`, `Features`. Одинаковый ключ в разных разделах допустим [ОБРАЗЕЦ] `Actions.xml` (стр. 983), `Traits.xml` (стр. 1871).
- Имя юнита в подсказке берётся из `Units.xml`, где ключ может ссылаться на `Buildings.xml` [ОБРАЗЕЦ] `Units.xml` (стр. 195). Новому юниту-зданию (штаб) нужны оба: только `Buildings.xml` дал «?» [ТЕСТ].
- Значение может ссылаться на ключ: `value="<string name='Traits/BlastDescription'/>"`; сырой тег внутри `value` строгий парсер не принимает, игра принимает [ОБРАЗЕЦ]. Ссылки разрешаются после загрузки языковых файлов всех модов [ВИКИ].
- Внутри `value` — только одинарные кавычки; `&amp;`, `&quot;` в оригинале не используются [ОБРАЗЕЦ].
- Список языков — `Languages.xml`; в AIO есть English, French, Russian.
- Нет `Description`/`Flavor` у нового элемента — вылет в компендиуме [ВИКИ].

## Правила

1. RU и EN править парой, ключи сверять; новому объекту ключи добавить, у удалённого убрать неиспользуемые.
2. Текст короткий, игровой: без отчётных формулировок, объяснений реализации и выкладок. При сомнении сокращать.
3. Характеристики из штатных автокарточек оверлея не вписывать и не дублировать в `Description` [ТЕСТ]. Числа, которые оверлей не выводит, но нужны игроку, сверять с XML.
4. Не переносить лор и названия чужих фракций.
