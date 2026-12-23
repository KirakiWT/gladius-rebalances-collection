# FixingDupesPlan — план очистки дубликатов юнитов

> **Назначение.** Пошаговая инструкция: что удалить, что перенести на стандартный (ванильный) ID и как это сделать безопасно.
> **Дата:** 23 декабря 2026. **Ревизия:** `main` @ `b799d2c7`.
> **Связанные документы:** [UnitDupeAnalysis.md](UnitDupeAnalysis.md), [DESIGN-ANALYSIS.md](DESIGN-ANALYSIS.md).
> **Статус на `e6b3c853`:** план в основном выполнен. Удалены `TacticalSpaceMarine1`, `Warrior1`, `CanoptekSpyder1`, `Wrack1`, `FireWarrior1`, `FireWarriorBreacher1`; `Wyche1` сведён к `Wyche`; нейтральный `SummonedBlueHorror` объединён с `BlueHorror`; `VenomCopy` переименован в `VenomSummoned`. Остаются: `CanoptekScarab1` (саммон, переименовать), `ChaosDaemons_MT/BlueHorrorSummoned` (выровнять броню), `VenomSummoned` (решение по предмету) и `Headquarters1` (переименовать). Разделы ниже сохранены как исходный план.
> **Статус:** план. Ничего не удалено и не изменено — удаление требует подтверждения.

---

## 0. Принципы

1. **Стандартный ID важнее копии.** Если юнит существует и как ванильный ID (`Wyche`), и как модовая копия (`Wyche1`), правим ссылки на ванильный ID, а копию удаляем.
2. **Сначала перенаправить ссылки, потом удалять файл.** Удаление используемого юнита ломает способность или предмет молча, без ошибки загрузчика.
3. **Базовые ID неприкосновенны.** `Warrior`, `Wyche`, `FireWarrior`, `CanoptekScarab` и т.п. используются квестами, лагерями и производством.
4. **Один батч = один коммит.** После каждого батча — валидация и, где нужно, тест в игре.
5. **Все правки — по `-LiteralPath`.** В путях есть `[]`, `+` и пробелы; PowerShell иначе трактует их как маски.

---

## 1. Итоговая матрица решений

| Юнит | Активная версия сейчас | Что делаем | Целевой ID |
|---|---|---|---|
| `SpaceMarines/TacticalSpaceMarine1` | Нигде не создаётся | **DELETE** | — (остаётся `TacticalSpaceMarine`) |
| `Necrons/Warrior1` | Нигде не создаётся | **DELETE** | — (остаётся `Warrior`) |
| `Necrons/CanoptekSpyder1` | Нигде не создаётся | **DELETE** | — (остаётся `CanoptekSpyder`) |
| `Drukhari/Wrack1` | Нигде не создаётся | **DELETE** | — (остаётся `Wrack`) |
| `Tau/FireWarrior1` | Нигде не создаётся | **DELETE** | — (остаётся `FireWarrior`) |
| `Tau/FireWarriorBreacher1` | Нигде не создаётся | **DELETE** | — (остаётся `FireWarriorBreacher`) |
| `Drukhari/Wyche1` | Производится в здании Heroes | **REMAP + DELETE** | `Drukhari/Wyche` |
| `Neutral/SummonedBlueHorror` | Создаётся при расколе ужасов | **REMAP + DELETE** | `Neutral/BlueHorror` |
| `ChaosDaemons_MT/SummonedBlueHorror` | Создаётся при расколе ужасов | **KEEP / RENAME** (или REMAP после решения) | `ChaosDaemons_MT/BlueHorrorSummoned` |
| `Drukhari/VenomCopy` | Создаётся предметом `Transport` | **KEEP / RENAME** (или REMAP после решения) | `Drukhari/VenomSummoned` |
| `Necrons/CanoptekScarab1` | Призывается Реаниматором и Пауком | **KEEP / RENAME** | `Necrons/CanoptekScarabSummoned` |
| `Headquarters` / `Headquarters1` | Оба используются | **NOT A DUPE** — не трогать ID | — |

---

## 2. Подготовка

```powershell
# 1. Зафиксировать исходное состояние
git status --porcelain
git rev-parse HEAD

# 2. Отдельная ветка под чистку
git switch -c dupe-cleanup

# 3. Базовая валидация ДО изменений (сохранить вывод)
python "$env:TOOLS_ROOT\bin\gladius_validate.py" --repo "<путь к репозиторию>" `
  --root "ORIGINAL VANILLA FILES" `
  --root "Faction Reworks All-In-One Continued - Decimation Update\Data" `
  --root "Chaos Demons Faction Rework [FRAIO Integration]\Data" `
  --root "Faction Reworks More Items and Artifacts Integration\Data" `
  --root "Faction Reworks - Heroes of Legend Integration\Data" > validation-before.txt
```

Порядок `--root` должен совпадать с порядком загрузки (см. `$env:TOOLS_ROOT\lib\layers.json`: vanilla → base → daemons → items; аддон Heroes добавляется последним и только если он включён). Если порядок другой, команда даст ложные ошибки.

Также перед удалением сделать резервную копию:
```powershell
git archive -o "D:\Temp\gladius-before-dupe-cleanup.zip" HEAD
```

---

## 3. Батч 1: чистое удаление (6 юнитов)

Все файлы находятся в базовом моде:
`Faction Reworks All-In-One Continued - Decimation Update\Data\World\Units\<Фракция>\<Файл>.xml`.
В ванили этих файлов нет, поэтому удаление не требует «пустых переопределений».

```powershell
$units = "Faction Reworks All-In-One Continued - Decimation Update\Data\World\Units"
Remove-Item -LiteralPath "$units\SpaceMarines\TacticalSpaceMarine1.xml"
Remove-Item -LiteralPath "$units\Necrons\Warrior1.xml"
Remove-Item -LiteralPath "$units\Necrons\CanoptekSpyder1.xml"
Remove-Item -LiteralPath "$units\Drukhari\Wrack1.xml"
Remove-Item -LiteralPath "$units\Tau\FireWarrior1.xml"
Remove-Item -LiteralPath "$units\Tau\FireWarriorBreacher1.xml"
```

### 3.1 Локализация, которую нужно удалить вместе с ними

Файлы: `Data\Core\Languages\English\Units.xml` и `Data\Core\Languages\Russian\Units.xml` в базовом моде. Удалить ровно по три строки на язык:

| Юнит | Ключи |
|---|---|
| `TacticalSpaceMarine1` | `SpaceMarines/TacticalSpaceMarine1`, `…Description`, `…Flavor` |
| `Warrior1` | `Necrons/Warrior1`, `…Description`, `…Flavor` |
| `CanoptekSpyder1` | `Necrons/CanoptekSpyder1`, `…Description`, `…Flavor` |
| `Wrack1` | `Drukhari/Wrack1`, `…Description`, `…Flavor` |
| `FireWarrior1` | `Tau/FireWarrior1`, `…Description`, `…Flavor` |
| `FireWarriorBreacher1` | `Tau/FireWarriorBreacher1`, `…Description`, `…Flavor` |

Найти строки:
```powershell
Get-ChildItem -LiteralPath "Faction Reworks All-In-One Continued - Decimation Update\Data\Core\Languages" -Recurse -Filter Units.xml |
  Select-String -Pattern 'name="(SpaceMarines/TacticalSpaceMarine1|Necrons/Warrior1|Necrons/CanoptekSpyder1|Drukhari/Wrack1|Tau/FireWarrior1|Tau/FireWarriorBreacher1)'
```
Удалять только найденные строки `<entry …/>` целиком, не задевая соседние записи. Если ключа нет в языке — ничего не делать.

### 3.2 Проверка батча 1

```powershell
# не должно остаться ни одной ссылки
Get-ChildItem -LiteralPath "<репозиторий>" -Recurse -File -Include *.xml,*.xml.ext,*.xml.patch |
  Select-String -Pattern 'TacticalSpaceMarine1|Necrons/Warrior1|CanoptekSpyder1|Drukhari/Wrack1|Tau/FireWarrior1|Tau/FireWarriorBreacher1'
```
Ожидаемо: пусто (кроме самого этого плана и старых отчётов, если они лежат в репозитории).

Затем валидатор:
```powershell
python "$env:TOOLS_ROOT\bin\gladius_validate.py" --repo "<путь к репозиторию>" `
  --since HEAD --root "ORIGINAL VANILLA FILES" `
  --root "Faction Reworks All-In-One Continued - Decimation Update\Data"
```

Коммит:
```
Cleanup: remove unused duplicate units (TacticalSpaceMarine1, Warrior1, CanoptekSpyder1, Wrack1, FireWarrior1, FireWarriorBreacher1)
```

---

## 4. Батч 2: перенос на стандартный ID

### 4.1 `Drukhari/Wyche1` → `Drukhari/Wyche` (рекомендуется)

**Почему.** Обе версии сейчас производятся: `Wyche` в здании Infantry, `Wyche1` в Heroes. Это один и тот же отряд с почти одинаковыми статами; копия не нужна.

**Шаг 1.** В файле
`Faction Reworks All-In-One Continued - Decimation Update\Data\World\Buildings\Drukhari\Heroes.xml`, строка 60:
```xml
<produceUnit unit="Drukhari/Wyche1"/>
```
заменить на:
```xml
<produceUnit unit="Drukhari/Wyche"/>
```

**Шаг 2.** Удалить `Data\World\Units\Drukhari\Wyche1.xml`.

**Шаг 3.** Удалить локализацию `Drukhari/Wyche1`, `…Description`, `…Flavor` (English/Russian).

**Шаг 4.** Проверить, что `Wyche` не задублирован в одном здании:
```powershell
Get-ChildItem -LiteralPath "Faction Reworks All-In-One Continued - Decimation Update\Data\World\Buildings\Drukhari" -Filter *.xml |
  Select-String -Pattern 'unit="Drukhari/Wyche"'
```
Должно быть по одной строке в Infantry и Heroes (или только там, где задумано).

**Балансовое последствие.** Базовая `Wyche` стоит руду (15) и содержит только еду (1.5), а `Wyche1` — энергию (15) и энергия+еда по 0.75. После переноса производство в Heroes будет давать базовый профиль. Если нужен именно энергетический вариант, его надо осознанно перенести в базовый `Wyche` и проверить оба здания; иначе стандартизируемся на ванильном ID.

**Тест в игре.** Построить Вичей в обоих зданиях, сравнить цену/содержание и доступность апгрейдов.

---

### 4.2 `Neutral/SummonedBlueHorror` → `Neutral/BlueHorror` (рекомендуется)

**Почему.** Обе версии полностью идентичны по статам (16 HP, броня 0, те же черты). Вторая ветка существует только чтобы отличить «призванного» ужаса, но для нейтралов это ничего не меняет.

**Шаг 1.** В файле
`Faction Reworks All-In-One Continued - Decimation Update\Data\World\Traits\Neutral\SplitHorrors.xml`
второй `<modifier>` (с условием `<trait name="Summon"/>`) целиком удалить: после слияния он дублирует первый. Либо, если хочется сохранить структуру, заменить в нём
```xml
<addUnit name="Neutral/SummonedBlueHorror" consumedAction="0" consumedMovement="0"/>
```
на
```xml
<addUnit name="Neutral/BlueHorror" consumedAction="0" consumedMovement="0"/>
```

**Шаг 2.** Удалить `Data\World\Units\Neutral\SummonedBlueHorror.xml`.

**Шаг 3.** Удалить локализацию `Neutral/SummonedBlueHorror`, `…Description`, `…Flavor`.

**Тест.** Убить розового ужаса в нейтральном лагере; должен появиться синий ужас с теми же статами, что и обычно.

---

### 4.3 `ChaosDaemons_MT/SummonedBlueHorror` → решение (не удалять вслепую)

**Что сейчас.** Вторая ветка `SplitHorrors.xml` создаёт `SummonedBlueHorror`, у которого **броня 1**, тогда как у обычного `BlueHorror` — **0**. Это единственное отличие.

**Вариант A (консервативный, рекомендую):** оставить как есть, но переименовать в `ChaosDaemons_MT/BlueHorrorSummoned` и выровнять броню до 0, если +1 не задумана. Тогда после теста ветки можно слить в одну.

**Вариант B (чистка):** заменить в `SplitHorrors.xml`
```xml
<addUnit name="ChaosDaemons_MT/SummonedBlueHorror" consumedAction="0" consumedMovement="0"/>
```
на
```xml
<addUnit name="ChaosDaemons_MT/BlueHorror" consumedAction="0" consumedMovement="0"/>
```
удалить второй `<modifier>` с условием `Summon`, удалить `SummonedBlueHorror.xml` и его локализацию.

**Не делать без теста:** различие `Summon`-ветки может быть задумано как защита от бесконечного раскола. Перед вариантом B проверить в игре цепочку «призванный розовый → синий → следующий раскол».

---

### 4.4 `Drukhari/VenomCopy` → решение (не удалять вслепую)

**Что сейчас.** Предмет `Transport` (Uncommon, 80 влияния) создаёт `VenomCopy`: те же HP/броня/содержание, что у `Venom`, но без сплинтер-пушки и без действий (`combatDrugs`, `necrodermisRepair`).

**Вариант A (консервативный, рекомендую):** оставить копию, переименовать в `VenomSummoned` и оставить слабый профиль. Предмет за 80 влияния не должен выдавать полноценный боевой транспорт.

**Вариант B (стандартизация):** в
`Faction Reworks More Items and Artifacts Integration\Data\World\Items\Transport.xml`
заменить
```xml
<addUnit name="Drukhari/VenomCopy" consumedAction="0" consumedMovement="0"/>
```
на
```xml
<addUnit name="Drukhari/Venom" consumedAction="0" consumedMovement="0"/>
```
удалить `VenomCopy.xml` и локализацию, **но** поднять цену предмета (например, 80 → 120–160) или добавить кулдаун, потому что предмет станет заметно сильнее.

**Тест.** Использовать предмет, проверить оружие/действия/цену; прогнать PvP-партию.

---

### 4.5 `Necrons/CanoptekScarab1` → не переносить

Это не «лишняя копия», а ослабленный саммон (3 модели, 12 HP против 5 моделей, 25 HP). Перенос на `CanoptekScarab` усилил бы способности Реаниматора и Паука в два раза.

Рекомендация: оставить ID или переименовать в `CanoptekScarabSummoned` (тогда обновить две ссылки в `CanoptekReanimator.xml` и `CanoptekSpyder.xml` и локализацию).

---

## 5. Батч 3: только переименования (без удаления)

| Сейчас | Предложение | Что обновить |
|---|---|---|
| `Necrons/CanoptekScarab1` | `Necrons/CanoptekScarabSummoned` | 2 × `addUnit` + локализация |
| `ChaosDaemons_MT/SummonedBlueHorror` | `ChaosDaemons_MT/BlueHorrorSummoned` | 1 × `addUnit` + локализация |
| Отображаемое имя `Headquarters1` | «Вторичный штаб» / «Ресурсный штаб» | только локализация |

**ID `Headquarters1` не менять:** он используется в каждом файле фракции через `secondaryHeadquarters="Headquarters1"` и в трейтах. Переименование ID потребует правки всех фракций и даст риск без пользы.

---

## 6. Проверка перед коммитом

```powershell
# 1. Остатки ссылок на удалённые ID
Get-ChildItem -LiteralPath "<репозиторий>" -Recurse -File -Include *.xml,*.xml.ext,*.xml.patch |
  Select-String -Pattern 'TacticalSpaceMarine1|Necrons/Warrior1|CanoptekSpyder1|Drukhari/Wrack1|Tau/FireWarrior1|Tau/FireWarriorBreacher1|Drukhari/Wyche1|Neutral/SummonedBlueHorror'

# 2. Валидация
python "$env:TOOLS_ROOT\bin\gladius_validate.py" --repo "<репозиторий>" `
  --root "ORIGINAL VANILLA FILES" `
  --root "Faction Reworks All-In-One Continued - Decimation Update\Data" `
  --root "Chaos Demons Faction Rework [FRAIO Integration]\Data" `
  --root "Faction Reworks More Items and Artifacts Integration\Data"

# 3. Diff
git diff --stat
git diff -- "Faction Reworks All-In-One Continued - Decimation Update/Data/World/Buildings/Drukhari/Heroes.xml"
```

### 6.1 Матрица тестов в игре

| Что изменилось | Что проверить |
|---|---|
| Удалены 6 неигровых копий | Игра загружается; фракции стартуют; сейв до и после |
| `Wyche1 → Wyche` | Производство Вичей в Infantry и Heroes; цена/содержание; апгрейды |
| `Neutral/SummonedBlueHorror` | Раскол ужасов в нейтральном лагере |
| `Daemons/SummonedBlueHorror` (если трогали) | Раскол в демонической армии, отсутствие бесконечной цепочки |
| `VenomCopy` (если трогали) | Предмет `Transport`: оружие, действия, цена, PvP |

---

## 7. Откат

- Каждый батч отдельным коммитом: `git revert <hash>` откатывает только его.
- Если что-то сломалось до коммита: `git restore --source=HEAD --worktree -- "путь"`.
- Резервный архив: `D:\Temp\gladius-before-dupe-cleanup.zip`.

---

## 8. Что НЕ трогать

- Базовые ID: `TacticalSpaceMarine`, `Warrior`, `CanoptekScarab`, `CanoptekSpyder`, `Wrack`, `Wyche`, `FireWarrior`, `FireWarriorBreacher`, `Venom`, `BlueHorror`.
- `Necrons/CanoptekScarab1` (саммон способностей).
- `Headquarters1` всех фракций.
- `ChaosDaemons_MT/BlueHorror` и `Neutral/BlueHorror` (производство/скитание дикой природы).
- Любые юниты, на которые ссылаются `World/Factions/*.xml` (квесты) и `World/Features/*.xml` (лагеря).

---

## 9. Приложение: точные ссылки, найденные сканированием

```
Buildings/Drukhari/Heroes.xml (строка 60)         -> Drukhari/Wyche1
Items/Transport.xml                              -> Drukhari/VenomCopy
Units/Necrons/CanoptekReanimator.xml              -> Necrons/CanoptekScarab1
Units/Necrons/CanoptekSpyder.xml                  -> Necrons/CanoptekScarab1
Traits/Neutral/SplitHorrors.xml                   -> Neutral/BlueHorror, Neutral/SummonedBlueHorror
Traits/ChaosDaemons_MT/SplitHorrors.xml           -> ChaosDaemons_MT/BlueHorror, ChaosDaemons_MT/SummonedBlueHorror
Blueprints/WorldGenerator/Wildlife.xml.ext        -> Neutral/BlueHorror
Buildings/ChaosDaemons_MT/Tzeentch.xml            -> ChaosDaemons_MT/BlueHorror
```

Полный машинный отчёт по ссылкам: `dupe_refs.json` в рабочей папке `D:\Temp\opencode\gladius-design-analysis-u8` (не в репозитории).

---

## 10. Статус выполнения (23.12.2026)

Выполнено в локальной ветке `dupe-cleanup` (не запушено):

| Коммит | Что сделано |
|---|---|
| `019dac24` | Удалены 6 неигровых копий + 17 × 2 ключей локализации |
| `6f7c9b03` | `Neutral/SummonedBlueHorror` слит с `Neutral/BlueHorror` (статы идентичны) |
| `43a01a39` | Heroes производит `Wyche` (не `Wyche1`); `Wyche1` удалён; `VenomCopy` → `VenomSummoned`; `SummonedBlueHorror` → `BlueHorrorSummoned` |

Решения, принятые для трёх конфликтных групп:

- **Wyche**: производство в Heroes переведено на `Wyche`, `Wyche1` удалён. Стоимость/содержание отряда из Heroes меняется с энергетического профиля на профиль базового `Wyche`.
- **VenomCopy**: оставлен, переименован в `VenomSummoned` (баланс предмета не менялся).
- **SummonedBlueHorror**: оставлен, переименован в `BlueHorrorSummoned` (+1 броня сохранена до отдельного теста).

Валидатор: **0 ошибок**. Предупреждения — только ожидаемые «missing or deleted, check consumers» для трёх удалённых/переименованных ID и ранее существовавшие предупреждения об иконках, не связанные с переименованием.

### 10.1 Список юнитов для проверки в игре

| # | Юнит | Что проверить |
|---|---|---|
| 1 | `SpaceMarines/TacticalSpaceMarine` | Производство, статы, квестовые отряды после удаления `TacticalSpaceMarine1` |
| 2 | `Necrons/Warrior` | Производство, статы, квесты после удаления `Warrior1` |
| 3 | `Necrons/CanoptekSpyder` | Производство, способность призыва скарабеев после удаления `CanoptekSpyder1` |
| 4 | `Drukhari/Wrack` | Производство в Heroes после удаления `Wrack1` |
| 5 | `Tau/FireWarrior` | Производство, статы после удаления `FireWarrior1` |
| 6 | `Tau/FireWarriorBreacher` | Производство, статы после удаления `FireWarriorBreacher1` |
| 7 | `Drukhari/Wyche` | Оба здания (Infantry и Heroes): цена, содержание, апгрейды |
| 8 | `Drukhari/VenomSummoned` (ex-`VenomCopy`) | Предмет `Transport`: призыв, оружие, действия |
| 9 | `ChaosDaemons_MT/BlueHorrorSummoned` (ex-`SummonedBlueHorror`) | Раскол Розового Ужаса, отсутствие бесконечной цепочки |
| 10 | `ChaosDaemons_MT/BlueHorror` | Обычный раскол, производство в здании Тзинча |
| 11 | `Neutral/BlueHorror` | Раскол в нейтральном лагере и спавн дикой природы |
| 12 | `Drukhari/Venom` | Производство в Vehicles не задето переименованием копии |

Дополнительно: проверить сейв до и после изменений и загрузку игры с включёнными AIO + Demons + Items + Heroes.
