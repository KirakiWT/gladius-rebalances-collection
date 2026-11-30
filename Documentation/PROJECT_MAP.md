# PROJECT_MAP — карта репозитория

> Назначение: структура репозитория, слои, границы работ и где что искать. Правка — только по `DOC_RULES.md`.

Репозиторий: `KirakiWT/gladius-rebalances-collection`, ветка `main`. Актуальность — отметка в `README.md`.

## Папки

| Папка | Роль |
|---|---|
| `ORIGINAL VANILLA FILES` | копия оригинальных данных игры; только чтение, эталон для сравнения |
| `Faction Reworks All-In-One Fixed + Eradication Integrated` | базовый интегрированный мод (AIO); образцы правильного XML и ориентир баланса |
| `Chaos Demons Faction Rework [FRAIO Integration]` | актуальный мод фракции демонов Хаоса поверх AIO; рабочий мод проекта |
| `Chaos Demons Faction [FRAIO Integration]` | устаревший пакет демонов: не менять |
| `Fallen Battle Sisters for Chaos` | дополнение (отдельная работа); не трогать, пока задача его не называет |
| `Faction Reworks - Suppressive Neutrals Addon`, `NeutralsPackReference` | нейтралы и справочник по ним |
| `Documentation` | эта документация (правила — `DOC_RULES.md`) |
| `README.md` | общий README репозитория |
| `PROJECT_CONTEXT.md` | краткая карта и проверенные факты (писали нейросети, сверять с XML) |

## Структура мода

`Мод/Data/{Core,World,Video,Scene,Audio}`, `Preview.jpg`, `SteamID.txt`. `World` — игровые объекты (`Units`, `Weapons`, `Traits`, `Upgrades`, `Buildings`, `Cities`, `Factions`, `Features`). `Core/Languages/<Язык>` — тексты. `Video` — ресурсы, не менять.

## Слои и порядок

Игра загружает оригинал, поверх — моды. Файл `*.xml.ext` дополняет базовый файл с тем же именем, не заменяя его (см. `XML_Reference/01_file_types.md`). Демоны Хаоса — отдельная фракция, а не замена AIO и не равна Chaos Space Marines из AIO.

## Где что искать

| Нужно | Смотреть |
|---|---|
| как устроен тег, где образец | `XML_Reference/` (начиная с `README.md`) |
| исходное значение или структура | `ORIGINAL VANILLA FILES/World/...` |
| правильный образец механики | AIO, затем оригинал |
| текущее состояние рабочего мода | `Chaos Demons Faction Rework .../Data/World/...` |
| тексты | `.../Data/Core/Languages/English` и `Russian` |

## Правила имён

Имя объекта — путь без `.xml` (`ChaosSpaceMarines/BloodRage`). Ссылки идут по имени; опечатка в имени — частая причина вылета. Проверять существование цели каждой новой ссылки.
