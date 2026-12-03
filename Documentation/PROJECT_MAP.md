# PROJECT_MAP — карта репозитория

> Назначение: структура репозитория, слои, где что искать. Правка — только по `DOC_RULES.md`.

Репозиторий: `KirakiWT/gladius-rebalances-collection`, ветка `main`.

## Папки

| Папка | Роль |
|---|---|
| `ORIGINAL VANILLA FILES` | оригинальные данные игры (`V`); только чтение |
| `Faction Reworks All-In-One Fixed + Eradication Integrated` | базовый мод AIO (`A`): образцы и ориентир баланса |
| `Chaos Demons Faction Rework [FRAIO Integration]` | рабочий мод демонов Хаоса поверх AIO (`D`) |
| `Chaos Demons Faction [FRAIO Integration]` | устаревший пакет демонов: не менять |
| `Chaos Demons Faction ORIGINAL REF`, `*IMPORT*`, `*Waiting To Import` | референс и заготовки импорта: не трогать, пока задача не называет |
| `Fallen Battle Sisters for Chaos` | отдельная работа: не трогать, пока задача не называет |
| `Faction Reworks - Suppressive Neutrals Addon` (`S`), `NeutralsPackReference` | нейтралы и справочник по ним |
| `Documentation` | эта документация |
| `README.md`, `PROJECT_CONTEXT.md` | общий README и историческая справка |

## Структура мода и слои

- `Мод/Data/{Core,World,Video,Scene,Audio}`, `Preview.jpg`, `SteamID.txt`. `World` — игровые объекты, `Core/Languages` — тексты, `Video` — ресурсы (не менять).
- Игра грузит оригинал, поверх — моды; `*.xml.ext` дополняет одноимённый файл (`XML_Reference/01_file_types.md`).
- Демоны Хаоса — отдельная фракция поверх AIO, не замена AIO и не Chaos Space Marines из AIO.
- Имя объекта — путь без `.xml`; по нему идут все ссылки.
