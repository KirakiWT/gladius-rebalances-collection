# XML_Reference — справочник XML Gladius

> Назначение: какая XML-конструкция существует, как устроена и где образец. Правка — только по `../DOC_RULES.md`.

Слои: `V` — `ORIGINAL VANILLA FILES/World/`; `A` — `Faction Reworks All-In-One Fixed + Eradication Integrated/Data/World/`; `D` — `Chaos Demons Faction Rework [FRAIO Integration]/Data/World/`; `S` — `Faction Reworks - Suppressive Neutrals Addon/Data/World/`. Образцы правильности — только `V` и `A`.

## Что открыть

| Нужно | Файл |
|---|---|
| конструкцию под задачу | `13_examples_index.md` |
| конкретный тег | `08` эффекты, `09` условия, `10` действия, `11` контейнеры, `12` корни (большие: искать `grep` по имени тега, не читать целиком) |
| устройство | `01` файлы и ссылки, `02` модификаторы, `03` условия, `04` действия, `05` цели и области, `06` трейты и Feature, `07` юнит, оружие, здание, технология, фракция |
| что проверено в игре | `14_tested_patterns.md` |

`08`–`13` генерирует `tools/build_catalogs.py`; вручную не править.

## Легенда каталогов

- «Где»: `V`, `A`, `D`; `·` — нет в этом слое. «Всего» — число использований. Атрибуты и дочерние блоки перечислены по убыванию частоты.
- «Назначение» заполнено лишь там, где есть основание; «—» — известно только название.
- Учтены `.xml` под `World/` в V+A+D, разобранные строгим парсером; `.xml.ext` и ошибки разбора не считаются.

## Пределы метода

- Метки — `../DOC_RULES.md`, п. 2; образец подтверждает синтаксис, не поведение.
- Логика типов действий заложена в движок, XML задаёт параметры; своих тегов движок не принимает [ВИКИ].
- Строгий парсер не принимает [ОБРАЗЕЦ]: `V:Upgrades/Tau/RipykaVa.xml`, `V:Items/UltraWidebandAuspex.xml`, `V:Traits/OrkoidFungusFood.xml`, `V:Traits/ChaosSpaceMarines/RunesOfTheBloodGod.xml`, `A:Units/SistersOfBattle/Dialogus.xml`, `A:Units/Eldar/Wraithblade.xml`, `A:Units/Tyranids/HiveTyrant.xml`, `A:Traits/Tyranids/BioAdaptationSporeburstCarapace.xml`, `A:Traits/Tyranids/BioAdaptationSporeburstCarapaceAura.xml`, `A:Traits/Tyranids/MassIncubation.xml`. `Dialogus.xml` работает в игре [ТЕСТ].
