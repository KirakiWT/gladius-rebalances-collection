# Gladius → Blender: линейка фракций (`preview.blend`)

Вводная сцена для рендера в Blender 5.1: 13 юнитов из Warhammer 40,000: Gladius — Relics of War
в один ряд, по одной фигуре на юнит (по решению пользователя), в оригинальной rest/bind-позе
без анимаций, с оригинальными Diffuse, Normal и SIC текстурами и командной окраской через SIC.

## Файлы

| Файл | Назначение |
|---|---|
| `preview.blend` | Готовая сцена, все текстуры упакованы внутрь `.blend`. |
| `preview.png` | Контрольный рендер сцены, 12672 × 1024, EEVEE, AgX. |
| `build_preview.py` | Воспроизводимая сборка сцены в Blender 5.1 (background). |
| `verify_preview.py` | Автоматическая проверка сохранённого `preview.blend` (2082 проверки). |
| `README.md` | Этот файл. |

Внешние файлы игры и плагины не изменялись; рабочие файлы задачи (сцена, рендер, скрипты, README) находятся в этой папке. Временные файлы сборки и пилота удалены.
В Git папка остаётся неотслеживаемой (коммит не делался).

## Источники

- Данные игры: `E:\SteamLibrary\steamapps\common\Warhammer 40000 Gladius - Relics of War\Data`
- Импортёр: установленный `import_gladius.py` **Gladius Import 1.6.0**
  (`...\Blender\5.1\scripts\addons\import_gladius.py`), используется как read-only модуль:
  его функции импорта MSH, привязки оружия и материал `Gladius Unit SIC` вызываются из
  `build_preview.py`; сам плагин не включался в настройках и не редактировался.
- Blender: `E:\SteamLibrary\steamapps\common\Blender\blender.exe`, версия 5.1.2.

## Состав сцены

Порядок слева направо (как в задании):

| № | Фракция | Юнит (RU) | ID в Gladius | Масштаб XML | Видимые меши |
|---:|---|---|---|---|---|
| 0 | Адепта Сороритас | Серафим | `SistersOfBattle/Seraphim` | 0.75 | 1 |
| 1 | Адепта Сороритас | Икононосицы | `SistersOfBattle/Imagifier` | 0.90 | 1 |
| 2 | Адептус Механикус | Техножрец Манипулус | `AdeptusMechanicus/TechPriestManipulus` | 1.00 | 1 |
| 3 | Астра Милитарум | Гвардейцы | `AstraMilitarum/Guardsman` | 1.00 | 2 (тело + Lasgun) |
| 4 | Астра Милитарум | Комиссар | `AstraMilitarum/LordCommissar` | 1.00 | 3 (тело + BoltPistol + PowerSword) |
| 5 | Друкари | Архонт | `Drukhari/Archon` | 0.70 | 1 |
| 6 | Космодесант | Тактическое отделение | `SpaceMarines/TacticalSpaceMarine` | 0.90 | 2 (тело + Bolter) |
| 7 | Космодесант Хаоса | Берсерки Кхорна | `ChaosSpaceMarines/KhorneBerzerker` | 0.80 | 2 (тело + KhorneBerzerkerGun) |
| 8 | Некроны | Лорд | `Necrons/Lord` | 1.20 | 3 (тело + StaffOfLight + Voidblade) |
| 9 | Орки | Варбосс | `Orks/Warboss` | 1.00 | 2 (тело + KombiRokkitLauncha; `WarbossSquig` скрыт) |
| 10 | Т'ау | Командующий | `Tau/Commander` | 1.40 | 1 |
| 11 | Тираниды | Тиранид Прайм | `Tyranids/TyranidPrime` | 1.20 | 2 (тело + Deathspitter) |
| 12 | Эльдар Миров Кораблей | Автарх | `Eldar/Autarch` | 1.10 | 1 |

- 13 юнитов, 11 фракций, **22 видимых меша**; скрыты 2 объекта: меш `WarbossSquig`
  (`enabled="0"` в XML) и его armature/rig. Всего в сцене 23 armature: 13 body rig,
  9 видимых оружейных rig и 1 скрытый rig `WarbossSquig`.
- «Икононосицы» сопоставлены с `SistersOfBattle/Imagifier` (RU-локализация «Икононосицы»,
  EN «Imagifiers»); «Комиссар» — с `AstraMilitarum/LordCommissar`.
- Масштаб из атрибута `<unit scale="...">` применяется к корню модели; относительные размеры
  сохранены как в игре.
- Отряды в игре состоят из нескольких фигур (Серафимы 5, Икононосицы 3, Гвардейцы 8,
  Тактическое отделение 5, Берсерки 5), но по решению пользователя импортирована одна фигура
  на юнит.

### Поза

Все **23 armature** (13 body rig, 9 видимых оружейных rig и 1 скрытый rig `WarbossSquig`)
переведены в `pose_position = 'REST'`, анимации не импортировались (`actions = 0`, ни у одного
rig нет animation data, `matrix_basis` всех pose-костей единичный). Это оригинальная
rest/bind-поза моделей Gladius.

Важно: в Gladius rest/bind-поза не у всех моделей является «буквальной T-позой» с
горизонтальными руками — например, Гвардеец в ней держит лазган, а у Архонта и Икононосицы
встроенные в тело части оружия/реликвий в bind-позе находятся на своих исходных позициях
(поэтому у них видны отдельные парящие элементы). Это свойство исходных MSH, а не ошибка
импорта или потеря привязки; анимации в сцене намеренно не применяются.

## Цвета команд и SIC-шейдер

Цвета взяты из `Data\World\Blueprints\FactionManager.xml` (атрибут `value`; комментарии в
файле местами устаревшие). Значения хранятся в объектах как `gladius_team_color` в тех же
единицах 0..1, что и в игре.

| Фракция | Краска | RGB | Hex |
|---|---|---|---|
| Адепта Сороритас | Underhive Ash | 0.75 0.75 0.51 | `#BFBF82` |
| Адептус Механикус | Evil Sunz Scarlet | 0.76 0.10 0.12 | `#C21A1F` |
| Астра Милитарум | Deathworld Forest | 0.36 0.40 0.19 | `#5C6630` |
| Друкари | Genestealer Purple | 0.47 0.38 0.67 | `#7861AB` |
| Космодесант | Altdorf Guard Blue | 0.12 0.34 0.66 | `#1F57A8` |
| Космодесант Хаоса | Doombull Brown | 0.37 0.00 0.04 | `#5E000A` |
| Некроны | Warpstone Glow | 0.12 0.45 0.19 | `#1F7330` |
| Орки | Ryza Rust | 0.93 0.39 0.10 | `#ED631A` |
| Т'ау | Yriel Yellow | 1.00 0.85 0.00 | `#FFD900` |
| Тираниды | Gorthor Brown | 0.40 0.28 0.26 | `#664742` |
| Эльдар Миров Кораблей | White Scar | 1.00 1.00 1.00 | `#FFFFFF` |

`Doombull Brown` в `FactionManager.xml` имеет значение `0.37 0.00 0.04` (`#5E000A`) —
тёмно-красный, а не коричневый; использовано именно значение из `value`.

### Как подключены все слои SIC

В каждом из 19 материалов юнитов (и тела, и оружие) используется общий node group
`Gladius Unit SIC`, повторяющий `Fragment/Unit.spv`:

- **B (синий) — маска командной окраски**: `mix(Diffuse, Diffuse × TeamColor × 1.5, SIC.B)`.
  Участки с `B = 1` окрашиваются в цвет команды, `B = 0` сохраняют исходный Diffuse.
- **G (зелёный) — свечение**: `Emission = decode_sRGB(tinted × SIC.G)`, подключён к
  `Principled BSDF → Emission Color`, `Emission Strength = 1`.
- **R (красный) — блики/отражаемость**: декодируется из sRGB и через
  `8 × decode(R) / (2.2·n + 2)` задаёт цвет отдельного `Glossy BSDF` (GGX), который
  складывается с Principled через `Add Shader`. `Specular IOR Level` у Principled = 0,
  чтобы блик не считался дважды.
- **A (альфа SIC) — показатель блеска**: `n = 2^(8A)` (или 4 при `A = 1`), из него
  вычисляется `Roughness` для `Glossy BSDF` (и знаменатель силы блика R).
- **Normal**: `Normal` DDS (Non-Color) → `Normal Map` → нормали и Principled, и Glossy.
- **Diffuse**: `Diffuse` DDS (sRGB) → цвет и альфа; альфа проходит порог `>= 0.5`
  (как discard в игровом шейдере) и маскирует блик.
- **Normal / SIC** загружаются как `Non-Color`; SIC alpha не масштабирует RGB
  (`alpha_mode = CHANNEL_PACKED`).

Цвет команды считывается шейдером из custom property объекта `gladius_team_color`
(нода `Attribute`, тип `OBJECT`), поэтому материал общий для текстуры, а цвет задаётся
объектами юнита. Все текстуры — оригинальные `.dds` из `Data\Video\Textures`,
57 изображений (19 материалов × 3 карты), упакованы в `preview.blend`.

Чтобы перекрасить юнит вручную: измените `gladius_team_color` (3 числа RGB 0..1) у всех
mesh-объектов юнита (тело и оружие) в *Object Properties → Custom Properties* или через
Python; либо включите аддон Gladius Import и используйте его панель. Для пакетной смены
цвета правьте таблицу красок/`FACTION_MANAGER` в `build_preview.py` и пересобирайте сцену.

## Студия и камера

- Коллекции: `00_Studio` (камера, свет, циклорама) и `01_Units → 01_…11_<Фракция> → <Юнит>`.
- Ортографическая камера `Studio_Camera` смотрит спереди с наклоном 4° вниз (чтобы были
  видны пол и контактные тени), кадр `12672 × 1024` (авто-панорама под ряд, `ortho_scale = 1972.967`).
- Тёмная нейтральная циклорама, 4 направленных Sun-источника (key / fill / два rim) и
  мягкий верхний Area-свет; EEVEE, AgX, 64 TAA-сэмпла; текстовых подписей нет.
- Юниты стоят на `Z = 0`, центрированы по Y, обращены к камере (`-Y`); между юнитами
  одной фракции зазор `0.38 × медианной высоты`, между фракциями — `1.75 ×` от него.

## Пересборка и проверка

Из папки `GladiusToBlenderPreview` (PowerShell; `TEMP` внутри рабочей папки, чтобы Blender
не писал временные файлы наружу):

```powershell
$blender = 'E:\SteamLibrary\steamapps\common\Blender\blender.exe'
$here = (Get-Location).Path
$tmp = Join-Path $here '_tmp'
New-Item -ItemType Directory -Force -Path $tmp | Out-Null
$env:TEMP = $tmp; $env:TMP = $tmp
$env:BLENDER_USER_CONFIG = Join-Path $tmp 'blender_config'

# Сборка + рендер: preview.blend и preview.png
& $blender --factory-startup --background --python-exit-code 1 --python (Join-Path $here 'build_preview.py')

# Проверка сохранённого файла в свежем процессе
& $blender --factory-startup --background --python-exit-code 1 --python (Join-Path $here 'verify_preview.py') -- (Join-Path $here 'preview.blend')
```

Пилотный режим (4 юнита, `_pilot.blend` / `_pilot.png`): добавить `-- --pilot` к команде сборки.
Без рендера: `-- --no-render`.

### Выполненные проверки

- `build_preview.py`: сборка и рендер выполнены в Blender 5.1.2 (exit code 0),
  `armatures_in_rest = 23`.
- `verify_preview.py`: **2082 проверки, 0 ошибок** — 13 юнитов в заданном порядке, 22 видимых
  меша, 1 скрытый меш + 1 скрытый rig, 19 материалов, ровно 57 упакованных DDS, 0 actions,
  все **23 armature** в `REST` с единичным `matrix_basis`, у всех материалов проверены цепочки
  SIC R/G/B/A (включая множитель команды 1.5, fallback экспоненты 4, sRGB-переносы), Normal,
  Diffuse, порог альфы `>= 0.5` и маскирование блика, `gladius_team_color`, цвета и hex из
  `FactionManager.xml`, соответствие текстур исходным material XML, отсутствие внешних
  библиотек, кадрирование камеры, зазоры и порядок ряда.
- `preview.png`: 12672 × 1024, ≈12,58 МБ (12 577 334 байт); визуально проверены обзор и три
  увеличенных сегмента (все 13 юнитов, текстуры, нормали, оружие, цвета фракций, отсутствие
  обрезаний).
- `preview.blend` открыт в работающем Blender 5.1.2: 57/57 изображений упакованы, 0 actions,
  все 23 armature в `REST`; камерный рендер через MCP совпадает с `preview.png`.
- Проверка окраски в live Blender: у Гвардейца временно изменено `gladius_team_color` на
  `(0.90, 0.10, 0.80)` — броня и лазган (участки с `SIC.B > 0`) перекрасились в пурпурный,
  ткань, лицо и ботинки (`SIC.B = 0`) не изменились; файл затем переоткрыт с диска без
  сохранения тестового изменения.
- Живой запуск игры не выполнялся (задача — статическая сцена Blender).
