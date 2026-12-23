# UnitDupeAnalysis — дубликаты юнитов и их технические зависимости

> **Назначение.** Отдельный разбор «дубликатов» юнитов в сборке Faction Reworks: участвуют ли они в технических «костылях» (квесты, способности, предметы, производство), что можно удалить без потерь и что трогать нельзя.
> **Дата:** 23 декабря 2026. **Ревизия:** `main` @ `b799d2c7`. **Связанный документ:** [DESIGN-ANALYSIS.md](DESIGN-ANALYSIS.md).
> **Статус на `e6b3c853`:** большая часть рекомендаций выполнена (коммиты `019dac24`, `6f7c9b03`, `43a01a39`): удалены `TacticalSpaceMarine1`, `Warrior1`, `CanoptekSpyder1`, `Wrack1`, `FireWarrior1`, `FireWarriorBreacher1`; `Wyche1` сведён к `Wyche`; нейтральный `SummonedBlueHorror` объединён с `BlueHorror`; `VenomCopy` переименован в `VenomSummoned`. Остаются `CanoptekScarab1` (саммон), `ChaosDaemons_MT/BlueHorrorSummoned` (раскол ужасов), `VenomSummoned` (предмет) и `Headquarters1`. Разбор ниже сохранён как исходная версия.

---

## 1. Короткий ответ

- **Квесты ванили используют базовые ID, а не `*1`-дубликаты.** Ни один вариант `TacticalSpaceMarine1`, `Warrior1`, `FireWarrior1`, `Wrack1`, `CanoptekSpyder1` не встречается ни в одном файле `World/Factions/*.xml` (там живут квесты). Квестовые «костыли» — это сами базовые юниты: `SpaceMarines/TacticalSpaceMarine`, `Necrons/Warrior`, `Tau/FireWarrior`, `Necrons/CanoptekScarab` и т.д.
- **Настоящие технические дубликаты есть, но их мало.** Это `Necrons/CanoptekScarab1` (способности Реаниматора и Паука), `ChaosDaemons_MT/SummonedBlueHorror` и `Neutral/SummonedBlueHorror` (раскол ужасов), `Drukhari/VenomCopy` (предмет `Transport`), `Drukhari/Wyche1` (производство в здании Heroes).
- **`Headquarters` / `Headquarters1` — не дубликаты.** Это два разных здания: оборона города и вторичный штаб, который производит ресурсы. `Headquarters1` используется в каждом файле фракции через `secondaryHeadquarters="Headquarters1"`.
- **Безопасно удалить прямо сейчас (6 файлов + локализация):** `TacticalSpaceMarine1`, `Warrior1`, `CanoptekSpyder1`, `Wrack1`, `FireWarrior1`, `FireWarriorBreacher1`.
- **Осторожно/после рефакторинга:** `Wyche1` (свести к `Wyche`), `VenomCopy` (заменить на `Venom` или переименовать), `SummonedBlueHorror` (переименовать, поправить +1 броню).

---

## 2. Как проверялось

1. Из ростера выделены группы с одинаковым нормализованным ID (срезаны суффиксы `1`, `Copy`, `+`) и группы с одинаковым отображаемым именем.
2. Один проход по всем XML-файлам всех слоёв (`V/A/D/I/S`, включая `.xml.ext` и `.xml.patch`) собрал все токены вида `Фракция/Юнит`.
3. Для юнитов без ссылок отдельно проверялись «голые» имена (например, `secondaryHeadquarters="Headquarters1"`).
4. Категории ссылок: `Factions` (квесты и стартовые юниты), `Buildings`, `Upgrades`, `Traits`, `Items`, `Weapons`, `Features`, `Blueprints`, `Units`, `Languages` (только локализация).

Ограничения: это статический анализ XML, без запуска игры. Он не видит ссылок, зашитых в код движка или в сохранения, и не проверяет, действительно ли каждый квест доходит до указанного юнита на практике.

---

## 3. Главный вопрос: участвуют ли дубликаты в «технических костылях»?

### 3.1 Квесты ванили

Квесты (`World/Factions/*.xml`) напрямую ссылаются на **базовые** юниты. Подтверждённые примеры (полные токены):

| Базовый юнит | Где используется в квестах |
|---|---|
| `SpaceMarines/TacticalSpaceMarine` | `Factions/ChaosSpaceMarines.xml`, `Orks.xml`, `SistersOfBattle.xml`, `SpaceMarines.xml`, `Tau.xml`, `Tyranids.xml` |
| `Necrons/Warrior` | `Factions/ChaosSpaceMarines.xml`, `Eldar.xml`, `Necrons.xml`, `Orks.xml`, `SpaceMarines.xml` |
| `Tau/FireWarrior` | `Factions/AdeptusMechanicus.xml`, `Drukhari.xml`, `Eldar.xml`, `Tau.xml` |
| `Necrons/CanoptekScarab` | `Factions/Necrons.xml`, `SistersOfBattle.xml`, `SpaceMarines.xml` |
| `Drukhari/Wrack`, `Wyche` | `Factions/Drukhari.xml` |

Вывод: **базовые ID удалять нельзя ни при каких обстоятельствах** — на них держатся ванильные квесты и нейтральные лагеря. А вот `*1`-варианты в квестах не участвуют вовсе.

### 3.2 Реальные технические дубликаты (нельзя удалять без замены ссылок)

| Юнит | Кто ссылается | Зачем | Вердикт |
|---|---|---|---|
| `Necrons/CanoptekScarab1` | `Units/Necrons/CanoptekReanimator.xml`, `Units/Necrons/CanoptekSpyder.xml` — `<addUnit name="Necrons/CanoptekScarab1" .../>` | Призыв слабого роя (3 модели, 12 HP, броня 2, без HitAndRun) | **KEEP**, переименовать в `CanoptekScarabSummoned` |
| `ChaosDaemons_MT/SummonedBlueHorror` | `Traits/ChaosDaemons_MT/SplitHorrors.xml` | Раскол Розового Ужаса при гибели | **KEEP**, но у призванного броня 1 против 0 у обычного — вероятная ошибка |
| `Neutral/SummonedBlueHorror` | `Traits/Neutral/SplitHorrors.xml` | То же для нейтральных ужасов | **LOW PRIORITY**, можно свести к нейтральному `BlueHorror` (статы идентичны) |
| `Drukhari/VenomCopy` | `Items/Transport.xml` (аддон предметов) | Предмет за 80 влияния даёт транспорт | **KEEP** (или заменить на `Drukhari/Venom` после ревью баланса) |
| `Drukhari/Wyche1` | `Buildings/Drukhari/Heroes.xml` — `<produceUnit unit="Drukhari/Wyche1"/>` | Второй источник производства Вичей | **CONSOLIDATE**: направить здание на `Wyche`, затем удалить `Wyche1` |
| `Headquarters1` (все фракции) | `Factions/*.xml` — `secondaryHeadquarters="Headquarters1"`; трейты фракций | Вторичный штаб/ресурсное здание | **KEEP**, переименовать для ясности (например, `HeadquartersResource`) |

### 3.3 Что это значит для дизайна

«Костыли» в этой сборке держатся не на числовых дублях, а на трёх других механизмах:

1. **Базовые ID как общие» юниты для квестов, лагерей и армий ИИ** — их нельзя переименовывать.
2. **Скрытые варианты-саммоны** (`Scarab1`, `SummonedBlueHorror`) — их надо не удалять, а маркировать.
3. **Вторичные штабы** (`Headquarters1`) — это легитимная архитектура, а не дубль.

---

## 4. Полная таблица групп

`DELETE` = удалить безопасно; `CONSOLIDATE` = свести к базовому; `KEEP` = технически обязателен; `NOT A DUPE` = разные сущности.

| Группа | Чем отличается вариант | Игровые ссылки варианта | Вердикт |
|---|---|---|---|
| `Headquarters` / `Headquarters1` (AdeptusMechanicus, AstraMilitarum, ChaosSpaceMarines, Drukhari, Eldar, Necrons, Orks, Tau, Tyranids) | Разные здания: оборона города против ресурсного штаба | `secondaryHeadquarters="Headquarters1"` в Factions; трейты фракций | **NOT A DUPE** — оставить оба, переименовать |
| `Drukhari/Venom` / `VenomCopy` | Copy без сплинтер-пушки и без действий (`combatDrugs`, `necrodermisRepair`); HP/броня/содержание те же | `Items/Transport.xml` | **KEEP** (или заменить на Venom) |
| `Drukhari/Wrack` / `Wrack1` | Статы идентичны; `Wrack` производится в Heroes | Только локализация | **DELETE** `Wrack1` |
| `Drukhari/Wyche` / `Wyche1` | Почти идентичны; разный тип ресурса (руда vs энергия); `Wyche1` производится в Heroes | `Buildings/Drukhari/Heroes.xml` | **CONSOLIDATE** |
| `Necrons/CanoptekScarab` / `Scarab1` | 5 моделей/25 HP/броня 1/HitAndRun против 3/12/2/без HitAndRun | `addUnit` в Reanimator и Spyder | **KEEP** (саммон) |
| `Necrons/CanoptekSpyder` / `Spyder1` | Броня 8 против 6, `Smash` против `MonstrousCreature`, нет `foundCity`, дороже по руде/энергии | Только локализация | **DELETE** `Spyder1` (или пометить как боевой вариант) |
| `Necrons/Warrior` / `Warrior1` | 2.8 HP против 3.0, дешевле по руде/энергии, ванильный гаусс-флейер | Только локализация | **DELETE** `Warrior1` |
| `SpaceMarines/TacticalSpaceMarine` / `1` | У `1` есть `LastStand`, другое содержание (энергия 20, реквизиция 20 против 40) | Только локализация | **DELETE** `TacticalSpaceMarine1` |
| `Tau/FireWarrior` / `1` | Почти идентичны, разница только руда vs энергия | Только локализация | **DELETE** `FireWarrior1` |
| `Tau/FireWarriorBreacher` / `1` | Почти идентичны, разница только руда vs энергия | Только локализация | **DELETE** `FireWarriorBreacher1` |
| `ChaosDaemons_MT/BlueHorror` / `SummonedBlueHorror` | У призванного броня 1 против 0 | `SplitHorrors.xml` | **KEEP**, выровнять броню |
| `Neutral/BlueHorror` / `SummonedBlueHorror` | Идентичны | `SplitHorrors.xml`, `Wildlife.xml.ext` | **LOW PRIORITY** — свести к одному |

---

## 5. Что безопасно удалить прямо сейчас

Все файлы лежат в базовом моде: `Faction Reworks All-In-One Continued - Decimation Update/Data/World/Units/<Фракция>/<Файл>.xml`. Ни один не существует в ванили, то есть это чисто модовые добавления.

| # | Файл | Почему безопасно |
|---|---|---|
| 1 | `SpaceMarines/TacticalSpaceMarine1.xml` | Нет игровых ссылок; только локализация. Уникальной графики нет — тот же mesh, что у базового. |
| 2 | `Necrons/Warrior1.xml` | Нет игровых ссылок; только локализация. Тот же mesh и оружие. |
| 3 | `Necrons/CanoptekSpyder1.xml` | Нет игровых ссылок; только локализация. |
| 4 | `Drukhari/Wrack1.xml` | Нет игровых ссылок; только локализация; статы идентичны базовому. |
| 5 | `Tau/FireWarrior1.xml` | Нет игровых ссылок; только локализация. |
| 6 | `Tau/FireWarriorBreacher1.xml` | Нет игровых ссылок; только локализация. |

**Вместе с файлами** нужно удалить их ключи локализации (`<Фракция>/<ID>`, `…Description`, `…Flavor`) во всех языках, где они есть (в первую очередь английский и русский `Units.xml`). Иначе останутся «сиротские» строки, которые путают инструменты перевода.

**Порядок безопасной очистки:** сначала удалить локализацию (или юнит), прогнать `gladius_validate.py`, убедиться, что нет предупреждений о ссылках, и только потом коммитить. Удаление неигрового юнита не должно ломать сохранения, но если в сохранении он уже стоит на карте, лучше проверить один сейв.

---

## 6. Что оставить и почему

- **Базовые версии всех групп** (`TacticalSpaceMarine`, `Warrior`, `CanoptekScarab`, `CanoptekSpyder`, `Wrack`, `Wyche`, `FireWarrior`, `FireWarriorBreacher`, `Venom`, `BlueHorror`) — на них держатся производство, квесты и нейтральные лагеря.
- **`CanoptekScarab1`** — саммон способностей; без него Реаниматор и Паук теряют часть действий.
- **`SummonedBlueHorror`** (демоны и нейтралы) — раскол ужасов.
- **`VenomCopy`** — предмет `Transport`.
- **`Headquarters1`** всех фракций — вторичный штаб.
- **`Wyche1`** — пока на него смотрит здание Heroes; сначала переключить здание на `Wyche`.

---

## 7. Что стоит консолидировать (после ревью)

1. **`Wyche1` → `Wyche`.** Два почти одинаковых юнита в одном ростере не нужны. Разница в типе ресурса (руда vs энергия) выглядит как наследие старой экономики. Переключить `Buildings/Drukhari/Heroes.xml` на `Wyche` и удалить `Wyche1`.
2. **`VenomCopy` → `Venom` или переименовать.** Предмет `Transport` за 80 влияния выдаёт транспорт, который слабее обычного (нет сплинтер-пушки и действий). Либо это осознанно, либо ошибка. Решение: либо дать предмету полноценный `Venom` и поднять цену, либо оставить `VenomCopy`, но назвать `VenomSummoned`, чтобы игрок понимал, что получает.
3. **`SummonedBlueHorror`.** У призванного ужаса броня 1, у обычного 0. Выровнять (скорее всего, оставить 0) и переименовать с явным маркером.
4. **`Headquarters` / `Headquarters1`.** Переименовать в `HeadquartersDefense` / `HeadquartersResource` (или добавить суффикс) — это уберёт ложное впечатление дубля и облегчит поиск.

---

## 8. Межфракционные копии (не для удаления, но для синхронизации)

В базе 23 ID, которые встречаются более чем в одной фракции. Часть из них — законно разные юниты с совпавшим именем (`Warrior` у Тиранидов и Некронов, `Pathfinder` у Эльдар и Тау). Но есть и реальные копии с расхождением статов:

| ID | Расхождение |
|---|---|
| `SpawnOfKhorne` | CSM: 20 HP / броня 5 → Демоны: 36 HP / броня 8 |
| `SpawnOfNurgle` | CSM: 20 HP / броня 5 → Демоны: 36 HP / броня 7 |
| `SpawnOfSlaanesh` | CSM: 20 HP / броня 5 → Демоны: 36 HP / броня 7 |
| `Mutant` | CSM 40 HP / Демоны 36 / Нейтралы 36 (броня 7/7/8) |
| `SummonedBlueHorror` | Демоны: броня 1 → Нейтралы: броня 0 |

Это не «дубликаты для удаления» (у каждой фракции своя копия файла), но расхождение одинаковых по смыслу юнитов — прямой источник дисбаланса в PvP и путаницы у игроков. Рекомендую либо общий шаблон, либо явную таблицу «чем копия фракции X отличается от копии Y».

---

## 9. Риски

- **Удаление используемого варианта** (`Scarab1`, `SummonedBlueHorror`, `VenomCopy`) ломает способности/предметы молча, без ошибки загрузчика.
- **Орфанная локализация** после удаления юнита не ломает игру, но засоряет файлы перевода.
- **Сохранения:** если вариант уже стоит на карте в сейве, его удаление может повредить сейв. Для шести неигровых вариантов риск минимален, но один тестовый сейв проверить стоит.
- **Иконки/ассеты:** все шесть кандидатов используют тот же `mesh`, что и базовые юниты (проверено по атрибуту `mesh=` в XML), поэтому уникальные ассеты не теряются.
- **Переименования** (`Wyche1`, `VenomCopy`) требуют одновременной правки ссылок и локализации, иначе появятся невидимые/безымянные юниты.

---

## 10. Итоговая рекомендация

**Сделать сейчас:** удалить шесть неигровых вариантов (`TacticalSpaceMarine1`, `Warrior1`, `CanoptekSpyder1`, `Wrack1`, `FireWarrior1`, `FireWarriorBreacher1`) вместе с их локализацией. Это чистое удаление без изменения игрового поведения.

**Сделать после короткого решения:** свести `Wyche1` к `Wyche`, определиться с `VenomCopy` и выровнять `SummonedBlueHorror`.

**Не трогать:** базовые ID, `CanoptekScarab1`, `Headquarters1`, `SummonedBlueHorror` нейтралов, `BlueHorror`.

**Завести регламент:** новые варианты юнитов называть с явным маркером (`_Summoned`, `_Quest`, `_NPC`) и регистрировать в таблице, чтобы через полгода снова не появились шесть безымянных `*1`.
