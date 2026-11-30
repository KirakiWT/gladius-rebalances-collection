# XML_Reference — справочник XML-инструментов Gladius

> Назначение: найти, какая XML-конструкция существует, как устроена и где лежит образец. Правка — только по `../DOC_RULES.md`.

Собран по `V` (оригинал игры), `A` (AllInOne), `D` (Chaos Demons Rework), `S` (нейтралы). Актуальность — отметка в `../README.md`.

## Как пользоваться

1. Нужен тег — каталоги `08`–`12` (эффекты, условия, действия, контейнеры, корневые типы).
2. Нужна конструкция под задачу — `13_examples_index.md`.
3. Нужно понять устройство — `01`–`07`.
4. Открыть образец `файл:строка` и соседние блоки. Если файл переместился или строки сместились, искать по имени объекта и XML-контексту. В указателе `13_examples_index.md` дан фрагмент для поиска.

## Содержание

| Файл | О чём |
|---|---|
| `01_file_types.md` | типы файлов, имена, ссылки, `.xml.ext`, менеджеры |
| `02_modifiers_effects.md` | `modifier`, `effects`, атрибуты значений, ранги |
| `03_conditions.md` | блок `conditions`, `match`, `unitsInRange` |
| `04_actions.md` | блок `actions`, пассивки, перезарядка, ограничения |
| `05_targets_areas.md` | `beginTargets`, `target`, `areas`, `area` |
| `06_traits_features.md` | трейты и Feature, события |
| `07_units_weapons_buildings_upgrades.md` | юнит, оружие, здание, технология, фракция |
| `08`–`13` | генерируются `tools/build_catalogs.py`, вручную не править |
| `14_tested_patterns.md` | результаты игровых тестов пользователя |

## Метки и образцы

Словарь меток — `../DOC_RULES.md`, п. 2. Образцами правильности служат только `V` и `A`; `D` и `S` показывают состояние модов, но не доказывают конструкцию. Образец подтверждает синтаксис, не поведение.

## Пределы метода

- Каталоги `08`–`12` считают успешно разобранные файлы `.xml` из `World/` в V+A+D. Файлы `.xml.ext` и ошибки разбора в счётчики не входят. В указателе `13_examples_index.md` есть отдельные образцы расширений из D и S.
- Справочник описывает записанное в XML. Логика действий (`jumpPack`, `webwayTravel`, `dimensionalCorridor` и т.д.) заложена в движок; XML задаёт параметры. Своих тегов движок не принимает [ВИКИ].
- Строгий парсер не принимает часть файлов даже в оригинале: `V:Upgrades/Tau/RipykaVa.xml`, `V:Items/UltraWidebandAuspex.xml`, `V:Traits/OrkoidFungusFood.xml`, `V:Traits/ChaosSpaceMarines/RunesOfTheBloodGod.xml`; в AIO — `A:Units/SistersOfBattle/Dialogus.xml`, `A:Units/Eldar/Wraithblade.xml`, `A:Units/Tyranids/HiveTyrant.xml`, `A:Traits/Tyranids/BioAdaptationSporeburstCarapace.xml`, `A:Traits/Tyranids/BioAdaptationSporeburstCarapaceAura.xml`, `A:Traits/Tyranids/MassIncubation.xml` [ОБРАЗЕЦ]. `Dialogus.xml` работает в игре [ТЕСТ].
