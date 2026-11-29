# 01. Типы файлов и ссылки между ними

## Корни и папки

Каждый игровой объект — отдельный `.xml` в `Data/World/<Папка>/`. Корневой тег зависит от папки (подсчёт по V+A+D, см. `12_object_types_catalog.md`):

| Папка | Корень | Что описывает |
|---|---|---|
| `Units` | `unit` | юнит: модель, оружие, модификаторы, действия, трейты |
| `Weapons` | `weapon` | оружие: эффекты, дальность цели, трейты |
| `Traits` | `trait` | трейт: модификаторы и события |
| `Upgrades` | `upgrade` | технология: позиция в древе, иконка, требования, эффекты |
| `Buildings` | `building` | здание: модификаторы, производство, действия |
| `Cities` | `city` | базовый город фракции |
| `Factions` | `faction` | фракция: ресурсы, музыка, стартовые юниты, квесты, общие действия |
| `Features` | `feature` | объект на клетке: территория, ресурс, руины и т.п. |
| `Items` | `item` | предмет героя (только оригинал) |
| `Blueprints` | менеджеры | общие значения и настройки |

## Имена и ссылки

- Имя объекта — путь внутри папки без `.xml`: файл `Traits/Tyranids/SynapseLink.xml` → имя `Tyranids/SynapseLink`. Ссылки идут по имени: `<addTrait name="Tyranids/SynapseLink"/>`, `<produceUnit unit="Tau/RazorsharkStrikeFighter"/>`.
- Способности (`genericUnitAbility`, `useWeapon` и др.) не имеют своих файлов: имя задаётся атрибутом `name` прямо в `<actions>` юнита и служит ключом локализации (`Core/Languages/*/Actions.xml`).
- `requiredUpgrade="Имя"` на элементе означает, что элемент действует только при изученной технологии (файл в `Upgrades/`). Образец: `V:Buildings/Tau/Aircraft.xml:36`.
- Отсутствующая ссылка (опечатка в имени, удалённый файл) — частая причина падения; перед удалением объекта искать все ссылки на его имя по всем слоям.

## Расширение файла: `.xml.ext`

Файл `Имя.xml.ext` загружается после `Имя.xml` базового слоя и дополняет его, не требуя копировать содержимое базы (запись о релизе 1.5.4 на форуме Slitherine; в репозитории так построены `D:Traits/ChaosSpaceMarines/PrinceOfChaos.xml.ext`, `D:Weapons/HeavyStubber.xml.ext`, `S:Blueprints/WorldGenerator/Wildlife.xml.ext`). Что в `.ext` лежит списком (модификатор, трейт, `pack`), добавляется. Как поведёт себя совпадающий атрибут или значение — в репозитории не подтверждено: проверять тестом.

## Менеджеры (`World/Blueprints`)

- `UnitTypeManager.xml` — `defaultModifiers` со значениями юнита по умолчанию (`movementMax base=3`, `moraleMax base=6`, …). Образец `V:Blueprints/UnitTypeManager.xml:3`.
- `TraitTypeManager`, `UpgradeManager` — `fallback="Missing"`: запасной объект (`Missing.xml`).
- `FactionManager.xml` — палитра цветов фракций.
- `WorldParameters.xml`, `WorldGenerator/` — параметры мира и генерации; правка `WorldParameters.xml` по сведениям вики приводит к падению при «Новая игра», если сделана неверно (интернет).

## Устройство мода

`Mod/Data/{Core,World,Video,Scene,Audio}`, `Preview.jpg`, `SteamID.txt`. Локализация — `Data/Core/Languages/<Язык>/*.xml` (см. `../LOCALIZATION.md`). `Video` — модели, текстуры, анимации: в него не входить и XML моделей не менять.
