# Дизайнерский анализ баланса: Faction Reworks (Factions Redux + дополнения)

> **Назначение документа.** Сводка текущего состояния баланса всех фракций в сборке `Factions Redux` и трёх дополнений (`More Items and Artifacts`, `Heroes of Legend`, `Chaos Demons [Factions Redux]`). Документ отвечает на вопросы: как устроен каждый ростер, где фракция сильна, где проваливается, какие пары в PvP опасны и на что команде смотреть в первую очередь.
>
> **Дата анализа:** 23 декабря 2026. **Ревизия:** `main` @ `e6b3c853` (проверено и актуализировано; первая версия относилась к `b799d2c7`).
>
> **Как читать статусы.** Все таблицы и счётчики перегенерированы по данным ревизии `e6b3c853`. Утверждения в тексте, помеченные как «проверено по XML», подтверждены файлами; выводы о силе в живом бою остаются гипотезами (см. раздел 2). Резервная копия предыдущей версии: [DESIGN-ANALYSIS.backup-b799d2c7.md](DESIGN-ANALYSIS.backup-b799d2c7.md).

---

## 1. Краткая сводка

**Что это за сборка.** Это не косметический ребаланс, а полноценный передел всех 11 ванильных фракций плюс отдельная фракция Демонов Хаоса и аддон предметов. В базовом моде (Factions Redux) переопределено **2 430 XML-файлов мира**; у 230 из 326 юнитов, совпадающих по имени с ванильными файлами, изменились HP, броня или цена. Стиль изменений узнаваем: герои и живые отряды усилены, тяжёлая техника урезана, размеры отрядов нормализованы, цена сжата в диапазон 12–72.

**Главные выводы:**

1. **Герои стали основой игры.** HP героев вырос в 2–3 раза относительно ванили (Капитан 9→18, Библиарий 9→18, Лорд-комиссар 6→14), при этом у них до 6 слотов предметов и уровень до 9. Вместе с 81 предметом аддона это создаёт риск «герой-молота» в PvP: один прокачанный герой с реликвиями может решать матч.
2. **Авиация ослаблена не везде.** У Космодесанта, Астра Милитарум, Тиранидов и Космодесанта Хаоса HP летунов урезан радикально (Тандерхок 108→40, Мародёр 72→26, Валькирия 36→20, Грозовой ворон 36→20, Хель-дракон 36→20, Карга 36→24), но цена осталась 42–72. При этом у Орков и Некронов авиация, наоборот, усилена (Даккаджет 24→26, Важбом 24→40, Ночная коса 24→30, Гибельная коса 24→30). Авиация Космодесанта и Астра Милитарум сейчас выглядит **переоценённой**, орковская и некронская — нет.
3. **Кривая стоимости перекошена, но иначе, чем кажется по диапазонам.** Самая частая цена — **42** (117 юнитов, 29%), затем 48 (68, 17%), 36 (66, 16%) и 54 (45, 11%). В диапазон 36–47 попадает 47% юнитов, но почти весь он занят ценой 42; ровно 36 стоят только 16%. Промежуточных цен почти нет: 39 встречается у 4 юнитов, 46 — у одного. Дешёвый сегмент (12–24) занят 32 юнитами.
4. **Разрывы при одинаковой цене больше, чем межфракционные.** Один и тот же класс может стоить одинаково и отличаться по HP в 3–10 раз: Великие Демоны стоят 54, но у Владыки Перемен 20 HP, а у Великого Нечистого 59; Тау за 54 имеет Риптайд с 34 HP, а Орки за 54 — Горканаута с 60. При цене 24 разброс HP от 4 (Стелс-дрон) до 40 (Гормогаунт). Это главный источник «ощущения несправедливости» в PvP.
5. **Есть чистые выбросы.** Атака-сквиг за 12 влияния (нижайшая ценовая ступень), Стомпа 192 HP за 72, Гаргантюанский Сквиггот 120 за 60, Повелитель Черепов 120 за 72, «Деcтстрайк» с ракетой на 30 урона и AP12 за 48 (дальность в моде снижена до R4, перезарядка — `fireInterval 5.0`, как в ванили). Каждый такой юнит нужно либо явно гейтить, либо пересматривать.
6. **Дубликаты в основном вычищены.** После коммитов `019dac24`, `6f7c9b03` и `43a01a39` из ростера убраны `TacticalSpaceMarine1`, `Warrior1`, `CanoptekSpyder1`, `Wrack1`, `FireWarrior1`, `FireWarriorBreacher1`, `Wyche1`, нейтральный `SummonedBlueHorror`; `VenomCopy` переименован в `VenomSummoned`. Остались только технически мотивированные пары: `CanoptekScarab1` (саммон Реаниматора/Паука), `BlueHorrorSummoned` (раскол ужасов), `VenomSummoned` (предмет `Transport`) и `Headquarters1` (вторичный штаб).

**Что делать в первую очередь:** проверить героев и предметы, авиацию Космодесанта/АМ, разрывы HP при одинаковой цене (особенно 24, 42 и 54), а также оставшиеся технические дубликаты и юниты без источника производства.

---

## 2. Методология и источники

Анализ сделан по XML-данным репозитория, а не по живым матчам. Это важно: документ описывает **заявленные** значения и структуру, а не результат симуляции.

Что использовалось:

- **Слои данных:** `V` — ванильная игра (`ORIGINAL VANILLA FILES`), `A` — Factions Redux (база), `D` — Демоны Хаоса, `I` — предметы, `S` — герои Тау. Для каждого юнита берётся самый верхний слой, затем ванильные значения для сравнения.
- **Разбор:** статы юнитов и оружия собираются из безусловных модификаторов (`modifiers/modifier` без `requiredUpgrade`), с учётом `base/add/mul/set`; условные апгрейды, доктрины и предметы поверх не учитываются в таблицах, но обсуждаются в тексте.
- **Что считается «мощью»:** в документе нет фейкового DPS. Приводятся реальные поля: HP модели и отряда, броня, мораль, движение, цена, число моделей, профили оружия (атаки × урон, AP, дальность). Сравнения «на глаз» между юнитами одного класса делаются по этим полям и всегда оговорены.
- **Ограничения:** инспектор не воспроизводит загрузчик. Значения `requiredUpgrade`-модификаторов, наложения доктрин и предметов, точность, спас-броски и способности в таблицах не суммируются. Там, где вывод зависит от таких эффектов, это помечено как гипотеза.
- **Русская локализация:** названия и подписи берутся из русской локализации, при её отсутствии — из английской. Если нет ни той, ни другой, в таблице показывается ID юнита (таких юнитов в ростере много — см. раздел 7).

**Проверка актуальности.** Таблицы и агрегаты этого документа перегенерированы скриптами разбора по ревизии `e6b3c853`; текстовые утверждения сверены с XML-данными вручную. Где утверждение основано на данных мода, оно помечено «проверено по XML»; где вывод делается о поведении в игре (точность, спас-броски, скиллы, наложения) — «гипотеза». Разбор не заменяет живой матч и не воспроизводит загрузчик.

Как читать таблицы:

- `†` у юнита означает, что он **не найден в списках производства зданий** (призыв, квестовый/саммонный вариант, транспорт-копия или укрепление). Это не обязательно ошибка, но каждый такой юнит стоит проверить.
- «Архетип» — эвристика по `strategyModifiers` игры плюс признаки (движение 0 → укрепление, транспортные черты → транспорт). Игровая таксономия знает только Пехота / Техника / Авиация / Герои / Поддержка / Колонизаторы; монстры попадают в «Технику», поэтому монстры и боевые машины в таблицах объединены.
- Профиль оружия: `R2` — дальность 2, `ББ` — ближний бой, `6×2 AP4` — 6 атак по 2 урона с бронепробитием 4. «Ключевые черты» — только фракционно-уникальные черты юнита (те, что встречаются не более чем у трёх фракций), не более трёх.

---

## 3. Глобальная картина

### 3.1 Состав фракций и масштаб

| Фракция | Юнитов | Произв. | Ср. цена | Пехота | Техника | Авиация | Герои | Поддержка | Укрепл. | Ср. броня | Ср. HP отр. |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Космодесант | 35 | 32 | 45.2 | 11 | 10 | 3 | 3 | 2 | 2 | 8.1 | 26.3 |
| Астра Милитарум | 30 | 26 | 41.8 | 8 | 9 | 3 | 3 | 2 | 2 | 6.5 | 26.2 |
| Адептус Механикус | 27 | 24 | 44.8 | 8 | 8 | 2 | 3 | 2 | 1 | 6.8 | 25.8 |
| Сёстры Битвы | 30 | 27 | 42.4 | 11 | 5 | 2 | 4 | 3 | 1 | 7.2 | 20.6 |
| Эльдары (Аэльдари) | 29 | 26 | 44.7 | 11 | 7 | 2 | 5 | 0 | 1 | 6.2 | 25.3 |
| Друкхари | 24 | 20 | 41.7 | 8 | 3 | 2 | 3 | 1 | 1 | 5.4 | 21.2 |
| Орки | 38 | 36 | 39.3 | 15 | 5 | 3 | 3 | 4 | 0 | 4.7 | 31.4 |
| Тираниды | 32 | 27 | 43.7 | 10 | 6 | 2 | 4 | 6 | 1 | 5.7 | 30.1 |
| Некроны | 36 | 31 | 45.9 | 12 | 9 | 2 | 6 | 2 | 2 | 6.3 | 33.5 |
| Тау | 50 | 38 | 39.2 | 21 | 6 | 3 | 4 | 9 | 1 | 6.3 | 19.1 |
| Космодесант Хаоса | 35 | 28 | 44.4 | 10 | 7 | 1 | 4 | 1 | 1 | 6.7 | 26.6 |
| Демоны Хаоса | 60 | 56 | 44.7 | 10 | 20 | 2 | 13 | 1 | 2 | 5.6 | 31.1 |
| Нейтралы | 30 | 1 | 36.6 | 3 | 0 | 0 | 0 | 0 | 1 | 4.4 | 20.9 |

Читается так: у 11 фракций Factions Redux ростеры 24–38 юнитов, у Тау 50 (самый большой среди Factions Redux-фракций, включая 10 отрядов аддона `Heroes of Legend`), у Демонов 60 (отдельная полноценная фракция с собственной веткой). Нейтралы (30) и 9 нейтральных артефактов-юнитов в таблицу фракций не входят, но существуют в базе.

Средняя цена почти везде 39–46: фракции выровнены по экономике, но достигают этого разными способами. Тау и Орки дешевле в среднем (39.2 и 39.3), Некроны и Космодесант дороже (45.9 и 45.2). Средний HP отряда различается гораздо сильнее: от 19.1 у Тау до 33.5 у Некронов и 31.4 у Орков. То есть **Тау платят ту же цену за в 1,6–1,75 раза меньшую живучесть**, компенсируя это дальностью и поддержкой; Орки наоборот берут количеством.

### 3.2 Кривая стоимости

| Диапазон цены | Юнитов | Доля |
|---|---:|---:|
| 12–23 | 4 | 1% |
| 24–35 | 59 | 15% |
| 36–47 | 188 | 47% |
| 48–59 | 114 | 28% |
| 60–71 | 28 | 7% |
| 72–83 | 11 | 3% |
| **Всего** | **404** | **100%** |

Это одна из главных структурных проблем сборки. Чаще всего встречается цена 42 (117 из 404 юнитов, 29%), затем 48 (68, 17%), 36 (66, 16%) и 54 (45, 11%). В диапазон 36–47 попадает 47% юнитов, но почти весь он занят ценой 42. В результате:

- между юнитом за 30 и юнитом за 42 может быть разница в 2–6 раз по HP, но цена почти не отличается (см. разброс по цене 42: от 6 до 40 HP);
- «дешёвый» сегмент 12–24 почти пустой (2 юнита за 12, по 1 за 18 и 20, 28 за 24), поэтому ранняя игра определяется не выбором дешёвого юнита, а тем, кто быстрее накопит на первый 36–42;
- дорогой сегмент 60–72 (39 юнитов) плохо отделён от середины: часто за 60 берут юнита, который по статам ближе к 48.

Рекомендация: либо ввести более осознанные ценовые ступени (например, 24 / 30 / 36 / 42 / 48 / 54 / 60 / 72 с ясными бюджетами статов на ступень), либо перестать использовать цену как основной гейт и опираться на здания и апгрейды.

### 3.3 Броня, мораль, движение

**Броня:** 0: 16, 1: 8, 2: 17, 3: 11, 4: 27, 5: 25, 6: 107, 7: 38, 8: 114, 9: 13, 10: 26, 11: 2

**Мораль:** 0: 4, 3: 4, 4: 17, 6: 59, 8: 108, 10: 113, 11: 1, 12: 98

**Движение:** 0: 15, 1: 1, 2: 4, 3: 258, 4: 80, 5: 28, 6: 18

- **Броня** сконцентрирована на 6 и 8 (221 юнит из 404). Это значит, что AP оружия с значениями 3–4 попадает в основной массив, а AP 6+ становится почти «истинным уроном» против большинства целей. 16 юнитов имеют броню 0 (Сёстры-Репрессантки, Арко-флагелланты, Эльдарские Колдуны, Тиранидские гаунты, Мандрагоры и др.); для них любое попадание — боль.
- **Мораль** здоровая у большинства (8–12), но 25 юнитов имеют мораль 4 и ниже (17 с моралью 4, 4 с 3 и 4 с 0 — гаунты, культисты, низшие демоны, гротчины, сквиги). Это расходники, и они ведут себя соответственно: дешёвые, многочисленные, ломаются от страха, но их и не жаль.
- **Движение** почти у всех 3 (258 юнитов). Быстрые профили (5–6) есть только у авиации, байков, скиммеров и части эльдар/друкхари/тау. Это делает «медленность» нормой, а мобильность — редким и сильным бонусом.

### 3.4 Что именно изменено относительно ванили

| Юнит | HP | Броня | Цена |
|---|---:|---:|---:|
| SpaceMarines/ThunderhawkGunship | -68 | +0 | -6 |
| Orks/KillBursta | -64 | -2 | -12 |
| AstraMilitarum/MarauderBomber | -46 | +1 | +0 |
| Necrons/TesseractVault | -44 | +0 | +0 |
| Necrons/SeraptekHeavyConstruct | -36 | +0 | +0 |
| ChaosSpaceMarines/GreaterBrassScorpionOfKhorne | -34 | +0 | +0 |
| AstraMilitarum/Baneblade | -34 | +0 | +0 |
| Tau/TigerShark | -32 | +0 | +0 |
| Necrons/Obelisk | -32 | +0 | -6 |
| Tyranids/ScythedHierodule | +28 | +0 | -6 |
| Orks/GargantuanSquiggoth | +24 | +0 | -6 |
| Drukhari/Archon | +22 | +2 | +6 |
| Orks/Warboss | +20 | +3 | +12 |
| Tyranids/NornEmissary | +20 | +0 | +12 |
| Orks/Gorkanaut | -20 | +0 | -6 |
| Necrons/TranscendentCtan | -20 | +0 | -6 |
| Tau/RVarnaBattlesuit | -18 | +0 | +0 |
| Orks/WazbomBlastajet | +16 | +0 | +12 |
| Eldar/WebwayGate | +16 | +0 | +0 |
| SpaceMarines/StormravenGunship | -16 | +0 | +0 |
| ChaosSpaceMarines/Heldrake | -16 | +0 | +0 |
| AstraMilitarum/Valkyrie | -16 | +0 | +0 |
| Eldar/Scorpion | -16 | +0 | -6 |
| Orks/Painboy | +15 | +3 | +18 |
| Orks/Weirdboy | +15 | +0 | +12 |
| Necrons/DestroyerLord | +14 | +0 | +6 |
| Drukhari/Succubus | +14 | +3 | -6 |
| Necrons/Lord | +13 | +0 | +6 |
| SpaceMarines/Chaplain | +13 | +0 | +0 |
| Tau/Commander | +12 | +0 | +6 |

Таблица выше показывает 30 самых больших изменений HP. За ней стоят закономерности:

- **Герои и пехотные лидеры усилены** (Капитан, Библиарий, Канонисса, Скитарий-маршал, Лорд-комиссар, Примарис-псайкер). Это осознанный дизайн: герои должны выживать и получать уровни.
- **Авиация и часть техники урезаны по HP** (Тандерхок 108→40, Мародёр 72→26, Грозовой ворон 36→20, Валькирия 36→20, Хель-дракон 36→20, Дредноут, Охотник), но не вся: у Орков и Некронов летуны усилены. При этом цена менялась слабо или вообще не менялась.
- **Скачок численности отрядов** в обе стороны (36 юнитов): Арко-флагелланты 5→10, Гормогаунты 8→20, Термаганты 10→20, Крылоны 8→16, Доминион/Воздаятельницы/Ретрибьюторы 5→4, Штурмовики Космодесанта 5→4, Лэндспидер 2→1, Примарис-«Захватчик» 1→2. Это меняет и живучесть, и количество оружия на отряд.
- **Косметика стоимости:** множество цен сдвинуто на одну ступень (30→36, 36→42 и т.д.). Цена стала плотнее и ровнее, но потеряла дифференциацию.

Отдельно стоит подчеркнуть: у техники Astra Militarum почти поголовно одинаковый набор `CamoNetting / RecoveryGear / RelicPlating / DozerBlade` (исключения: у «Рогал Дорна» нет `DozerBlade`). Это удобно для читаемости, но делает танки тактически взаимозаменяемыми: различие остаётся только в оружии и HP.

### 3.5 Классовая структура и роль в игре

По 404 юнитам с ценой (без Нейтралов): **пехота 135, техника/монстры 95, герои 55, поддержка 33, транспорт 25, авиация 27, прочее 16, укрепления 15, колонизаторы 3**. Пехота и техника вместе — 57% ростера; героев 13.6%, и это уже очень много для игры, где герой обычно один-два на армию.

Если смотреть по фракциям (раздел 3.1), то:

- **Пехота доминирует** у Сестёр (11), Эльдар (11), Тау (21 с учётом дронов), Некронов (12), Демонов (10), Космодесанта Хаоса (10) и Космодесанта (11); у Друкхари теперь 8 после чистки дублей.
- **Техника доминирует** у Демонов (20), Космодесанта (10), Некронов (9), Астра Милитарум (9) и Механикус (8).
- **Героев больше всего** у Демонов (13), Некронов (6) и Эльдар (5); у Орков и Астра Милитарум по 3.
- **Авиация** есть у всех крупных фракций (обычно 2–3 юнита), но её доля мала: 27 из 404.

Ключевой дизайнерский вопрос: **герои и техника конкурируют за одни и те же очки и один и тот же лимит строительных слотов.** При таком количестве героев и предметов армия может легко превратиться в «герой + пара отрядов прикрытия».

### 3.6 Дубликаты, варианты и «гигиена» базы

После чистки дублей (коммиты `019dac24`, `6f7c9b03`, `43a01a39`) ситуация в основном разрешена. Что осталось по данным `e6b3c853`:

- `CanoptekScarab` / `CanoptekScarab1` (Некроны) — второй вариант вызывается способностями Реаниматора и Паука (3 модели, 12 HP, броня 2). Это рабочий саммон, его нельзя удалять без замены ссылок; стоит переименовать в `CanoptekScarabSummoned`.
- `BlueHorror` / `BlueHorrorSummoned` (Демоны) — призванный вариант для раскола Розового Ужаса; у него броня 1 против 0 у обычного. Вероятная ошибка данных: броню стоит выровнять.
- `Venom` / `VenomSummoned` (Друкхари) — второй выдаётся предметом `Transport` за 80 влияния; переименование уже сделано, остаётся решить, должен ли предмет давать полноценный Веном.
- `Headquarters` / `Headquarters1` у 9 фракций: второй обычно ресурсное здание. Это нормально, но различие держится на имени, а не на данных; лучше переименовать.
- Бывшие `TacticalSpaceMarine1`, `Warrior1`, `CanoptekSpyder1`, `Wrack1`, `FireWarrior1`, `FireWarriorBreacher1`, `Wyche1` и нейтральный `SummonedBlueHorror` удалены или сведены к базовым ID.
- `SpawnOfKhorne/Nurgle/Slaanesh/Tzeentch` у Космодесанта Хаоса больше не имеют нулевых статов: у каждого 5 HP модели, 20 HP отряда, броня 5, мораль 8; в производстве зданий они по-прежнему отсутствуют (†).

Пока эти варианты скрыты в базе, они не ломают игру напрямую, но: (а) QA и дизайнер смотрят на них как на реальных юнитов, (б) любой будущий доступ/призыв может внезапно вытащить недобалансированную версию. Рекомендую явно пометить их (суффикс `_summon`, `_quest`, `_npc`) и держать отдельно.

Подробный разбор с перечнем безопасных к удалению юнитов и технических зависимостей: [UnitDupeAnalysis.md](UnitDupeAnalysis.md).

---

## 4. Фракции

Ниже по каждой фракции: таблица всех юнитов с ценой, затем оценка силы/слабости и PvP-риски.

## 4.1 Космодесант (Space Marines)

_Подразделений: 35 в базе, 34 с ценой, 32 производятся в зданиях. Средняя цена: 45.2. Роли: Пехота 11, Техника/монстр 10, Транспорт 3, Герой 3, Авиация 3, Поддержка 2, Укрепление 2. Средняя броня: 8.1; средний HP отряда: 26.3._

| Юнит | Архетип | Цена | Мод. | HP отр. | Броня | Мораль | Движ. | Вооружение | Ключевые черты |
|---|---|---:|---:|---:|---:|---:|---:|---|---|
| Апотекарий | Поддержка | 30 | 3 | 9 | 8 | 10 | 3 | BoltPistol (R1, 1×, 1.5, AP1); FragGrenade (R1, 1.5); KrakGrenade (R1, 2.5, AP5) | Assault, AndTheyShallKnowNoFear, LastStand |
| Штурмовики Космодесанта | Пехота | 36 | 4 | 16 | 8 | 8 | 3 | BoltPistol (R1, 1×, 1.5, AP1); Chainsword (ББ, AP4); MeltaBomb (R1, 6, AP8) | Assault, AndTheyShallKnowNoFear, CombatShield |
| Крепость Искупления † | Укрепление | 36 | — | 32 | 10 | 10 | 0 | HeavyBolter (R2, 3×, 2, AP2); TwinLinkedLascannon (R3, 1×, 8, AP6); KrakstormMissileSilo (R4, 1×, 6, AP4) | AndTheyShallKnowNoFear, HarvestResourceFeatures, FortressOfRedemptionHarvest |
| Лэндспидеры | Техника/монстр | 36 | 1 | 16 | 6 | 8 | 4 | HeavyBolter (R2, 3×, 2, AP2); AssaultCannon (R3, 3×, 3, AP2) | Tactical, Assault, AndTheyShallKnowNoFear |
| Секач | Транспорт | 36 | — | 24 | 7 | 10 | 4 | TwinLinkedHeavyBolter (R2, 3×, 2, AP2); StormBolter (R2, 2×, 1.5, AP1); HunterKillerMissile (R3, 1×, 8, AP4) | Tactical, Assault, AndTheyShallKnowNoFear |
| Скауты | Пехота | 36 | 5 | 15 | 6 | 8 | 3 | SniperRifle (R3, 2×, 1); FragGrenade (R1, 1.5); KrakGrenade (R1, 2.5, AP5) | Tactical, AndTheyShallKnowNoFear, ShootSharpAndScarper |
| Скауты-мотоциклисты | Техника/монстр | 36 | 3 | 15 | 4 | 8 | 4 | SpaceMarineShotgun (R1, 2×, 1.5); TwinLinkedBoltgun (R1, 2×, 1.5, AP1); FragGrenade (R1, 1.5) | Assault, AndTheyShallKnowNoFear, LastStand |
| Тактическое отделение | Пехота | 36 | 5 | 15 | 8 | 8 | 3 | Boltgun (R2, 2×, 1.5, AP1); FragGrenade (R1, 1.5); KrakGrenade (R1, 2.5, AP5) | Tactical, AndTheyShallKnowNoFear, TeleportHomer |
| Captain | Герой | 42 | — | 18 | 8 | 12 | 3 | PowerSwordCaptain (ББ, AP6); BoltPistol (R1, 1×, 1.5, AP1) | AndTheyShallKnowNoFear, IronHalo, LastStand |
| Chaplain | Герой | 42 | — | 22 | 10 | 12 | 3 | Flamer (R1, 1×, 1.5, AP1); CroziusArcanum (ББ, AP2); ChaplainFlamer (R2, 1×, 1.5, AP4) | LastStand, Rosarius, Zealot |
| Опустошители Космодесанта | Пехота | 42 | 3 | 15 | 8 | 8 | 3 | DevastatorLascannon (R3, 1×, 10, AP3); FragGrenade (R1, 1.5); KrakGrenade (R1, 2.5, AP5) | AndTheyShallKnowNoFear, LastStand, ValiantDefendersOfMankind |
| Дредноут | Техника/монстр | 42 | — | 30 | 8 | 10 | 3 | MultiMelta (R2, 1×, 6, AP8); PowerFist (ББ, AP6); StormBolter (R2, 2×, 1.5, AP1) | Assault, Devastator, AndTheyShallKnowNoFear |
| Охотник | Техника/монстр | 42 | — | 24 | 8 | 10 | 4 | SkyspearMissileLauncher (R2, 1×, 10, AP4); HunterKillerMissile (R3, 1×, 8, AP4) | Tactical, AndTheyShallKnowNoFear, LastStand |
| Librarian | Герой | 42 | — | 18 | 8 | 12 | 3 | BoltPistol (R1, 1×, 1.5, AP1); ForceStave (R1, 1×, 1.5, AP1) | AndTheyShallKnowNoFear, LastStand, PsychicHood |
| Примарисы-агрессоры | Пехота | 42 | 2 | 14 | 8 | 8 | 3 | FlamestormGauntlets (R1, 1×, 1.5); FragstormGrenadeLauncher (R1, 1×, 1.5); TwinPowerFists (ББ, AP6) | Assault, Devastator, AndTheyShallKnowNoFear |
| Примарисы-заступники | Пехота | 42 | 4 | 20 | 8 | 8 | 3 | BoltRifle (R2, 1.5×, 1.5, AP4); MeltaBomb (R1, 6, AP8) | Tactical, AndTheyShallKnowNoFear, LastStand |
| МВХ «Захватчик» примарисов | Техника/монстр | 42 | 2 | 24 | 8 | 8 | 4 | OnslaughtGatlingCannon (R2, 6×, 2); TwinBoltRifle (R2, 1×, 1.5, AP2) | Assault, AndTheyShallKnowNoFear, LastStand |
| Шторм-челнок «Громобой» | Техника/монстр | 42 | — | 18 | 8 | 8 | 5 | ThunderstrikeLasTalon (R2, 2×, 6, AP6); StormfuryMissiles (R3, 1×, 12, AP6); TwinIcarusRocketPod (R2, 1×, 4, AP2) | Assault, Devastator, AndTheyShallKnowNoFear |
| Канонерка «Грозовой коготь» | Авиация | 42 | — | 16 | 7 | 10 | 6 | TwinLinkedAssaultCannon (R2, 4×, 3, AP2); SkyhammerMissileLauncher (R3, 1×, 6, AP6) | Tactical, Assault, Devastator |
| Пушка Громобой | Поддержка | 42 | — | 12 | 8 | 10 | 3 | ThunderfireCannon (R3, 6×, 3, AP1) | Devastator, AndTheyShallKnowNoFear, ConvergentTargeting |
| Поборник | Техника/монстр | 42 | — | 36 | 8 | 10 | 4 | DemolisherCannon (R2, 1×, 12, AP6); HunterKillerMissile (R3, 1×, 8, AP4) | Devastator, AndTheyShallKnowNoFear, LastStand |
| Вихрь | Техника/монстр | 42 | — | 24 | 8 | 10 | 4 | WhirlwindMultipleMissileLauncherVengeance (R3, 1×, 8, AP3); WhirlwindMultipleMissileLauncherIncendiaryCastellan (R3, 1×, 1.5); HunterKillerMissile (R3, 1×, 8, AP4) | Devastator, AndTheyShallKnowNoFear, LastStand |
| Хищник | Техника/монстр | 48 | — | 36 | 8 | 10 | 4 | TwinLinkedLascannon (R3, 1×, 8, AP6); HeavyBolter (R2, 3×, 2, AP2); HunterKillerMissile (R3, 1×, 8, AP4) | Tactical, AndTheyShallKnowNoFear, Killshot |
| Примарисы-изничтожители | Пехота | 48 | 3 | 21 | 8 | 8 | 3 | PlasmaIncineratorStandard (R2, 2×, 2.4, AP8); PlasmaIncineratorSupercharged (R2, 2×, 4, AP8) | Tactical, AndTheyShallKnowNoFear, LastStand |
| Примарисы-ударники | Пехота | 48 | 2 | 20 | 8 | 8 | 3 | PlasmaExterminatorStandard (R1, 2×, 2.4, AP4); PlasmaExterminatorSupercharged (R1, 2×, 1.5, AP4) | Assault, AndTheyShallKnowNoFear, LastStand |
| Терминаторы | Пехота | 48 | 5 | 20 | 10 | 10 | 3 | StormBolter (R2, 2×, 1.5, AP1); PowerFist (ББ, AP6) | Tactical, AndTheyShallKnowNoFear, LastStand |
| Штурмовые терминаторы | Пехота | 54 | 5 | 24 | 10 | 10 | 3 | ThunderHammerAssaultTerminator (ББ, AP9) | Assault, AndTheyShallKnowNoFear, LastStand |
| Центурионы Опустошители | Пехота | 54 | 3 | 24 | 10 | 10 | 3 | TwinLinkedLascannonCenturion (R3, 1×, 6, AP6); KrakMissileLauncher (R3, 1×, 6, AP4); FragMissileLauncher (R3, 1×, 1.5) | AndTheyShallKnowNoFear, Devastator, LastStand |
| Дредноут «Редемптор» примарисов | Техника/монстр | 54 | — | 48 | 8 | 10 | 3 | MacroPlasmaIncineratorStandard (R2, 1×, 6, AP6); MacroPlasmaIncineratorSupercharged (R2, 1×, 8, AP8); PowerFist (ББ, AP6) | Assault, AndTheyShallKnowNoFear, DutyEternal |
| Канонерка «Грозовой ворон» | Авиация | 54 | — | 20 | 8 | 12 | 6 | TwinLinkedAssaultCannon (R2, 4×, 3, AP2); TwinLinkedHeavyBolter (R2, 3×, 2, AP2); TwinLinkedBoltgunStormraven (R1, 2×, 1, AP1) | AndTheyShallKnowNoFear, CeramitePlating, Tactical |
| Лэндрейдер | Транспорт | 60 | — | 64 | 10 | 12 | 4 | TwinLinkedLascannon (R3, 1×, 8, AP6); TwinLinkedHeavyBolter (R2, 3×, 2, AP2); MultiMelta (R2, 1×, 6, AP8) | Tactical, Assault, Devastator |
| «Репульсор Палач» примарисов | Транспорт | 60 | — | 48 | 8 | 12 | 4 | HeavyLaserDestroyer (R3, 2×, 12, AP8); HeavyOnslaughtGatlingCannon (R2, 12×, 2); IronhailHeavyStubber (R2, 3×, 1.5) | Tactical, AndTheyShallKnowNoFear, LastStand |
| Aquila Macro Cannon † | Укрепление | 66 | — | 96 | 11 | 12 | 0 | AquilaMacroCannon (R5, 2×, 12, AP8); HeavyBolter (R2, 3×, 2, AP2) | AndTheyShallKnowNoFear, LastStand |
| Thunderhawk Gunship | Авиация | 72 | — | 40 | 8 | 12 | 6 | ThunderhawkCannon (R3, 1×, 8, AP6); TwinLinkedHeavyBolterThunderhawk (R2, 3×, 1, AP2); TwinLinkedHeavyBolterThunderhawk (R2, 3×, 1, AP2) | CeramitePlating, Tactical, Devastator |

_Без цены (штабы, укрепления, призывы, варианты): Headquarters (Транспорт)._

_† — нет прямого производства в зданиях (призыв, вариант, квест или саммон)._

**Идентичность.** Элитная универсальная фракция с тремя доктринами (Тактическая / Штурмовая / Опустошители), орбитальным развёртыванием (29 из 35 юнитов имеют `orbitalDeployment`) и высокой базовой бронёй 8–10.

**Сильно.** Лучшая средняя броня в игре (8.1) и очень живучие герои (Капитан 18, Капеллан 22 за 42). Доктрины дают гибкость: один и тот же отряд может играть от обороны или штурма. Орбитальная высадка — стратегическое преимущество на картах с тылами: Космодесант буквально появляется там, где нужно. Техника опасна: «Репульсор Палач» даёт 12 атак гатлинга + 2×12 лазерного урона за 60.

**Слабо.** Дорого: средняя цена 45.2, почти нет дешёвых скринов (минимум 30). Авиация урезана до непрактичности: Тандерхок 40 HP за 72, Грозовой ворон 20 HP за 54 — вероятно, худшие юниты в ростере по соотношению цена/выживаемость. Много одиночных машин с низким HP для своей цены (Охотник 24 за 42, Вихрь 24 за 42). Мораль пехоты 8.

**PvP.** Опасен против медленных стрелков (Астра Милитарум, Тау) за счёт высадки и брони. Уязвим к высокому AP (Эльдары, Некроны) и к обездвиживанию/подавлению.

## 4.2 Астра Милитарум (Astra Militarum)

_Подразделений: 30 в базе, 28 с ценой, 26 производятся в зданиях. Средняя цена: 41.8. Роли: Техника/монстр 9, Пехота 8, Герой 3, Авиация 3, Поддержка 2, Укрепление 2, Транспорт 1. Средняя броня: 6.5; средний HP отряда: 26.2._

| Юнит | Архетип | Цена | Мод. | HP отр. | Броня | Мораль | Движ. | Вооружение | Ключевые черты |
|---|---|---:|---:|---:|---:|---:|---:|---|---|
| Гвардеец | Пехота | 24 | 8 | 16 | 4 | 6 | 3 | LasgunGuardsman (R2, 2×, 1); FragstormGrenadeLauncher1 (R2, 1×, 1, AP2); FragstormGrenadeLauncher2 (R2, 1×, 2.5, AP5) | VoxCaster, ExpandedRanksGuard |
| Heavy Weapons Squad | Пехота | 30 | 4 | 16 | 4 | 6 | 3 | FragMissileLauncherHeavyWeaponsSquad (R2, 1×, 1.5); KrakMissileLauncherHeavyWeaponsSquad (R2, 1×, 6, AP4) | VoxCaster, MoreSoldiers! |
| Ratling | Пехота | 30 | 5 | 10 | 4 | 6 | 3 | SniperRifle (R3, 2×, 1); FragstormGrenadeLauncher1 (R2, 1×, 1, AP2) | VoxCaster, ShootSharpAndScarper, MoreSoldiers! |
| Техножрец машиновидец | Поддержка | 30 | 3 | 9 | 8 | 10 | 3 | PowerAxe (ББ, AP6); ServoArm (ББ, AP8) | — |
| Void Shield Generator † | Укрепление | 30 | — | 16 | 9 | 8 | 0 | — | — |
| Химера | Транспорт | 36 | — | 24 | 6 | 8 | 4 | MultiLaserChimera (R2, 5×, 3); HeavyBolter (R2, 3×, 2, AP2); LasgunArray (R2, 8×, 1) | Amphibious, CamoNetting |
| Imperial Strongpoint † | Укрепление | 36 | — | 32 | 10 | 10 | 0 | HeavyBolter (R2, 3×, 2, AP2) | — |
| Разведчики-часовые | Техника/монстр | 36 | 1 | 16 | 5 | 8 | 4 | MultiLaser (R2, 3×, 3); KrakMissileLauncher (R3, 1×, 6, AP4) | CamoNetting, TrainedSentinelPilots |
| Tempestus Aquilon | Пехота | 36 | 6 | 12 | 6 | 8 | 3 | HotShotLascarbine (R1, 2×, 1, AP4); FragGrenade (R1, 1.5); KrakGrenade (R1, 2.5, AP5) | VoxCaster, ExpandedRanksScions, MoreSoldiers! |
| Tempestus Scion | Пехота | 36 | 6 | 12 | 6 | 8 | 3 | HotShotLasgun (R2, 2×, 1, AP4); FragstormGrenadeLauncher1 (R2, 1×, 1, AP2); FragstormGrenadeLauncher2 (R2, 1×, 2.5, AP5) | VoxCaster, ForestFighter, CityFighter |
| Псайкеры-вюрдоплёты | Поддержка | 36 | 5 | 10 | 4 | 8 | 3 | Laspistol (R1, 1×, 1); FlameBreath (R1, 1×, 2, AP2) | — |
| Armoured Sentinel | Техника/монстр | 42 | 2 | 32 | 6 | 8 | 3 | PlasmaCannon (R2, 1×, 4, AP6); HunterKillerMissile (R3, 1×, 8, AP4) | CamoNetting, TrainedSentinelPilots |
| Аттиланские объездчики | Пехота | 42 | 5 | 27.5 | 6 | 8 | 3 | HuntingLanceFragTip (ББ, AP2); HuntingLanceMeltaTip (ББ, AP7) | VoxCaster, MoreSoldiers! |
| Василиск | Техника/монстр | 42 | 1 | 20 | 6 | 8 | 3 | EarthshakerCannon (R4, 2×, 6, AP4); HunterKillerMissile (R3, 1×, 8, AP4) | CamoNetting |
| Дьявольский пёс | Техника/монстр | 42 | — | 30 | 7 | 8 | 4 | MeltaCannon (R2, 1×, 6, AP8); HeavyFlamer (R1, 1×, 2, AP2); HunterKillerMissile (R3, 1×, 8, AP4) | CamoNetting |
| Противотанковое орудие | Пехота | 42 | 2 | 20 | 6 | 6 | 3 | BombastFieldGun (R3, 1×, 9, AP6); BombastFieldGun1 (R3, 1×, 1) | Ambush, VoxCaster |
| Гидра | Техника/монстр | 42 | — | 24 | 6 | 8 | 4 | TwinLinkedHydraAutocannonGround (R2, 2×, 5, AP5); TwinLinkedHydraAutocannonAntiAir (R3, 2×, 5, AP5); HeavyBolter (R2, 3×, 2, AP2) | CamoNetting |
| Lord Commissar | Герой | 42 | — | 14 | 6 | 12 | 3 | BoltPistol (R1, 1×, 1.5, AP1); PowerSword (ББ, AP4) | VoxCaster, RefractorField |
| Примарис-псайкер-биомант | Герой | 42 | — | 12 | 4 | 10 | 3 | Laspistol (R1, 1×, 1); ForceStave (R1, 1×, 1.5, AP1); FragGrenade (R1, 1.5) | VoxCaster, RefractorField |
| Valkyrie | Авиация | 42 | — | 20 | 8 | 8 | 5 | MultiLaser (R2, 3×, 3); HellstrikeMissile (R3, 1×, 8, AP6); HeavyBolter (R2, 3×, 2, AP2) | — |
| Быкрин | Пехота | 48 | 3 | 36 | 6 | 8 | 3 | PowerMaul (ББ, AP2) | BruteShield, VoxCaster, MoreSoldiers! |
| Deathstrike | Техника/монстр | 48 | — | 24 | 6 | 8 | 3 | HeavyBolter (R2, 3×, 2, AP2); DeathstrikeMissile (R4, 1×, 30, AP12); HunterKillerMissile (R3, 1×, 8, AP4) | CamoNetting |
| Leman Russ Battle Tank | Техника/монстр | 48 | — | 42 | 8 | 8 | 3 | BattleCannon (R3, 1×, 6, AP4); LascannonLemanRuss (R3, 1×, 8, AP6); HeavyBolter (R2, 3×, 2, AP2) | CamoNetting |
| Tank Commander | Герой | 48 | — | 42 | 8 | 10 | 3 | BattleCannon (R3, 1×, 6, AP4); LascannonLemanRuss (R3, 1×, 8, AP6); HeavyBolter (R2, 3×, 2, AP2) | CamoNetting |
| Thunderbolt | Авиация | 48 | — | 16 | 7 | 8 | 6 | TwinLinkedLascannon (R3, 1×, 8, AP6); TwinLinkedAutocannon (R3, 2×, 4, AP2); SkystrikeMissile (R3, 1×, 4, AP4) | — |
| Marauder Bomber | Авиация | 60 | — | 26 | 8 | 10 | 5 | TwinLinkedLascannon (R3, 1×, 8, AP6); TwinLinkedHeavyBolter (R2, 3×, 2, AP2); TwinLinkedHeavyBolter (R2, 3×, 2, AP2) | — |
| Rogal Dorn Battle Tank | Техника/монстр | 60 | — | 64 | 9 | 10 | 3 | OppressorCannon (R3, 1×, 12, AP6); Autocannon (R3, 2×, 4, AP2); CastigatorGatlingCannon (R2, 12×, 2, AP2) | CamoNetting |
| Baneblade | Техника/монстр | 72 | — | 110 | 9 | 10 | 3 | Autocannon (R3, 2×, 4, AP2); BanebladeCannon (R3, 1×, 8, AP6); DemolisherCannon (R2, 1×, 12, AP6) | CamoNetting |

_Без цены (штабы, укрепления, призывы, варианты): Headquarters (Транспорт), Базилика Администратума (Транспорт)._

_† — нет прямого производства в зданиях (призыв, вариант, квест или саммон)._

**Идентичность.** Имперская «линия фронта»: дешёвая массовая пехота, танковый парк и тяжёлая артиллерия. Героев и поддержки больше, чем у прочих, техника почти вся с `CamoNetting/RecoveryGear/RelicPlating`.

**Сильно.** Гвардеец за 24 даёт 8 моделей и 16 HP отряда — отличное соотношение для скрина. Танки: Бейнблейд 110 HP за 72, Рогал Дорн 64 за 60, Леман Расс 42 за 48. Артиллерия: «Василиск» (2×6 AP4 на R4) и «Деcтстрайк» с ракетой **30 урона AP12** на R4 — это потенциальный ваншот почти любого юнита. «Гидра» дёшево закрывает авиацию. «Химера» за 36 имеет 5 атак мультилазера + 8 атак лазгана + болтер + ракету — один из самых перегруженных по оружию юнитов.

**Слабо.** Броня средняя (6.5), мораль пехоты 6–8, ближний бой слабый. Почти вся техника тактически однотипна. Ценовая вилка 24–72, но в середине много юнитов за 42, конкурирующих друг с другом.

**PvP.** Классическая «пушка»: если успевает занять дальний угол и прикрыть артиллерию, разбирает кого угодно. Если враг дошёл до линии (Орки, Демоны, Космодесант Хаоса), гвардейцы разваливаются. «Деcтстрайк» за 48 с уроном 30 — это главный «фактор нечестности» в матче; его нужно либо ограничить боеприпасом/перезарядкой, либо поднять цену.

## 4.3 Адептус Механикус (Adeptus Mechanicus)

_Подразделений: 27 в базе, 25 с ценой, 24 производятся в зданиях. Средняя цена: 44.8. Роли: Пехота 8, Техника/монстр 8, Герой 3, Поддержка 2, Авиация 2, Транспорт 1, Укрепление 1. Средняя броня: 6.8; средний HP отряда: 25.8._

| Юнит | Архетип | Цена | Мод. | HP отр. | Броня | Мораль | Движ. | Вооружение | Ключевые черты |
|---|---|---:|---:|---:|---:|---:|---:|---|---|
| Авангард скитариев | Пехота | 30 | 5 | 10 | 6 | 6 | 3 | RadiumCarbine (R2, 3×, 1, AP1); OrbsOfTheOmnissiah (R1, 1, AP1) | DoctrinaImperatives, Bionics, EnhancedDataTether |
| Инфокузнец Кибернетика | Поддержка | 36 | — | 9 | 8 | 12 | 3 | GammaPistol (R1, 1×, 3, AP6); Dataspike (ББ); PowerFist (ББ, AP6) | CanticlesOfTheOmnissiah |
| Железоходы-баллистарии | Техника/монстр | 36 | — | 16 | 7 | 8 | 3 | TwinLinkedCognisAutocannon (R3, 4×, 2, AP2) | Bionics, Omnispex, DoctrinaImperatives |
| Pteraxii Sterylizor | Пехота | 36 | 4 | 14 | 6 | 6 | 4 | PhosphorTorch (R1, 1×, 1.5, AP2); OrbsOfTheOmnissiah (R1, 1, AP1) | DoctrinaImperatives, EnhancedDataTether, Bionics |
| Сернистые Гончие Церберуса | Пехота | 36 | 2 | 20 | 6 | 6 | 4 | PhosphorPistol (R1, 1×, 1, AP2); OrbsOfTheOmnissiah (R1, 1, AP1); SulphurBreath (R1, 1×, 1, AP2) | DoctrinaImperatives, Omnispex, EnhancedDataTether |
| Скорпиус Дюноходец | Транспорт | 36 | 1 | 24 | 8 | 8 | 5 | TwinLinkedCognisHeavyStubber (R2, 3×, 3); HeavyStubberArray (R2, 3×, 2) | Omnispex, DoctrinaImperatives |
| Сидонский драгун | Техника/монстр | 36 | 1 | 16 | 7 | 8 | 3 | TaserLance (ББ, AP4) | Bionics, DoctrinaImperatives, Dunestrider |
| Археоптер Трансвектор | Авиация | 42 | — | 20 | 8 | 12 | 6 | TwinLinkedCognisHeavyStubber (R2, 3×, 3); CognisHeavyStubber (R2, 3×, 1.5) | DoctrinaImperatives |
| Синдерфанг | Техника/монстр | 42 | — | 30 | 7 | 8 | 4 | CinderfangMeltaCannon (R2, 1×, 7, AP8); HeavyPhosphorBlaster (R2, 3×, 3, AP4) | CinderfangCohesion, DoctrinaImperatives, EmanatusForceField |
| Kataphron Breacher | Пехота | 42 | 2 | 16 | 8 | 10 | 3 | HeavyArcRifle (R2, 2×, 3, AP1); ArcClaw (ББ, AP1) | CanticlesOfTheOmnissiah, Bionics |
| Сикарийские разведчики | Пехота | 42 | 3 | 18 | 6 | 6 | 3 | FlechetteBlaster (R2, 5×, 0.7, AP2); TaserGoad (ББ, AP4); OrbsOfTheOmnissiah (R1, 1, AP1) | DoctrinaImperatives, Dunestrider, Omnispex |
| Cкитарий Маршал | Герой | 42 | — | 14 | 6 | 12 | 3 | RadiumSerpenta (R1, 1×, 1); ControlStave (ББ, 1×, AP4); OrbsOfTheOmnissiah (R1, 1, AP1) | DoctrinaImperatives, EnhancedDataTether |
| Скитарии-егеря | Пехота | 42 | 5 | 13 | 6 | 6 | 3 | TransuranicArquebus (R3, 2×, 1, AP4); OrbsOfTheOmnissiah (R1, 1, AP1) | DoctrinaImperatives, Bionics, EnhancedDataTether |
| Техножрец-доминус | Герой | 42 | — | 18 | 8 | 12 | 3 | PowerAxe (ББ, AP6); Dataspike (ББ); PhosphorSerpenta (R2, 1×, 2, AP2) | CanticlesOfTheOmnissiah |
| Техножрец Манипулус | Герой | 42 | — | 12 | 8 | 12 | 3 | MagnarailLance (R2, 1×, 4, AP6); ManipulusMechadendrites (ББ); OmnissianStaff (ББ, AP2) | CanticlesOfTheOmnissiah |
| Бастион пустотного щита † | Укрепление | 46 | — | 40 | 6 | 10 | 0 | HeavyPhosphorBlaster (R2, 3×, 3, AP4); HeavyStubberArray (R2, 3×, 2) | — |
| Электрожрецы-фульгуриты | Поддержка | 48 | 4 | 16 | 0 | 12 | 3 | ElectroleechStave (ББ, AP4); OrbsOfTheOmnissiah (R1, 1, AP1) | CanticlesOfTheOmnissiah, ElectromancerHighVoltage, Zealot |
| Kataphron Destroyer | Пехота | 48 | 3 | 24 | 6 | 10 | 3 | HeavyGravCannon (R2, 5×, 2.5, AP6); PhosphorBlaster (R2, 1×, 2, AP2) | CanticlesOfTheOmnissiah, Bionics |
| Дюнные ползуны Онагр | Техника/монстр | 48 | — | 30 | 8 | 10 | 3 | TwinLinkedIcarusAutocannon (R3, 2×, 4, AP2); DaedalusMissileLauncher (R3, 1×, 5, AP6); GatlingRocketLauncher (R3, 5×, 3, AP2) | OnagerDunecrawlerCohesion, DoctrinaImperatives, Omnispex |
| Archaeopter Stratoraptor | Авиация | 54 | — | 20 | 8 | 12 | 6 | HeavyPhosphorBlasterStratoraptor (R2, 3×, 2, AP4); TwinLinkedCognisLascannon (R3, 1×, 8, AP6); CognisHeavyStubber (R2, 3×, 1.5) | DoctrinaImperatives |
| Оруженосец «Хельверин» | Техника/монстр | 54 | 1 | 56 | 6 | 10 | 3 | ArmigerAutocannon (R2, 4×, 4, AP4); Meltagun (R2, 1×, 6, AP8) | CanticlesOfTheOmnissiah, IonShield |
| Sicarian Ruststalker | Пехота | 54 | 4 | 30 | 7 | 6 | 3 | TransonicBlade (ББ, AP2); TransonicBlade (ББ, AP2) | DoctrinaImperatives, Dunestrider, EnhancedDataTether |
| Skorpius Disintegrator | Техника/монстр | 54 | — | 48 | 8 | 10 | 4 | FerrumiteCannon (R3, 3×, 6, AP6); DisruptorMissileLauncher (R2, 3×, 4, AP4); CognisHeavyStubber (R2, 3×, 1.5) | SkorpiusDisintegratorCohesion, DoctrinaImperatives |
| Knight Destrier | Техника/монстр | 60 | — | 60 | 8 | 10 | 3 | ChastiserGatlingCannon (R2, 8×, 3, AP2); HeavyStubber (R2, 3×, 1.5); ThundershockSpear (ББ, 8, AP6) | IonShield |
| Рыцарь-крестоносец | Техника/монстр | 72 | — | 72 | 8 | 10 | 3 | AvengerGatlingCannonKnightCrusader (R2, 6×, 3, AP4); RapidFireBattleCannonKnightCrusader (R2, 2×, 3, AP4); HeavyStubber (R2, 3×, 1.5) | CanticlesOfTheOmnissiah, IonShield |

_Без цены (штабы, укрепления, призывы, варианты): Headquarters (Транспорт), Храм-Кузница (Транспорт)._

_† — нет прямого производства в зданиях (призыв, вариант, квест или саммон)._

**Идентичность.** Две субфракции-«церкви»: Неоспоримые Доктрины (скитарии, шагоходы) и Славословия Омниссии (жрецы, кастеляны, рыцари). Много накопления снижения урона (`Bionics`, `FeelNoPain`, `IonShield`, `EmanatusForceField`, `VoltagheistField`).

**Сильно.** Отлично живучие штурмовые отряды: Sicarian Ruststalker 30 HP отряда за 54, Фульгуриты получают снижение урона за убийства, Рыцарь-Крестоносец 72 HP за 72. Оружие ближнего боя с высокой бронебойностью (Трансоник-клинки, Электролитейные посохи). Доктрины и Кантикулы добавляют вариативность.

**Слабо.** Броня средняя (6.8), у Фульгуритов вообще 0. Авиация хрупкая (20 HP). Герои дорогие (42), но не всегда лучше обычного отряда. Много мелких юнитов за 36, которые конкурируют между собой.

**PvP.** Сильна в затяжном ближнем бою и против низкого AP. Против дальних фракций (Тау, Эльдары) может не дожить до контакта. Следить за Фульгуритами: 0 брони и 16 HP отряда за 48 — лотерея.

## 4.4 Сёстры Битвы (Sisters of Battle)

_Подразделений: 30 в базе, 28 с ценой, 27 производятся в зданиях. Средняя цена: 42.4. Роли: Пехота 11, Техника/монстр 5, Герой 4, Поддержка 3, Транспорт 2, Авиация 2, Укрепление 1. Средняя броня: 7.2; средний HP отряда: 20.6._

| Юнит | Архетип | Цена | Мод. | HP отр. | Броня | Мораль | Движ. | Вооружение | Ключевые черты |
|---|---|---:|---:|---:|---:|---:|---:|---|---|
| Арко-флагеллянты | Пехота | 30 | 10 | 18 | 0 | 8 | 4 | ArcoFlail (ББ) | ExpandedRanks1, SacrificeForTheEcclesiarchy |
| Носорог Сороритас | Транспорт | 30 | 1 | 24 | 7 | 10 | 4 | StormBolter (R2, 2×, 1.5, AP1); SanctifiedSpikes (R1) | ShieldOfFaith, MartyrSpirit, OathOfFaith |
| Сёстры Битвы | Пехота | 36 | 5 | 12.5 | 8 | 8 | 3 | Boltgun (R2, 2×, 1.5, AP1); FragGrenade (R1, 1.5); MeltaBomb (R1, 6, AP8) | ShieldOfFaith, MartyrSpirit, OathOfFaith |
| Celestian Insidiant | Пехота | 36 | 5 | 13.5 | 8 | 10 | 3 | CondemnorBoltPistol (R1, 1×, 1.5, AP1); NullMace (ББ, AP2); FragGrenade (R1, 1.5) | ExpandedRanks1, SisterSuperior2, ShieldOfFaith |
| Death Cult Assassin | Пехота | 36 | 5 | 10 | 4 | 8 | 3 | PowerBlade (ББ, AP4) | UncannyReflexes, MartyrSpirit, ExpandedRanks1 |
| Imagifier | Поддержка | 36 | 3 | 7.5 | 8 | 8 | 3 | Boltgun (R2, 2×, 1.5, AP1); FragGrenade (R1, 1.5); MeltaBomb (R1, 6, AP8) | ShieldOfFaith, MartyrSpirit, OathOfFaith |
| Серафим | Пехота | 36 | 5 | 15 | 6 | 8 | 3 | SeraphimHandFlamer (R1, 2×, 1, AP1); FragGrenade (R1, 1.5) | AngelicVisage, MartyrSpirit, OathOfFaith |
| Опорный пункт веры † | Укрепление | 36 | — | 50 | 8 | 10 | 0 | TwinLinkedBoltgunarray (R2, 2×, 1.5, AP1); TwinLinkedMultiMeltaarray (R2, 1×, 6, AP8); TwinLinkedHeavyFlamerarray (R1, 1×, 2, AP2) | ShieldOfFaith, SisterSuperior, SisterSuperior2 |
| Техножрец машиновидец | Поддержка | 36 | 3 | 9 | 8 | 10 | 3 | PowerAxe (ББ, AP6); ServoArm (ББ, AP8) | ExpandedRanks2 |
| Канонисса | Герой | 42 | — | 14 | 9 | 12 | 3 | PowerSword (ББ, AP4); CombiFlamer (R1, 1×, 1.5, AP1); CondemnorBoltgunSilverStake (R2, 1×, 2) | ShieldOfFaith, Martyrdom, OathOfFaith |
| Диалогус | Герой | 42 | — | 14 | 8 | 10 | 3 | DialogusStaff (ББ) | ShieldOfFaith, OathOfFaith, MartyrSpirit |
| Доминионки | Пехота | 42 | 4 | 15 | 8 | 8 | 3 | DominionFlamer (R1, 1×, 2, AP1); FragGrenade (R1, 1.5); MeltaBomb (R1, 6, AP8) | ShieldOfFaith, MartyrSpirit, OathOfFaith |
| Госпитальерки | Поддержка | 42 | 3 | 7.5 | 8 | 8 | 3 | BoltPistol (R1, 1×, 1.5, AP1) | ShieldOfFaith, MartyrSpirit, OathOfFaith |
| Испепелитель | Транспорт | 42 | — | 24 | 7 | 8 | 4 | TwinLinkedHeavyFlamerImmolator (R1, 2×, 2, AP2); HeavyBolter (R2, 3×, 2, AP2); HunterKillerMissile (R3, 1×, 8, AP4) | ShieldOfFaith, MartyrSpirit, OathOfFaith |
| Истребитель «Молния» | Авиация | 42 | — | 16 | 7 | 8 | 6 | Lascannon (R3, 1×, 8, AP6); SkystrikeMissile (R3, 1×, 4, AP4) | ShieldOfFaith, MartyrSpirit, SisterSuperior2 |
| Mortifier | Техника/монстр | 42 | 1 | 24 | 6 | 8 | 3 | HeavyFlamer (R1, 1×, 2, AP2); PenitentBuzzBlade (ББ, 4, AP8) | VehicleUpgrade, Zealot, AnguishOfTheUnredeemed |
| Инквизитор Ордо Еретикус | Герой | 42 | — | 18 | 8 | 12 | 3 | WitchbaneCrossbow (R1, 4×, 1.5, AP6); AbsolutionMaul (ББ, AP6) | ShieldOfFaith, Martyrdom |
| Retributor | Пехота | 42 | 4 | 10 | 8 | 8 | 3 | RetributorMultiMelta (R2, 1×, 6, AP5); FragGrenade (R1, 1.5); MeltaBomb (R1, 6, AP8) | ShieldOfFaith, MartyrSpirit, OathOfFaith |
| Воздаятельницы с тяжёлыми болтерами | Пехота | 42 | 4 | 10 | 8 | 8 | 3 | RetributorHeavyBolter (R2, 3×, 2, AP2); FragGrenade (R1, 1.5); MeltaBomb (R1, 6, AP8) | ShieldOfFaith, MartyrSpirit, OathOfFaith |
| Sister Repentia | Пехота | 42 | 4 | 16 | 0 | 8 | 3 | Eviscerator (ББ, AP6); FragGrenade (R1, 1.5); MeltaBomb (R1, 6, AP8) | AngelicVisage, MartyrSpirit, OathOfFaith |
| Zephyrim | Пехота | 42 | 5 | 17.5 | 8 | 8 | 3 | BoltPistol (R1, 1×, 1.5, AP1); PowerSwordZephyrim (ББ, 1.5×, AP7); FragGrenade (R1, 1.5) | AngelicVisage, MartyrSpirit, OathOfFaith |
| Avenger Strike Fighter | Авиация | 48 | — | 20 | 7 | 8 | 5 | AvengerBoltCannon (R2, 10×, 2, AP4); HellstrikeMissile (R3, 1×, 8, AP6) | SisterSuperior2, SisterSuperior, ShieldOfFaith |
| Castigator | Техника/монстр | 48 | — | 36 | 8 | 8 | 4 | CastigatorBattleCannonPyreShell (R2, 1×, 3, AP2); CastigatorBattleCannonSanctifiedShell (R2, 1×, 10, AP6); HeavyBolter (R2, 3×, 2, AP2) | ShieldOfFaith, MartyrSpirit, OathOfFaith |
| Celestian Sacresant | Пехота | 48 | 3 | 21 | 10 | 10 | 3 | AnointedHalberd (ББ, 1.5×, AP6); BoltPistol (R1, 1×, 1.5, AP1); FragGrenade (R1, 1.5) | ShieldOfFaith, MartyrSpirit, SacresantShield |
| Exorcist | Техника/монстр | 54 | — | 30 | 8 | 8 | 4 | ExorcistMissileLauncher (R3, 3×, 8, AP6); HeavyBolter (R2, 3×, 2, AP2) | ShieldOfFaith, MartyrSpirit, OathOfFaith |
| Paragon Warsuit | Техника/монстр | 54 | 2 | 32 | 10 | 10 | 3 | MultiMelta (R2, 1×, 6, AP8); ParagonGrenadeLauncher (R2, 2×, 3, AP2); ParagonWarBlade (ББ, 1, AP6) | ShieldOfFaith, MartyrSpirit, OathOfFaith |
| Храм Святой Целестины | Герой | 54 | — | 20 | 10 | 12 | 3 | TheArdentBladeMelee (ББ, AP10); TheArdentBladeRanged (R2, 1×, 2, AP2) | ShieldOfFaith, Martyrdom, OathOfFaith |
| Cerastus Knight Lancer | Техника/монстр | 66 | — | 72 | 8 | 12 | 3 | CerastusShockLanceRanged (R3, 6×, 4, AP6); CerastusShockLanceMelee (ББ); Stomp (R1, AP6) | IonGauntletShield, ShieldOfFaith, MartyrSpirit |

_Без цены (штабы, укрепления, призывы, варианты): Enclave (Транспорт), Headquarters (Транспорт)._

_† — нет прямого производства в зданиях (призыв, вариант, квест или саммон)._

**Идентичность.** Религиозная пехота с `ShieldOfFaith` (снижение урона), `MartyrSpirit` (смерть поддерживает мораль) и `OathOfFaith` (штраф к точности и запрет Щита веры — вероятно, выбор/дебафф). Очень много пехоты и поддержки.

**Сильно.** Плотная аура поддержки: Сестры-супериоры повышают мораль всем, Мартир-спирит смягчает потери. Хорошие герои (Канонисса 14, Святая Целестина 20, Диалогус 14). Экзорцист и Кастигатор дают дальний огонь, Парагон-костюм 32 HP за 54.

**Слабо.** Это самая хрупкая по HP на модель фракция среди elitных: Воздаятельницы 10 HP отряда за 42, Имагифер 7.5 за 36, Госпитальерки 7.5 за 42. Броня 8 не спасает от Blast-оружия, которого в игре много. Оружие ближнего боя хорошее, но тела маленькие.

**PvP.** Очень уязвимы к шаблонному/взрывному оружию (Орки, Астра Милитарум, Космодесант, Демоны). Сильны против одиночных целей и в обороне за счёт аур. Матч с Тиранидами/Орками на массовый Blast может быть провальным.

## 4.5 Эльдары (Eldar)

_Подразделений: 29 в базе, 27 с ценой, 26 производятся в зданиях. Средняя цена: 44.7. Роли: Пехота 11, Техника/монстр 7, Герой 5, Авиация 2, Укрепление 1, Транспорт 1. Средняя броня: 6.2; средний HP отряда: 25.3._

| Юнит | Архетип | Цена | Мод. | HP отр. | Броня | Мораль | Движ. | Вооружение | Ключевые черты |
|---|---|---:|---:|---:|---:|---:|---:|---|---|
| Врата Паутины † | Укрепление | 24 | — | 32 | 6 | 0 | 0 | — | — |
| Стражники | Пехота | 30 | 6 | 12 | 5 | 8 | 3 | ShurikenCatapult (R2, 2×, 1.5, AP1); PlasmaGrenade (R1, 1, AP2) | BattleFocus, SpiritPreservation |
| Анклав путников | Пехота | 36 | 5 | 10 | 4 | 8 | 3 | RangerLongRifle (R3, 2×, 1, AP2); PlasmaGrenade (R1, 1, AP2) | BattleFocus, SpiritPreservation |
| Сияющие Копья | Техника/монстр | 36 | 2 | 10 | 8 | 10 | 5 | LaserLanceMelee (ББ, AP4); LaserLanceRanged (R2, 1×, 3, AP4); TwinLinkedShurikenCatapult (R2, 2×, 1.5, AP1) | AerobaticGrace, BattleFocus, SpiritPreservation |
| Swooping Hawk | Пехота | 36 | 6 | 12 | 6 | 10 | 3 | Lasblaster (R2, 3×, 1, AP1); PlasmaGrenade (R1, 1, AP2); HaywireGrenade (R1, 0.75) | BattleFocus, SpiritPreservation |
| Howling Banshee | Пехота | 39 | 4 | 18 | 6 | 10 | 4 | ShurikenPistol (R1, 1×, 1.5, AP1); PowerSwordBanshee (ББ, 2.5×, AP4); PlasmaGrenade (R1, 1, AP2) | BansheeMask, Dodge, BattleFocus |
| Warp Spider | Пехота | 39 | 5 | 17.5 | 8 | 10 | 3 | DeathSpinner (R1, 2×, 3) | BattleFocus, SpiritPreservation |
| Автарх | Герой | 42 | — | 18 | 6 | 12 | 4 | PowerSword (ББ, AP4); FusionPistol (R1, 1×, 6, AP8); HaywireGrenade (R1, 0.75) | BattleFocus, Forceshield, SpiritPreservation |
| Тёмные Жнецы | Пехота | 42 | 3 | 9 | 8 | 10 | 3 | ReaperLauncherStarshotMissile (R3, 1×, 8, AP4); ReaperLauncherStarswarmMissile (R3, 4×, 2, AP1); PlasmaGrenade (R1, 1, AP2) | InescapableAccuracy, ReaperRangefinder, SpiritPreservation |
| Fire Dragon | Пехота | 42 | 4 | 14 | 8 | 10 | 3 | FusionGun (R1, 1×, 6, AP8); PlasmaGrenade (R1, 1, AP2) | AssuredDestruction, BattleFocus, SpiritPreservation |
| Шершень | Техника/монстр | 42 | — | 20 | 6 | 10 | 4 | HornetPulseLaser (R2, 5×, 2, AP4) | SpiritPreservation, HoloFields, StarEngines |
| Spiritseer | Герой | 42 | — | 16 | 2 | 10 | 3 | CloseCombatWeapon (ББ); WitchStaff (ББ) | BattleFocus, RuneArmour, SpiritPreservation |
| Платформа тяжёлого оружия: лазерное копьё | Техника/монстр | 42 | 2 | 24 | 6 | 8 | 3 | LaserLanceSupportBattery (R3, 1×, 10, AP8) | BattleFocus, SpiritPreservation |
| Vyper | Техника/монстр | 42 | 1 | 24 | 6 | 10 | 4 | EldarMissileLauncherPlasmaMissile (R3, 4×, 1.5, AP2); EldarMissileLauncherStarshotMissile (R3, 2×, 8, AP4); EldarMissileLauncherStarhawkMissile (R3, 2×, 8, AP2) | SpiritPreservation, HoloFields, StarEngines |
| Wave Serpent | Транспорт | 42 | — | 32 | 6 | 10 | 4 | TwinLinkedShurikenCannon (R2, 3×, 3, AP1); TwinLinkedShurikenCatapult (R2, 2×, 1.5, AP1); SerpentShield (R2, 4×, 3) | HoloFields, SerpentShield, StarEngines |
| Багровый охотник | Авиация | 48 | — | 24 | 6 | 10 | 6 | BrightLance (R2, 1×, 6, AP6); PulseLaser (R3, 4×, 3, AP6) | MarksmansEye, Skyhunter, SpiritPreservation |
| Провидец Оседлавший ветер | Герой | 48 | — | 12 | 8 | 12 | 5 | Witchblade (ББ, AP2); TwinLinkedShurikenCatapult (R2, 2×, 1.5, AP1); EldritchStorm (R2, 1×, 1, AP4) | BattleFocus, RuneArmour, SpiritPreservation |
| Fire Prism | Техника/монстр | 48 | — | 36 | 8 | 10 | 4 | PrismCannonLance (R3, 1×, 8, AP7); PrismCannonFocused (R3, 2×, 2.67, AP5); PrismCannonDispersed (R3, 3×, 1.33, AP4) | HoloFields, StarEngines, SpiritPreservation |
| Следопыт | Герой | 48 | — | 14 | 6 | 11 | 3 | PathfinderLongRifle (R3, 1×, 6, AP2) | BattleFocus, SpiritPreservation |
| Warlock | Пехота | 48 | 4 | 16 | 0 | 10 | 3 | SingingSpearMelee (ББ, AP4); SingingSpearRanged (R2, 1×, 4, AP4); ShurikenPistol (R1, 1×, 1.5, AP1) | BattleFocus, RuneArmour, SpiritPreservation |
| Wraithblade | Пехота | 48 | 5 | 27.5 | 5 | 12 | 3 | Ghostaxe (ББ, AP4) | Forceshield, Rage, SpiritPreservation |
| Wraithlord | Пехота | 48 | — | 36 | 8 | 12 | 3 | BrightLance (R2, 1×, 6, AP6); Flamer (R1, 1×, 1.5, AP1); Ghostglaive (ББ, AP6) | SpiritPreservation |
| Храм Кхейна | Герой | 54 | — | 30 | 8 | 12 | 3 | WailingDoomMelee (ББ, AP8); WailingDoomRanged (R2, 1×, 3, AP14) | BattleFocus, MoltenBody, SpiritPreservation |
| Истребитель Болиголов | Авиация | 54 | — | 24 | 6 | 10 | 6 | HeavyDScythe (R1, 1×, 12, AP6) | SpiritStones, SpiritPreservation |
| War Walker | Техника/монстр | 60 | 3 | 48 | 6 | 10 | 3 | BrightLance (R2, 1×, 6, AP6); Starcannon (R2, 3×, 3, AP6) | BattleFocus, PowerField, SpiritStones |
| Wraithknight | Пехота | 60 | — | 56 | 8 | 12 | 3 | Suncannon (R3, 8×, 3, AP6); Starcannon (R2, 3×, 3, AP6); Stomp (R1, AP6) | Scattershield, SpiritPreservation |
| Scorpion | Техника/монстр | 66 | — | 92 | 8 | 10 | 3 | TwinLinkedPulsar (R3, 6×, 6, AP8); ShurikenCannon (R2, 3×, 3, AP1) | ScorpionDamage, StarEngines, TitanHoloFields |

_Без цены (штабы, укрепления, призывы, варианты): Headquarters (Транспорт), Редут Паутины (Транспорт)._

_† — нет прямого производства в зданиях (призыв, вариант, квест или саммон)._

**Идентичность.** Максимальная мобильность: `BattleFocus` (действия не тратят движение) у 15 юнитов, `SpiritPreservation` (энергия от смерти) у 28, `HoloFields` (снижение урона после движения) у техники. Стеклянные ниндзя с хорошим уроном.

**Сильно.** Лучшая мобильность и позиционирование в игре. Врата Паутины дают телепорт по карте. Оружие: Вибрационное копьё, Огненный Призм, Скорпион 92 HP за 66. Псайкеры (Фарсир, Колдун, Духовидец) дают поддержку. Аватара Кхейна и Призрачный Рыцарь (56 HP) держат фронт.

**Слабо.** Броня (6.2) и HP моделей средние; много отрядов по 3–5 моделей с 2–4 HP. Ближний бой не их сильная сторона, кроме Соколиного Когтя и Баньши. Очень мало «танков», которые держат удар.

**PvP.** Один из лучших контроллеров карты за счёт мобильности; в руках умелого игрока может «играть в прятки» и фокусить. Ошибка стоит дорого: если поймали, отряд умирает. Опасные пары: против Орков/Тиранидов (много тел, зажимают по площади) и против Некронов (не убивают их достаточно быстро).

## 4.6 Друкхари (Drukhari)

_Подразделений: 24 в базе, 22 с ценой, 20 производятся в зданиях. Средняя цена: 41.7. Роли: Пехота 8, Транспорт 4, Техника/монстр 3, Герой 3, Авиация 2, Укрепление 1, Поддержка 1. Средняя броня: 5.4; средний HP отряда: 21.2._

| Юнит | Архетип | Цена | Мод. | HP отр. | Броня | Мораль | Движ. | Вооружение | Ключевые черты |
|---|---|---:|---:|---:|---:|---:|---:|---|---|
| Портал Паутины † | Укрепление | 24 | — | 16 | 6 | 0 | 0 | — | — |
| Воины-кабалиты | Пехота | 30 | 6 | 12 | 4 | 8 | 3 | SplinterRifle (R1, 2×, 1.5, AP1); HaywireGrenade (R1, 0.75); PlasmaGrenade (R1, 1, AP2) | PowerFromPain, RaidersTactics, RaidersTacticsHealingRate |
| Яд | Транспорт | 30 | — | 16 | 6 | 8 | 5 | SplinterCannon (R2, 4×, 2, AP3); SplinterRifleArray (R1, 2×, 1.5, AP1) | Flickerfield, SoulHunger |
| Яд † | Транспорт | 30 | — | 16 | 6 | 8 | 5 | SplinterRifleArray (R1, 2×, 1.5, AP1) | Flickerfield, SoulHunger |
| Ведьмы | Пехота | 30 | 6 | 12 | 3 | 8 | 3 | Razorflail (ББ, AP1); PlasmaGrenade (R1, 1, AP2); HaywireGrenade (R1, 0.75) | Dodge, PowerFromPain, RaidersTactics |
| Гелионы | Пехота | 36 | 5 | 15 | 4 | 8 | 3 | SplinterPods (R1, 3×, 2); Hellglaive (ББ, AP5); HaywireGrenade (R1, 0.75) | PowerFromPain, RaidersTactics, RaidersTacticsHealingRate |
| Разбойники | Техника/монстр | 36 | 3 | 12 | 6 | 8 | 5 | HeatLance (R1, 1×, 5, AP8) | PowerFromPain, RaidersTactics, RaidersTacticsHealingRate |
| Succubus | Герой | 36 | — | 20 | 5 | 10 | 4 | ArchiteGlaive (ББ, AP6); Agoniser (ББ, 5×); Whiplash (R2, 1×, AP3) | Dodge, PowerFromPain, RaidersTactics |
| Угробища | Пехота | 36 | 6 | 18 | 2 | 8 | 4 | WrackTools (ББ) | BladeArtists, RaidersTactics, RaidersTacticsHealingRate |
| Кронос | Поддержка | 42 | — | 24 | 8 | 12 | 3 | SpiritSyphon (R1, 1×, 1, AP4); CloseCombatWeapon (ББ) | SoulHunger |
| Гемункул | Герой | 42 | — | 18 | 2 | 10 | 3 | Scissorhand (ББ, AP2); StingerPistol (R1, 3×, 4, AP1) | RaidersTactics, RaidersTacticsHealingRate, SoulHunger |
| Мандрагоры | Пехота | 42 | 4 | 16 | 0 | 8 | 3 | CloseCombatWeapon (ББ); Baleblast (R1, 3×, 2); HaywireGrenade (R1, 0.75) | PowerFromPain, RaidersTactics, RaidersTacticsHealingRate |
| Raider | Транспорт | 42 | — | 24 | 6 | 8 | 5 | DisintegratorCannon (R2, 3×, 3, AP6); TormentGrenadeLaunchers (R2, 3×, 2, AP8); SplinterRifleArray (R1, 2×, 1.5, AP1) | NightShields, PowerFromPain, WeaponRacks |
| Scourge | Пехота | 42 | 5 | 12.5 | 6 | 8 | 3 | HaywireBlaster (R1, 1×, 1.5, AP2); PlasmaGrenade (R1, 1, AP2) | GhostplateArmour, PowerFromPain, RaidersTactics |
| Архонт | Герой | 48 | — | 28 | 6 | 12 | 4 | BlastPistol (R1, 3×, 4, AP6); Huskblade (ББ, AP4); AnimusVitae (R2, 1×, 3, AP6) | BladeArtists, PowerFromPain, RaidersTactics |
| Инкубы | Пехота | 48 | 4 | 24 | 8 | 10 | 3 | Klaive (ББ, AP6); HaywireGrenade (R1, 0.75); PlasmaGrenade (R1, 1, AP2) | Rampage, BladeArtists, PowerFromPain |
| Вернорождённые кабалиты | Пехота | 48 | 5 | 20 | 6 | 10 | 3 | SplinterCannon (R2, 4×, 2, AP3); HaywireGrenade (R1, 0.75); PlasmaGrenade (R1, 1, AP2) | PowerFromPain, RaidersTactics, RaidersTacticsHealingRate |
| Ravager | Техника/монстр | 48 | — | 24 | 7 | 8 | 5 | DisintegratorCannon (R2, 3×, 3, AP6); TormentGrenadeLaunchers (R2, 3×, 2, AP8) | NightShields, PowerFromPain, SoulHunger |
| Истребитель «Острокрыл» | Авиация | 54 | — | 24 | 6 | 8 | 6 | DisintegratorCannon (R2, 3×, 3, AP6); ShatterfieldMissile (R2, 1×, 4) | NightShields, PowerFromPain, SoulHunger |
| Талос | Техника/монстр | 54 | — | 32 | 8 | 12 | 3 | ChainFlails (ББ); CloseCombatWeapon (ББ); StingerPod (R2, 6×, 2, AP1) | SoulHunger |
| Tantalus | Транспорт | 60 | — | 60 | 8 | 8 | 5 | PulseDisintegrator (R2, 6×, 2, AP6); TormentGrenadeLaunchers (R2, 3×, 2, AP8); SplinterRifleArray (R1, 2×, 1.5, AP1) | Flickerfield, NightShields, PowerFromPain |
| Voidraven Bomber | Авиация | 60 | — | 24 | 6 | 8 | 6 | VoidLance (R2, 1×, 8, AP6); ImplosionMissile (R2, 1×, 3, AP6); VoidMine (2×, 6, AP6) | NightShields, PowerFromPain, SoulHunger |

_Без цены (штабы, укрепления, призывы, варианты): Headquarters (Транспорт), Headquarters (Транспорт)._

_† — нет прямого производства в зданиях (призыв, вариант, квест или саммон)._

**Идентичность.** Рейдерская фракция: `PowerFromPain` (10% снижение урона), `SoulHunger` (влияние за убийства), `RaidersTactics` (бонусы при выходе из транспорта) почти у всей пехоты. Быстрые, хилые, но накапливающие преимущество.

**Сильно.** Транспорты (Веном, Рейдер, Танталус) + высадка дают высокую скорость доставки урона. Хорошие ближние юниты: Инкубы 24 HP отряда, Талос 32, Гемункул 18. Лечение и снижение урона по мере боя. Средняя цена 41.7.

**Слабо.** Одна из самых низких средних броней в игре (5.4; ниже только у Орков 4.7) и низкий средний HP отряда (21.2). Мораль 8. Дальнобойная мощь ограничена сплинтер-оружием с малым уроном. Против высокой брони и AP у них мало ответа.

**PvP.** Снежок: чем дольше живут, тем сильнее. Против бурста (Космодесант, Астра Милитарум, Тау) могут не пережить первый залп. Их сильная сторона — короткие агрессивные размены и контроль точек, слабая — затяжной бой с бронированным врагом.

## 4.7 Орки (Orks)

_Подразделений: 38 в базе, 36 с ценой, 36 производятся в зданиях. Средняя цена: 39.3. Роли: Пехота 15, Техника/монстр 5, Транспорт 5, Поддержка 4, Герой 3, Авиация 3, Колонизатор 1. Средняя броня: 4.7; средний HP отряда: 31.4._

| Юнит | Архетип | Цена | Мод. | HP отр. | Броня | Мораль | Движ. | Вооружение | Ключевые черты |
|---|---|---:|---:|---:|---:|---:|---:|---|---|
| Атакующие Сквиги | Пехота | 12 | 10 | 10 | 1 | 10 | 5 | AttackSquigBite (ББ) | Expendable, Bosspole, CreateOrkoidFungusOnDeath |
| Сквигг-бомбы | Пехота | 12 | 10 | 10 | 1 | 10 | 4 | SquigBomb (ББ, AP3) | Suicider, Expendable, Bosspole |
| Гретчины | Колонизатор | 20 | 14 | 14 | 0 | 3 | 3 | GretchinPistol (R1, 1×, 1); CloseCombatWeapon (ББ) | ExpandedRanks1, Bosspole, CreateOrkoidFungusOnDeath |
| Парни | Пехота | 24 | 6 | 18 | 2 | 6 | 3 | Slugga (R1, 1×, 1.5); Choppa (ББ); Stikkbomb (R1, 1.5) | ExpandedRanks1, Bosspole, CreateOrkoidFungusOnDeath |
| Гретчины-стрелки | Пехота | 24 | 7 | 14 | 0 | 3 | 3 | GretchinPistol (R1, 1×, 1); GretchinPistol (R1, 1×, 1); CloseCombatWeapon (ББ) | ExpandedRanks1, Bosspole, CreateOrkoidFungusOnDeath |
| Burna Boy | Пехота | 30 | 4 | 12 | 4 | 6 | 3 | Burna (R1, 1×, 1.5, AP1); Stikkbomb (R1, 1.5); BurnaBottle (R1, 1) | ExpandedRanks1, CreateOrkoidFungusOnDeath, MightMakesRight |
| Гретчины-громилы | Пехота | 30 | 7 | 14 | 1 | 3 | 3 | GretchinPistol (R1, 1×, 1); Blunderbuss (R1, 1×, 4, AP3) | ExpandedRanks1, Bosspole, CreateOrkoidFungusOnDeath |
| Гретчины-снайперы | Пехота | 30 | 7 | 14 | 0 | 3 | 3 | GretchinPistol (R1, 1×, 1); GretchinSniper (R2, 1×, 1); CloseCombatWeapon (ББ) | ExpandedRanks1, Bosspole, CreateOrkoidFungusOnDeath |
| Меки | Поддержка | 30 | 5 | 15 | 3 | 6 | 3 | KustomMegaSlugga (R1, 1×, 6, AP6); TankbustaBomb (R1, 4, AP8) | ExpandedRanks1, Bosspole, CreateOrkoidFungusOnDeath |
| Баивые багги | Техника/монстр | 30 | 1 | 18 | 6 | 6 | 4 | TwinLinkedBigShoota (R2, 3×, 2, AP1); Stikkbomb (R1, 1.5) | CreateOrkoidFungusOnDeath, GrotRiggers, MightMakesRight |
| Гретчины-камандос | Пехота | 36 | 10 | 15 | 1 | 4 | 3 | Hook (); Stikkbomb (R1, 1.5); TankbustaBomb (R1, 4, AP8) | ExpandedRanks1, Bosspole, CreateOrkoidFungusOnDeath |
| Killa Kan | Пехота | 36 | 2 | 24 | 5 | 6 | 3 | Skorcha (R1, 1×, 2, AP2); KanKlaw (ББ, AP6) | CreateOrkoidFungusOnDeath, GrotRiggers, MightMakesRight |
| Мегатрак Реактивный лом | Техника/монстр | 36 | — | 20 | 6 | 8 | 5 | RokkitKannon (R2, 1×, 6, AP4); TwinLinkedBigShoota (R2, 3×, 2, AP1); WingMissiles (R2, 1×, 6, AP4) | CreateOrkoidFungusOnDeath, MightMakesRight, GreenTideHealing |
| Мека-пушка | Поддержка | 36 | 2 | 20 | 6 | 4 | 3 | TraktorKannon (R3, 1×, 12, AP6) | CreateOrkoidFungusOnDeath, MightMakesRight, GreenTideHealing |
| Tankbusta | Пехота | 36 | 5 | 15 | 4 | 6 | 3 | RokkitLauncha (R2, 1×, 6, AP4); Stikkbomb (R1, 1.5); TankbustaBomb (R1, 4, AP8) | ExpandedRanks1, CreateOrkoidFungusOnDeath, Bosspole |
| Warbiker | Техника/монстр | 36 | 3 | 18 | 5 | 6 | 4 | TwinLinkedDakkagun (R1, 2×, 2, AP1); Choppa (ББ); TankbustaBomb (R1, 4, AP8) | Bosspole, CreateOrkoidFungusOnDeath, MightMakesRight |
| Камандос | Пехота | 39 | 5 | 25 | 2 | 6 | 4 | KustomShoota (R3, 2×, 1.5, AP1); Stikkbomb (R1, 1.5); TankbustaBomb (R1, 4, AP8) | ExpandedRanks1, ForestStalker, RuinStalker |
| Баивая фура | Транспорт | 42 | — | 40 | 6 | 8 | 4 | BigShoota (R2, 3×, 2, AP1); ZzapGun (R2, 1×, 8, AP6); RokkitLauncha (R2, 1×, 6, AP4) | CreateOrkoidFungusOnDeath, GrotRiggers, MightMakesRight |
| Deff Dread | Пехота | 42 | — | 32 | 9 | 8 | 3 | RokkitLauncha (R2, 1×, 6, AP4); PowerKlaw (ББ, AP6) | CreateOrkoidFungusOnDeath, GrotRiggers, MightMakesRight |
| Смертолёт | Техника/монстр | 42 | 3 | 27 | 6 | 6 | 4 | TwinLinkedBigShoota (R2, 3×, 2, AP1); Bigbomm (1×, 6, AP6) | Bosspole, CreateOrkoidFungusOnDeath, MightMakesRight |
| Бальшый Сквигг | Пехота | 42 | 3 | 30 | 4 | 10 | 4 | SharpTeeth (ББ) | Bosspole, CreateOrkoidFungusOnDeath, MightMakesRight |
| Flash Gitz | Пехота | 42 | 4 | 28 | 5 | 6 | 3 | Snazzgun (R3, 4×, 2, AP3); Stikkbomb (R1, 1.5); BurnaBottle (R1, 1) | CreateOrkoidFungusOnDeath, MightMakesRight, Bosspole |
| Мегагроты | Поддержка | 42 | 8 | 16 | 8 | 4 | 3 | RokkitLauncha (R2, 1×, 6, AP4); TwinSaw (ББ, 2, AP6); Stikkbomb (R1, 1.5) | Bosspole, CreateOrkoidFungusOnDeath, MightMakesRight |
| Meganob | Пехота | 42 | 3 | 24 | 10 | 6 | 3 | TwinLinkedShoota (R1, 2×, 1.5); PowerKlaw (ББ, AP6); Stikkbomb (R1, 1.5) | Bosspole, CreateOrkoidFungusOnDeath, MightMakesRight |
| Painboy | Герой | 42 | — | 24 | 5 | 6 | 3 | UrtySyringe (ББ, 2×, AP6) | Bosspole, CreateOrkoidFungusOnDeath, MightMakesRight |
| Weirdboy | Герой | 42 | — | 24 | 2 | 6 | 3 | WeirdboyStaff (ББ, AP2); Frazzle (R2, 1×, 2); DaBigZzap (R2, 1×, 5, AP6) | Bosspole, MightMakesRight, MobRule |
| Башой Мек | Поддержка | 48 | 3 | 24 | 6 | 10 | 3 | KustomMegaBlasta (R2, 2×, 5, AP6); TankbustaBomb (R1, 4, AP8) | Bosspole, CreateOrkoidFungusOnDeath, Gitfinda |
| Дакка-истребитель | Авиация | 48 | — | 26 | 6 | 6 | 6 | TwinLinkedSupaShoota (R2, 3×, 3, AP2) | CreateOrkoidFungusOnDeath, Flyboss, GreenTideHealing |
| Убойный разрывала | Транспорт | 48 | — | 48 | 7 | 10 | 4 | BurstaKannon (R2, 1×, 12, AP6); BigShootaarray (R2, 3×, 2, AP1); RokkitLaunchaarray (R2, 1×, 6, AP4) | CreateOrkoidFungusOnDeath, GrotRiggers, MightMakesRight |
| Сквигосвинщики | Техника/монстр | 48 | 3 | 36 | 6 | 6 | 4 | StikkaRanged (R2, 2×, 4, AP4); SquighogJaws (ББ, AP3) | Bosspole, BeastSnagga, MobRule |
| Варбосс | Герой | 48 | — | 32 | 5 | 10 | 3 | PowerKlaw (ББ, AP6); AttackSquig (ББ); SnazzgunWarboss (R2, 8×, 2, AP1) | Bosspole, CreateOrkoidFungusOnDeath, EavyArmour |
| Жыгало-бомбила | Авиация | 54 | — | 30 | 7 | 6 | 5 | TwinLinkedSupaShoota (R2, 3×, 3, AP2); BurnaBomb (5×, 3, AP4); SkorchaMissile (R1, 1×, 6, AP6) | CreateOrkoidFungusOnDeath, GreenTideHealing, GrotGunner |
| Gorkanaut | Транспорт | 54 | — | 60 | 9 | 8 | 3 | DeffstormMegaShoota (R2, 7×, 3, AP2); TwinLinkedBigShoota (R2, 3×, 2, AP1); RokkitLauncha (R2, 1×, 6, AP4) | CreateOrkoidFungusOnDeath, GrotRiggers, GreenTideHealing |
| Гигантский Сквиггот | Транспорт | 60 | — | 120 | 6 | 8 | 3 | CloseCombatWeapon (ББ); SupaLobba (R3, 2×, 4, AP2); BigShootaarray (R2, 3×, 2, AP1) | MightMakesRight, GreenTideHealing |
| Wazbom Blastajet | Авиация | 60 | — | 40 | 6 | 6 | 6 | TwinLinkedSupaShoota (R2, 3×, 3, AP2); TwinLinkedWazbomMegaKannon (R2, 1×, 12, AP4); SmashaGun (R3, 1×, 8, AP6) | BlastajetAttackRun, BlastajetForceField, CreateOrkoidFungusOnDeath |
| Stompa | Транспорт | 72 | — | 192 | 9 | 10 | 3 | SupaGatler (R3, 7×, 4, AP4); DeffKannon (R3, 1×, 12, AP8); TwinLinkedBigShoota (R2, 3×, 2, AP1) | CreateOrkoidFungusOnDeath, GreenTideHealing, GrotRiggers |

_Без цены (штабы, укрепления, призывы, варианты): Headquarters (Транспорт), Headquarters (Транспорт)._

_† — нет прямого производства в зданиях (призыв, вариант, квест или саммон)._

**Идентичность.** Самая «оркская» фракция по духу и самая широкая по числу дешёвых тел: сквиги за 12, гротчины за 20–30, бои за 24. Вся фракция держится на `MightMakesRight` (влияние за атаку), `GreenTideHealing` (регенерация), `CreateOrkoidFungusOnDeath` (грибок после смерти) и `Scavenger` (руда за убийства).

**Сильно.** Дешевле всех (средняя 39.3) и самая живучая по среднему HP отряда (31.4). Стомпа 192 HP за 72 — абсолютный рекорд. Гаргантюанский Сквиггот 120 за 60. Механика грибков и регенерации делает их очень устойчивыми в затяжных боях. Очень много моделей на поле.

**Слабо.** Средняя броня 4.7 — худшая вместе с Друкхари; 3 юнита с бронёй 0. Мораль 6 у базы (хотя `MobRule`/`Bosspole` компенсируют в толпе). Точность хуже, оружие «грязное». Против Blast их плотные отряды страдают.

**PvP.** Массовый моб и давление на точки; сильны против хрупких элит (Сёстры, Тау) и медленных стрелков, если доживают. Слабы против АА-артиллерии и высокого AP. Сквиггот/Стомпа могут оказаться слишком сильными за цену, если их можно строить в обычном темпе.

## 4.8 Тираниды (Tyranids)

_Подразделений: 32 в базе, 30 с ценой, 27 производятся в зданиях. Средняя цена: 43.7. Роли: Пехота 10, Поддержка 6, Техника/монстр 6, Герой 4, Авиация 2, Укрепление 1, Транспорт 1. Средняя броня: 5.7; средний HP отряда: 30.1._

| Юнит | Архетип | Цена | Мод. | HP отр. | Броня | Мораль | Движ. | Вооружение | Ключевые черты |
|---|---|---:|---:|---:|---:|---:|---:|---|---|
| Споровые мины † | Пехота | 18 | 5 | 5 | 0 | 12 | 1 | FloatingDeath (ББ, AP2) | InfantryUpkeep, Suicider, ExplodedSporeburstCarapace |
| Hormagaunt | Пехота | 24 | 20 | 40 | 2 | 4 | 3 | ScythingTalons (ББ) | BoundingLeap, InfantryUpkeep, InstinctiveBehaviour |
| Термаганты | Пехота | 24 | 20 | 40 | 2 | 4 | 3 | Fleshborer (R2, 1×, 1.5) | BioAdaptations, InfantryUpkeep, InstinctiveBehaviour |
| Gargoyle | Пехота | 30 | 16 | 32 | 2 | 4 | 4 | BlindingVenom (ББ, 1.25); Fleshborer (R2, 1×, 1.5) | InfantryUpkeep, InstinctiveBehaviour, ExplodedSporeburstCarapace |
| Генокрады | Пехота | 36 | 6 | 18 | 4 | 10 | 3 | RendingClaws (ББ, AP4) | BioAdaptations, InfantryUpkeep, ToxinSacs |
| Малантропы | Поддержка | 36 | — | 16 | 4 | 12 | 3 | CloseCombatWeapon (ББ); ToxicMiasma (R1, 1×, 1) | InfantryUpkeep, Poisoned, PreyAdaptation |
| Neurolictor | Герой | 36 | 1 | 16 | 6 | 12 | 3 | TendrilsStingerAndTalons (ББ, AP4) | InfantryUpkeep, HiddenInPlainSight, NeurolictorInvulnerableSave |
| Выводок улья † | Укрепление | 36 | — | 24 | 6 | 0 | 0 | StranglethornCannon (R2, 1.5×, 3) | Tunnel2 |
| Тиранид-прайм | Герой | 36 | — | 24 | 8 | 12 | 3 | DeathspitterPrime (R2, 6×, 2, AP2); Boneswords (ББ, AP2) | InfantryUpkeep, ExplodedSporeburstCarapace, BioAdaptations |
| Тираноцит | Транспорт | 36 | — | 24 | 6 | 6 | 3 | BarbedStrangler (R2, 1×, 1.5, AP1) | ExtraMonstrousCreatureArmour, InstinctiveFire, VehiclesUpkeep |
| Warrior | Пехота | 39 | 3 | 24 | 6 | 12 | 3 | Devourer (R2, 3×, 1.5); ScythingTalons (ББ) | InfantryUpkeep, ExplodedSporeburstCarapace, BioAdaptations |
| Biovore | Пехота | 42 | 3 | 21 | 6 | 4 | 3 | SporeMineLauncher (R3, 1×, 1.5, AP3); SporeMineLauncher (R3, 1×, 1.5, AP3) | InfantryUpkeep, InstinctiveBehaviour, ExplodedSporeburstCarapace |
| Гибель † | Поддержка | 42 | — | 9 | 4 | 12 | 3 | CloseCombatWeapon (ББ); WarpBlastBurst (R2, 1×, 2, AP4); WarpBlastLance (R1, 1×, 12, AP6) | InfantryUpkeep, WarpField, ExplodedSporeburstCarapace |
| Hive Guard | Пехота | 42 | 2 | 24 | 6 | 4 | 3 | ImpalerCannon (R2, 2×, 6, AP4) | InfantryUpkeep, InstinctiveBehaviour, ExplodedSporeburstCarapace |
| Lictor | Пехота | 42 | 2 | 24 | 4 | 12 | 3 | ScythingTalons (ББ); RendingClaws (ББ, AP4) | InfantryUpkeep, ExplodedSporeburstCarapace, BioAdaptations |
| Ravener | Пехота | 42 | 3 | 27 | 4 | 4 | 4 | Deathspitter (R2, 3×, 2, AP3); RendingClaws (ББ, AP4); ScythingTalons (ББ) | InfantryUpkeep, InstinctiveBehaviour, ExplodedSporeburstCarapace |
| Venomthrope | Поддержка | 42 | 3 | 24 | 4 | 4 | 3 | LashWhips (ББ); ToxicMiasma (R1, 1×, 1) | InfantryUpkeep, InstinctiveBehaviour, Poisoned |
| Carnifex | Техника/монстр | 48 | — | 40 | 6 | 6 | 3 | BioPlasma (R2, 1×, 4, AP6); ScythingTalons (ББ); StranglethornCannon (R2, 1.5×, 3) | ExtraMonstrousCreatureArmour, InstinctiveBehaviour, VehiclesUpkeep |
| Harpy | Авиация | 48 | — | 20 | 8 | 10 | 5 | TwinLinkedHeavyVenomCannon (R2, 1×, 8, AP2); ScythingTalons (ББ); SporeMineCysts (R1, 1×, 1.5, AP2) | ExplodedSporeburstCarapace, BioAdaptations, ExtraMonstrousCreatureArmour |
| Haruspex | Техника/монстр | 48 | — | 28 | 8 | 6 | 3 | CrushingClaws (ББ); GraspingTongue (R1, 1×, 3, AP6); ThresherScythe (ББ, 6) | ExtraMonstrousCreatureArmour, InstinctiveBehaviour, VehiclesUpkeep |
| Tervigon | Герой | 48 | — | 40 | 8 | 12 | 3 | CrushingClaws (ББ); DesiccatorLarvae (R1, 1×, 0.5); StingerSalvo (R2, 4×, 2, AP2) | ExtraMonstrousCreatureArmour, SynapticBacklash, VehiclesUpkeep |
| Zoanthrope | Поддержка | 48 | 2 | 18 | 4 | 12 | 3 | CloseCombatWeapon (ББ); WarpBlastBurst (R2, 1×, 2, AP4); WarpBlastLance (R1, 1×, 12, AP6) | InfantryUpkeep, WarpField, ExplodedSporeburstCarapace |
| Exocrine | Техника/монстр | 54 | — | 35 | 6 | 6 | 3 | BioPlasmicCannon (R2, 6×, 4, AP6); ScythingTalons (ББ); ThresherScythe (ББ, 6) | ExtraMonstrousCreatureArmour, InstinctiveBehaviour, SymbioticTargeting |
| Карга | Авиация | 54 | — | 24 | 8 | 12 | 6 | DroolCannon (R1, 1×, 3, AP2); ScythingTalons (ББ); Tentaclids (R2, 1×, 2, AP1) | ExtraMonstrousCreatureArmour, InstinctiveBehaviour, RakingStrike |
| Капиллярная башня | Герой | 54 | — | 30 | 8 | 12 | 3 | DesiccatorLarvae (R1, 1×, 0.5); HeavyVenomCannon (R2, 2×, 8, AP5); PrehensilePincer (ББ, 5×, 1, AP1) | ExtraMonstrousCreatureArmour, VehiclesUpkeep, ExplodedSporeburstCarapace |
| Maleceptor | Поддержка | 54 | — | 36 | 6 | 12 | 3 | ScythingTalons (ББ); PsychicOverload (R2, 8×, 2, AP8) | ExtraMonstrousCreatureArmour, PsychicBarrier, VehiclesUpkeep |
| Trygon | Техника/монстр | 60 | — | 42 | 8 | 8 | 3 | BioElectricPulse (R1, 6×, 2, AP1); ScythingTalons (ББ); BioPlasma (R2, 1×, 4, AP6) | ExtraMonstrousCreatureArmour, InstinctiveBehaviour, VehiclesUpkeep |
| Tyrannofex | Техника/монстр | 60 | — | 42 | 10 | 8 | 3 | RuptureCannon (R2, 4×, 10, AP6); StingerSalvo (R2, 4×, 2, AP2) | ExtraMonstrousCreatureArmour, InstinctiveBehaviour, VehiclesUpkeep |
| Norn Emissary | Поддержка | 66 | — | 56 | 8 | 12 | 3 | ScythingTalons (ББ); RendingClaws (ББ, AP4); PsychicTendrilNeuroblast (R1, 3×, 3, AP4) | ExtraMonstrousCreatureArmour, UnnaturalResilience, VehiclesUpkeep |
| Scythed Hierodule | Техника/монстр | 66 | — | 100 | 8 | 12 | 3 | ScythingTalons (ББ); BioAcidSpray (R1, 1×, 3, AP4); Stomp (R1, AP6) | InstinctiveBehaviour, VehiclesUpkeep, ExtraMonstrousCreatureArmour |

_Без цены (штабы, укрепления, призывы, варианты): Headquarters (Транспорт), Пузырь выводка (Транспорт)._

_† — нет прямого производства в зданиях (призыв, вариант, квест или саммон)._

**Идентичность.** Рой + монстры: гаунты по 20 моделей и 40 HP за 24, монстры 35–100 HP, `BioAdaptations` (адаптации), `ExplodedSporeburstCarapace` (снижение урона при панцире рядом), `InstinctiveBehaviour` (потеря контроля у 15 юнитов), биомасса как ресурс.

**Сильно.** Очень дешёвая и плотная пехота (Гормогаунты/Термаганты 40 HP за 24). Мощные монстры: Хиеродула 100 за 66, Норн-эмиссар 56, Тиранофекс 42. Синаптические герои (Тиран Улья, Тиран-Прайм) держат рой. Авиация (Карга/Крылан) работает по воздуху.

**Слабо.** Мораль 4 у гаунтов, броня 2. `InstinctiveBehaviour` (15 из 32 юнитов) в PvP означает, что часть армии может играть не так, как надо (вопрос надёжности). Стартовые ресурсы фракции по XML: 25 влияния и 100 биомассы; энергии/руды/еды нет — экономика Тиранидов построена на биомассе, поэтому это не обязательно «сломанный старт», но сильно отличается от стандартных 25/25/25/50 у других фракций и требует проверки в игре. Обслуживание биомассой (`InfantryUpkeep`, `VehiclesUpkeep`).

**PvP.** Один из самых «снежных» матчапов: если рой дошёл, он сносит всё; если нет — рассыпается. Опасны для Тау/Эльдар, уязвимы к артиллерии и высокому AP. `InstinctiveBehaviour` делает их непредсказуемыми, что плохо для соревновательного плей.

## 4.9 Некроны (Necrons)

_Подразделений: 36 в базе, 34 с ценой, 31 производятся в зданиях. Средняя цена: 45.9. Роли: Пехота 12, Техника/монстр 9, Герой 6, Поддержка 2, Укрепление 2, Авиация 2, Транспорт 1. Средняя броня: 6.3; средний HP отряда: 33.5._

| Юнит | Архетип | Цена | Мод. | HP отр. | Броня | Мораль | Движ. | Вооружение | Ключевые черты |
|---|---|---:|---:|---:|---:|---:|---:|---|---|
| Каноптековые скарабеи | Пехота | 24 | 5 | 25 | 1 | 12 | 4 | CloseCombatWeapon (ББ) | AttackCityBonus, EntropicStrike, LivingMetal |
| Каноптековые скарабеи † | Пехота | 24 | 3 | 12 | 2 | 12 | 4 | CloseCombatWeapon (ББ) | AttackCityBonus, EntropicStrike, LivingMetal |
| Flayed One | Пехота | 30 | 5 | 15 | 6 | 10 | 3 | FlayerClaws (ББ, AP1) | AttackCityBonus, ReanimationProtocols |
| Воины Некронов | Пехота | 30 | 5 | 15 | 6 | 10 | 3 | WarriorGaussFlayer (R2, 1×, 1.8, AP1) | AttackCityBonus, ReanimationProtocols |
| Каноптековый реаниматор | Поддержка | 36 | — | 24 | 6 | 12 | 3 | AtomiserBeam (R2, 3×, 3) | AttackCityBonus, LivingMetal |
| Каноптековые пауки | Поддержка | 36 | — | 24 | 6 | 12 | 3 | CloseCombatWeapon (ББ); TwinLinkedParticleBeamer (R2, 1×, 3, AP1) | AttackCityBonus, LivingMetal |
| Deathmark | Пехота | 36 | 5 | 15 | 6 | 10 | 3 | SynapticDisintegrator (R3, 2×, 1, AP1) | AttackCityBonus, ReanimationProtocols |
| Ковчег духов | Транспорт | 36 | — | 24 | 6 | 12 | 4 | GaussFlayerArrayGhostark (R2, 6×, 1.5, AP1); GaussFlayerArrayManned (R2, 6×, 1.5, AP1) | LivingMetal, AttackCityBonus |
| Tomb Blade | Техника/монстр | 36 | 2 | 14 | 6 | 10 | 5 | TwinLinkedGaussBlaster (R2, 2×, 1) | AttackCityBonus, Nebuloscope, LivingMetal |
| Аннигиляционная баржа | Техника/монстр | 42 | — | 24 | 7 | 12 | 4 | GaussCannon (R2, 2×, 2, AP4); TwinLinkedTeslaDestructor (R2, 6.5×, 2) | AttackCityBonus, LivingMetal |
| Каноптековые призраки | Пехота | 42 | 2 | 20 | 7 | 12 | 4 | WhipCoils (ББ, AP3) | AttackCityBonus, LivingMetal, WraithForm |
| Криптек | Герой | 42 | — | 18 | 6 | 12 | 3 | StaffOfLight (R2, 1×, 8, AP4) | AttackCityBonus, ReanimationProtocols, Technomancer |
| Heavy Destroyer | Пехота | 42 | 2 | 20 | 8 | 12 | 3 | HeavyGaussCannon (R2, 1×, 8, AP6) | AttackCityBonus, JetPack, ReanimationProtocols |
| Immortal | Пехота | 42 | 4 | 20 | 8 | 12 | 3 | TeslaCarbine (R2, 1.5×, 3, AP3) | AttackCityBonus, ReanimationProtocols |
| Лорд | Герой | 42 | — | 25 | 8 | 12 | 3 | StaffOfLight (R2, 1×, 8, AP4); Voidblade (ББ, AP3) | AttackCityBonus, ReanimationProtocols, HeroReanimationBonus |
| Малый гаусс-пилон † | Укрепление | 42 | — | 36 | 7 | 12 | 0 | SmallGaussAnnihilator (R3, 1×, 10, AP6) | LivingMetal |
| Триархические охотники | Техника/монстр | 42 | — | 24 | 7 | 12 | 4 | HeatRayFocused (R2, 3×, 6, AP8); HeatRayDispersed (R1, 2×, 2, AP2) | AttackCityBonus, LivingMetal, TargetingRelay |
| Destroyer Lord | Герой | 48 | — | 32 | 8 | 12 | 3 | Warscythe (ББ, AP6) | AttackCityBonus, JetPack, PreferredEnemy |
| Doomsday Ark | Техника/монстр | 48 | — | 32 | 8 | 12 | 4 | DoomsdayCannonHighPower (R3, 1×, 10, AP8); DoomsdayCannonLowPower (R2, 1×, 6, AP4); GaussFlayerArray (R2, 8×, 1.5, AP1) | AttackCityBonus, LivingMetal |
| Уничтожитель-хексмарк | Пехота | 48 | 2 | 30 | 6 | 12 | 3 | EnmiticDisintegratorPistol (R3, 1×, 1.2, AP2) | AttackCityBonus, InescapableDeath, MultiThreatEliminator1 |
| Ночная коса | Авиация | 48 | — | 30 | 7 | 12 | 5 | TeslaDestructor (R2, 5×, 2) | AttackCityBonus, InvasionBeams, LivingMetal |
| Ophydian Destroyer | Пехота | 48 | 3 | 24 | 7 | 12 | 3 | OphydianHyperphaseWeapons (ББ, AP4) | AttackCityBonus, ReanimationProtocols, Wraithflight |
| Skorpekh Destroyer | Пехота | 48 | 5 | 40 | 8 | 12 | 3 | HyperphaseThreshers (ББ, AP6) | AttackCityBonus, HardwiredForDestruction, ReanimationProtocols |
| Трансцендентный К'тан | Техника/монстр | 48 | — | 20 | 6 | 12 | 3 | CloseCombatWeapon (ББ); TransdimensionalThunderboltTranscendent (R3, 1×, 15, AP5); SkyOfFallingStarsTranscendent (R3, 3×, 2, AP2) | AttackCityBonus, ImmuneToNaturalLaw |
| Преторианцы Триархии | Пехота | 48 | 3 | 20 | 7 | 12 | 4 | RodOfCovenantMelee (ББ, AP6); RodOfCovenantRanged (R2, 3×, 1, AP2) | AttackCityBonus, ReanimationProtocols |
| Осколок Мепет'рана, Обманщик | Герой | 54 | — | 30 | 0 | 12 | 3 | CosmicInsanity+ (R2, 3×, 3, AP8) | CtanRivalry, AttackCityBonus, CtanNecrodermis |
| Осколок Аза'города, Ночной Пожиратель | Герой | 54 | — | 50 | 0 | 12 | 3 | Scythe+ (ББ, AP14); GazeOfDeath+ (R3, 1×, 16, AP6); Punction+ (R2, 8×, 2, AP999) | CtanRivalry, AttackCityBonus, CtanNecrodermis |
| Осколок Маг'ладрота, Дракон Пустоты | Герой | 54 | — | 50 | 0 | 12 | 3 | VoidDragonSpearMelee+ (ББ, AP4); VoidDragonSpearRanged+ (R2, 2×, 8, AP6); CanoptekTail+ (ББ) | CtanRivalry, AttackCityBonus, CtanNecrodermis |
| Гибельная коса | Авиация | 60 | — | 30 | 7 | 12 | 6 | DeathRay (R2, 1×, 12, AP8) | AttackCityBonus, LivingMetal |
| Monolith | Техника/монстр | 60 | — | 64 | 10 | 12 | 3 | ParticleWhip (R2, 1×, 10, AP6); GaussFluxArc (R2, 6×, 2, AP2) | AttackCityBonus, EternityGate, LivingMetal |
| Obelisk | Техника/монстр | 60 | — | 64 | 10 | 12 | 3 | TeslaSphere (R2, 5×, 4) | AttackCityBonus, LivingMetal |
| Gauss Pylon † | Укрепление | 66 | — | 96 | 10 | 12 | 0 | GaussAnnihilator (R4, 1×, 30, AP6) | LivingMetal |
| Seraptek Heavy Construct | Техника/монстр | 72 | — | 72 | 8 | 12 | 3 | SynapticObliterator (R3, 2×, 12, AP6); TransdimensionalProjector (R2, 1×, 3, AP4); Stomp (R1, AP6) | AttackCityBonus, ContainmentField, LivingMetal |
| Тессерактовый Склеп | Техника/монстр | 72 | — | 100 | 10 | 12 | 3 | TeslaSphere (R2, 5×, 4); TransdimensionalThunderboltCoalescent (R4, 1×, 20, AP8); SkyOfFallingStarsCoalescent (R4, 4×, 4, AP2) | AttackCityBonus, LivingMetal, VengeanceOfTheEnchained |

_Без цены (штабы, укрепления, призывы, варианты): Headquarters (Транспорт), Царский двор (Транспорт)._

_† — нет прямого производства в зданиях (призыв, вариант, квест или саммон)._

**Идентичность.** Аттриционная крепость: `ReanimationProtocols` и `LivingMetal` (регенерация каждый ход), высокая броня, телепорт через Врата Вечности, гауссовое оружие с AP. Много техники и конструктов.

**Сильно.** Самый высокий средний HP отряда (33.5) и много техники 60–100 HP (Монолит 64, Обелиск 64, Ковчег Тессеракт 100, Серптеп 72). 6 героев, включая К’тан. Регенерация делает их лучшими в затяжных разменах. Гаусс AP хорош против тяжёлой брони.

**Слабо.** Дорогие (45.9). Медленные (3–4). Соперничество К’тан (`CtanRivalry`): за каждого второго и третьего осколка в радиусе 100 начисляется дополнительное энергосодержание (+24 и +30), которое частично снижается при близком расположении — это ощутимый, но не катастрофический ограничитель (мультипликатора ×5/×10 в XML нет). Часть юнитов имеет низкую броню (у осколков К’тан 0) и является «стеклянными пушками» при высокой цене.

**PvP.** Очень сильны в поздней игре и на обороне; слабы к раннему рашу и к потере темпа. Против них нужно либо быстрое убийство, либо такой же аттришн. Могут быть проблемой для фракций без мортир/высокого урона.

## 4.10 Тау (Tau)

_Подразделений: 50 в базе, 48 с ценой, 38 производятся в зданиях. Средняя цена: 39.2. Роли: Пехота 21, Поддержка 9, Техника/монстр 6, Герой 4, Авиация 3, Прочее 2, Транспорт 2, Укрепление 1. Средняя броня: 6.3; средний HP отряда: 19.1._

| Юнит | Архетип | Цена | Мод. | HP отр. | Броня | Мораль | Движ. | Вооружение | Ключевые черты |
|---|---|---:|---:|---:|---:|---:|---:|---|---|
| Дроны с гравизамедлителем MV33 † | Поддержка | 24 | 3 | 6 | 6 | 6 | 3 | — | VehicleUpgrade, AllOffensivUpgrade2, AllDefensivUpgrade2 |
| Гуэ'веса'ла | Пехота | 24 | 8 | 16 | 5 | 6 | 3 | PulseRifle (R2, 2×, 2, AP1); PhotonGrenade (R1, 2, AP1); EMPGrenade (R1, 0.75) | AuxiliaryUpgrade, AllOffensivUpgrade2, AllDefensivUpgrade2 |
| Guevesaui+ | Пехота | 24 | 5 | 18 | 5 | 6 | 3 | PulseCarbine+ (R1, 2×, 2, AP3); PhotonGrenade (R1, 2, AP1); EMPGrenade (R1, 0.75) | AuxiliaryUpgrade, AllOffensivUpgrade2, AllDefensivUpgrade2 |
| Базовая поддержка дронами † | Пехота | 24 | 3 | 6 | 3 | 6 | 3 | TwinLinkedPulseCarbine (R1, 2×, 2, AP1) | VehicleUpgrade, AllOffensivUpgrade2, AllDefensivUpgrade2 |
| Дроны-перехватчики MV17 † | Пехота | 24 | 3 | 6 | 6 | 6 | 3 | TwinLinkedIonRifleStandard (R2, 1×, 4, AP2); TwinLinkedIonRifleOvercharged (R2, 1×, 6, AP2) | DroneControllerInRange, JetPack, SupportingFire |
| Обученные гончие круутов | Прочее | 24 | 7 | 14 | 2 | 4 | 5 | CloseCombatWeapon (ББ) | AuxiliaryUpgrade, AllOffensivUpgrade2, AllDefensivUpgrade2 |
| Marker Drone † | Пехота | 24 | 3 | 6 | 3 | 6 | 3 | — | VehicleUpgrade, AllOffensivUpgrade2, AllDefensivUpgrade2 |
| Дроны с импульсным ускорителем MV31 † | Поддержка | 24 | 3 | 6 | 6 | 6 | 3 | — | VehicleUpgrade, AllOffensivUpgrade2, AllDefensivUpgrade2 |
| Дроны-разведчики MB3 † | Пехота | 24 | 3 | 6 | 6 | 6 | 3 | BurstCannon (R2, 4×, 3, AP3) | VehicleUpgrade, AllOffensivUpgrade2, AllDefensivUpgrade2 |
| Shield Drone † | Поддержка | 24 | 3 | 6 | 3 | 6 | 3 | — | VehicleUpgrade, AllOffensivUpgrade2, AllDefensivUpgrade2 |
| Экранированные ракетные дроны MV84 † | Пехота | 24 | 3 | 9 | 6 | 6 | 3 | MissilePod (R2, 2×, 4, AP2) | DroneControllerInRange, JetPack, Shielded |
| Снайперские дроны MV71 † | Пехота | 24 | 3 | 6 | 6 | 6 | 3 | LongshotPulseRifle+ (R3, 1×, 3) | VehicleUpgrade, AllOffensivUpgrade2, AllDefensivUpgrade2 |
| Стелс-дроны MV5 † | Пехота | 24 | 2 | 4 | 6 | 6 | 3 | — | JetPack |
| Дрон-строитель | Поддержка | 30 | 3 | 6 | 6 | 6 | 3 | — | VehicleUpgrade, AllOffensivUpgrade2, AllDefensivUpgrade2 |
| Воины Огня | Пехота | 30 | 5 | 15 | 6 | 6 | 3 | PulseRifle (R2, 2×, 2, AP1); PhotonGrenade (R1, 2, AP1); EMPGrenade (R1, 0.75) | InfantryUpgrade, AllOffensivUpgrade2, AllDefensivUpgrade2 |
| Команда прорыва воинов Огня | Пехота | 30 | 5 | 15 | 6 | 6 | 3 | PulseBlaster (R1, 2×, 2, AP3); PhotonGrenade (R1, 2, AP1); EMPGrenade (R1, 0.75) | InfantryUpgrade, AllOffensivUpgrade2, AllDefensivUpgrade2 |
| Guevesaui Medic+ | Поддержка | 30 | 5 | 18 | 5 | 6 | 4 | PulsePistol+ (R1, 1×, 2, AP1); PhotonGrenade (R1, 2, AP1); EMPGrenade (R1, 0.75) | AuxiliaryUpgrade, AllOffensivUpgrade2, AllDefensivUpgrade2 |
| Bike+ | Техника/монстр | 36 | 3 | 9 | 6 | 8 | 5 | FusionBlaster (R2, 1×, 6, AP8); TwinLinkedPulseCarbine (R1, 2×, 2, AP1) | VehicleUpgrade, AllOffensivUpgrade2, AllDefensivUpgrade2 |
| Kroot Warrior | Пехота | 36 | 8 | 24 | 3 | 6 | 4 | KrootRifle (R2, 1×, 2, AP2); KrootBayonet (ББ, AP2) | AuxiliaryUpgrade, AllOffensivUpgrade2, AllDefensivUpgrade2 |
| TX4 Пиранья | Техника/монстр | 36 | — | 16 | 6 | 10 | 5 | FusionBlaster (R2, 1×, 6, AP8); TwinLinkedPulseCarbineVehicle (R2, 2×, 2, AP1); SeekerMissile (R4, 1×, 4, AP6) | VehicleUpgrade, AllOffensivUpgrade2, AllDefensivUpgrade2 |
| Tetra+ | Техника/монстр | 36 | — | 16 | 6 | 10 | 6 | PulseRifle (R2, 2×, 2, AP1) | VehicleUpgrade, AllOffensivUpgrade2, AllDefensivUpgrade2 |
| Веспид-жалокрыл | Прочее | 36 | 4 | 16 | 5 | 4 | 4 | NeutronBlaster1 (R1, 2×, 2, AP4); PhotonGrenade (R1, 2, AP1); EMPGrenade (R1, 0.75) | AuxiliaryUpgrade, AllOffensivUpgrade2, AllDefensivUpgrade2 |
| Кадровый Огненный Клинок | Герой | 42 | — | 14 | 7 | 10 | 3 | PulseRifleFireblade (R2, 4×, 2, AP1); PhotonGrenade (R1, 2, AP1); EMPGrenade (R1, 0.75) | InfantryUpgrade, AllOffensivUpgrade2, AllDefensivUpgrade2 |
| Crisis Battlesuit | Пехота | 42 | 3 | 24 | 8 | 8 | 3 | Flamer (R1, 1×, 1.5, AP1); MissilePod (R2, 2×, 4, AP2) | BlacksunFilter, JetPack, SupportSystems |
| Devilfish | Транспорт | 42 | — | 30 | 7 | 10 | 4 | BurstCannon (R2, 4×, 3, AP3); SeekerMissile (R4, 1×, 4, AP6); TwinLinkedPulseCarbineVehicle (R2, 2×, 2, AP1) | VehicleUpgrade, AllOffensivUpgrade2, AllDefensivUpgrade2 |
| Ethereal | Герой | 42 | — | 14 | 3 | 12 | 3 | HonourBlade (ББ) | AuxiliaryUpgrade, AllOffensivUpgrade2, AllDefensivUpgrade2 |
| Firesight+ | Пехота | 42 | — | 6 | 6 | 8 | 3 | PulsePistol+ (R1, 1×, 2, AP1); PhotonGrenade (R1, 2, AP1); EMPGrenade (R1, 0.75) | InfantryUpgrade, AllOffensivUpgrade2, AllDefensivUpgrade2 |
| Kroot Shaper | Герой | 42 | — | 20 | 6 | 12 | 4 | KrootPairedDaggers (ББ, AP5) | AuxiliaryUpgrade, AllOffensivUpgrade2, AllDefensivUpgrade2 |
| Налётчики на крутоксах | Пехота | 42 | 3 | 30 | 4 | 6 | 4 | KrootPistolAndHuntingJavelin (R1, 2×, 1.5); CloseCombatWeaponKrootox (ББ, AP3) | AuxiliaryUpgrade, AllOffensivUpgrade2, AllDefensivUpgrade2 |
| Наездники на крутоксах | Пехота | 42 | 3 | 30 | 4 | 6 | 4 | KrootGun (R2, 4×, 2, AP2); CloseCombatWeaponKrootox (ББ, AP3) | AuxiliaryUpgrade, AllOffensivUpgrade2, AllDefensivUpgrade2 |
| Транспортный корабль «Касатка» | Транспорт | 42 | — | 15 | 8 | 10 | 5 | OrcaMissilePod (R2, 2×, 1, AP2); SeekerMissile (R4, 1×, 4, AP6); OrcaTwinLinkedBurstCannon (R2, 4×, 1) | AdvancedTargetingSystem, AutomatedRepairSystem, BlacksunFilter |
| Pathfinder | Пехота | 42 | 4 | 12 | 6 | 6 | 3 | IonRifleStandard (R2, 2×, 5, AP3); IonRifleOvercharged (R3, 2×, 5, AP3); PhotonGrenade (R1, 2, AP1) | InfantryUpgrade, AllOffensivUpgrade2, AllDefensivUpgrade2 |
| Команда в БСК XV25 Невидимка | Пехота | 42 | 3 | 9 | 8 | 8 | 3 | FusionBlaster (R2, 1×, 6, AP8) | InfantryUpgrade, AllOffensivUpgrade2, AllDefensivUpgrade2 |
| Broadside Battlesuit | Пехота | 48 | 3 | 24 | 10 | 8 | 3 | TwinLinkedHeavyRailRifle (R3, 1×, 6, AP8); TwinLinkedSmartMissileSystem (R3, 4×, 2, AP1); SeekerMissile (R4, 1×, 4, AP6) | BlacksunFilter, SupportSystems |
| Commander | Герой | 48 | — | 24 | 8 | 12 | 4 | BurstCannon (R2, 4×, 3, AP3); MissilePod (R2, 2×, 4, AP2) | BlacksunFilter, JetPack, RipykaVa |
| Ghostkeel Battlesuit | Поддержка | 48 | — | 20 | 8 | 10 | 4 | CyclicIonRakerStandard (R2, 8×, 4); CyclicIonRakerOvercharged (R2, 5×, 4, AP4); TwinLinkedFusionBlaster (R2, 1×, 6, AP8) | BlacksunFilter, GhostkeelElectrowarfareSuite, JetPack |
| Боевой корабль TX7 Рыба-молот | Техника/монстр | 48 | — | 36 | 7 | 10 | 4 | RailgunWithSolidShot (R3, 1×, 10, AP8); TwinLinkedBurstCannon (R2, 4×, 3, AP3) | SupportSystems, BlacksunFilter |
| Истребитель AX3 Акула-Бритва | Авиация | 48 | — | 20 | 6 | 6 | 6 | QuadIonTurretStandard (R2, 4×, 4, AP2); QuadIonTurretOvercharged (R2, 1×, 6, AP2); BurstCannon (R2, 4×, 3, AP3) | SupportSystems, BlacksunFilter |
| Sun Shark Bomber | Авиация | 48 | — | 26 | 6 | 6 | 5 | TwinLinkedMissilePod (R2, 2×, 4, AP2); PulseBomb (3×, 3, AP2) | NetworkedMarkerlight, SupportSystems |
| Tidewall Gunrig | Укрепление | 48 | — | 32 | 6 | 10 | 0 | SupremacyRailgun (R4, 2×, 8, AP8) | MobileDefencePlatform, SupportSystems, ArmourHunter |
| XV882+ | Пехота | 48 | 3 | 24 | 10 | 10 | 3 | TwinLinkedHeavyRailRifle+ (R4, 1×, 5, AP8); SmartMissileSystem+ (R1, 4×, 2, AP1) | BlacksunFilter, SupportSystems, SupportingFire |
| Корабль ПВО ТХ78 Небесный скат | Техника/монстр | 52 | — | 36 | 7 | 10 | 4 | SeekerMissile (R4, 1×, 4, AP6); SeekerMissile (R4, 1×, 4, AP6); TwinLinkedSmartMissileSystemTX78 (R3, 10×, 2, AP3) | VehicleUpgrade, AllOffensivUpgrade2, AllDefensivUpgrade2 |
| Hazard Pulse+ | Пехота | 54 | 2 | 24 | 9 | 12 | 3 | PulseSubmunitionsRifleIEM+ (R2, 2×, 1.5); PulseSubmunitionsRifleIon+ (R2, 1×, 4, AP2); PhasedIonGun+ (R2, 2×, 5, AP4) | BlacksunFilter, SupportSystems, SupportingFire |
| БСК XV104 Быстрина | Поддержка | 54 | — | 34 | 10 | 10 | 4 | IonAcceleratorStandard (R3, 5×, 4, AP3); IonAcceleratorOvercharged (R3, 3×, 7, AP7); TwinLinkedPlasmaRifle (R2, 1×, 8, AP6) | BlacksunFilter, JetPack, RiptideShieldGenerator |
| БСК XV107 Р'Варна | Поддержка | 60 | — | 30 | 10 | 10 | 3 | PulseSubmunitionsCannon (R3, 4×, 4, AP4) | BlacksunFilter, IntegratedShieldGenerator, ArmourHunter |
| Команда в АСК KV128 Нагон | Поддержка | 60 | — | 42 | 8 | 10 | 3 | PulseDriverCannon (R3, 1×, 12, AP6); TwinLinkedSmartMissileSystem (R3, 4×, 2, AP1); ClusterRocketSystem (R3, 14×, 2, AP1) | StabilisingAnchors, SupportSystems |
| Crayfish+ | Техника/монстр | 72 | — | 56 | 11 | 10 | 3 | RailDestroyer+ (R4, 1×, 12, AP8); MissilePod+ (R2, 2×, 4, AP2) | VehicleUpgrade, AllOffensivUpgrade2, AllDefensivUpgrade2 |
| Tiger Shark | Авиация | 72 | — | 40 | 8 | 10 | 5 | TwinLinkedIonCannonStandard (R3, 3×, 4, AP4); TwinLinkedIonCannonOvercharged (R3, 1×, 6, AP4); TwinLinkedMissilePod (R2, 2×, 4, AP2) | StrafingRun, NetworkedMarkerlight, SupportSystems |

_Без цены (штабы, укрепления, призывы, варианты): Headquarters (Транспорт), Штаб Тау'широ (Транспорт)._

_† — нет прямого производства в зданиях (призыв, вариант, квест или саммон)._

**Идентичность.** Самая большая и самая «технологичная» фракция: дроны поддержки, маркерлайты, бронекостюмы, скиммеры. `SupportingFire` (огневая поддержка), `NanitesInRange` (регенерация рядом с нанитами), системы поддержки.

**Сильно.** 50 юнитов и огромная гибкость: можно собрать почти любую армию. Дешёвые дроны за 24 дают щиты, маркеры, ремонт, анти-воздух. Бронекостюмы: Призрак-Киль 58 «сырой» атаки за 48, Риптайд 34 HP, «Нагон» 42. Максимальная дальность и анти-техника (`ArmourHunter` +75% урона технике). Аддон `Heroes of Legend` добавляет ещё 10 отрядов, включая титана «Крайфиш» 56 HP за 72.

**Слабо.** Самый низкий средний HP отряда (19.1): дроны по 4–6 HP, Фиресайт 6 за 42, Стелс-костюм 9 за 42. Почти нет ближнего боя. Очень много юнитов, что усложняет выбор и балансировку. Авиация хрупкая (Орка 15 за 42).

**PvP.** Классическая «стрелковая» фракция: если держит дистанцию и прикрытие дронами, разбирает всё. Если враг врывается (Орки, Демоны, Космодесант Хаоса), у Тау нет ответа в ближнем бою. Матч против быстрых милишных фракций — самый поляризованный в игре.

## 4.11 Космодесант Хаоса (Chaos Space Marines)

_Подразделений: 35 в базе, 33 с ценой, 28 производятся в зданиях. Средняя цена: 44.4. Роли: Пехота 10, Техника/монстр 7, Прочее 6, Герой 4, Транспорт 2, Колонизатор 1, Поддержка 1, Укрепление 1, Авиация 1. Средняя броня: 6.7; средний HP отряда: 26.6._

| Юнит | Архетип | Цена | Мод. | HP отр. | Броня | Мораль | Движ. | Вооружение | Ключевые черты |
|---|---|---:|---:|---:|---:|---:|---:|---|---|
| Культисты Хаоса | Колонизатор | 24 | 10 | 20 | 2 | 4 | 3 | Autopistol (R1, 1×, 1); CloseCombatWeapon (ББ) | CulstistUpgrade, ChampionOfChaos, LeaderInRange |
| Носорог Хаоса | Транспорт | 30 | 1 | 20 | 6 | 10 | 4 | CombiBolter (R2, 1×, 1.5, AP1); HavocLauncher (R3, 2×, 1.5, AP1) | VehicleUpgrade, SoulBlaze |
| Возвышенный чумной зомби | Прочее | 30 | 7 | 24.5 | 0 | 6 | 4 | CloseCombatWeapon (ББ) | CulstistUpgrade, ChampionOfChaos, UnendingHorde |
| Космодесантники Хаоса | Пехота | 36 | 5 | 15 | 8 | 8 | 3 | Boltgun (R2, 2×, 1.5, AP1); FragGrenade (R1, 1.5); KrakGrenade (R1, 2.5, AP5) | InfantryUpgrade, ChampionOfChaos, LeaderOfChaos |
| Dark Disciple | Поддержка | 36 | 7 | 14 | 4 | 6 | 3 | CloseCombatWeapon (ББ); DarkSorcery (R2, 1×, 2, AP2) | CulstistUpgrade, MarkOfTzeentch, DarkDisciple |
| Берсерки Кхорна | Пехота | 36 | 5 | 20 | 9 | 8 | 3 | BerzerkerChainsword (ББ, AP3); BerzerkerBoltPistol (R1, 1×, 2, AP1); FragGrenade (R1, 1.5) | InfantryUpgrade, BloodForTheBloodGod, ChampionOfChaos |
| Noctilith Crown † | Укрепление | 36 | — | 24 | 8 | 8 | 0 | LashingWarpEnergies (R2, 3×, 4, AP4) | — |
| Chaos Biker | Техника/монстр | 42 | 3 | 20 | 8 | 10 | 5 | Flamer (R1, 1×, 1.5, AP1); CombiBolter (R2, 1×, 1.5, AP1); FragGrenade (R1, 1.5) | ChampionOfChaos, GiftOfMutation, VeteransOfTheLongWar |
| Лорд Хаоса | Герой | 42 | — | 18 | 8 | 12 | 3 | ThunderHammer (ББ, AP6); PlasmaPistol (R1, 1×, 4, AP6); FragGrenade (R1, 1.5) | InfantryUpgrade, ChampionOfChaos, LeaderOfChaos |
| Отродье Хаоса | Пехота | 42 | 3 | 24 | 0 | 12 | 4 | DaemonClaws (ББ, 1×, AP3) | CulstistUpgrade, MutatedBeyondReason, VeteransOfTheLongWar |
| Havoc | Пехота | 42 | 3 | 12 | 8 | 8 | 3 | Autocannon (R3, 2×, 4, AP2); FragGrenade (R1, 1.5); KrakGrenade (R1, 2.5, AP5) | InfantryUpgrade, ChampionOfChaos, LeaderOfChaos |
| Helbrute | Техника/монстр | 42 | — | 30 | 7 | 10 | 3 | PowerScourge (ББ, 4×, 3, AP6); ReaperAutocannon (R2, 4, AP2) | VehicleUpgrade, Crazed, Flail |
| Магистр Одержимости | Герой | 42 | — | 18 | 8 | 12 | 3 | MasterOfPossessionForceStave (ББ, AP2); FragGrenade (R1, 1.5); KrakGrenade (R1, 2.5, AP5) | CulstistUpgrade, ChampionOfChaos, LeaderOfChaos |
| Noise Marine | Пехота | 42 | 5 | 20 | 9 | 10 | 3 | SonicBlaster (R2, 2×, 2, AP9); FragGrenade (R1, 1.5); KrakGrenade (R1, 2.5, AP5) | InfantryUpgrade, LeaderOfChaos, ChampionOfChaos |
| Чумные десантники | Пехота | 42 | 3 | 21 | 8 | 8 | 4 | PlagueSpewer (R1, 1×, 2); BlightGrenade (R2, 1×, 2, AP6) | InfantryUpgrade, ChampionOfChaos, MarkOfNurgle |
| Рубриканты | Пехота | 42 | 5 | 18 | 8 | 8 | 3 | InfernoBoltgun (R2, 1×, 1.3, AP3); FragGrenade (R1, 1.5); KrakGrenade (R1, 2.5, AP5) | AuraOfDarkGlory, ChampionOfChaos, LeaderOfChaos |
| Гибельный ползун | Техника/монстр | 42 | — | 24 | 4 | 10 | 3 | ExcruciatorCannon (R2, 6×, 1, AP3); SoulflayerTendrils (ББ, AP5) | VehicleUpgrade |
| Варп-кузнец | Герой | 42 | — | 18 | 10 | 12 | 3 | PowerAxe (ББ, AP6); BoltPistol (R1, 1×, 1.5, AP1); Meltagun (R2, 1×, 6, AP8) | VehicleUpgrade, ChampionOfChaos, LeaderOfChaos |
| Chaos Terminator | Пехота | 48 | 5 | 20 | 10 | 10 | 3 | Boltgun (R2, 2×, 1.5, AP1); CombiPlasma (R2, 1.5×, 4, AP6); PowerSword (ББ, AP4) | ChampionOfChaos, LeaderOfChaos, GiftOfMutation |
| Daemon Prince | Герой | 48 | — | 25 | 8 | 12 | 3 | CloseCombatWeapon (ББ); SensoryOverload (R2, 5×, 1); BreathOfChaos (R1, 2×, 0.5, AP6) | ChampionOfChaos, LeaderOfChaos |
| Стальной дьявол | Техника/монстр | 48 | — | 32 | 5 | 10 | 3 | HadesAutocannon (R2, 4×, 6, AP2) | — |
| Бойцовый дьявол | Техника/монстр | 48 | — | 36 | 5 | 10 | 4 | PowerFist (ББ, AP6); MagmaCutter (R2, 1×, 6, AP8) | SiegeCrawler |
| Мутанты | Прочее | 48 | 4 | 40 | 7 | 10 | 3 | CloseCombatWeapon (ББ) | ChampionOfChaos, GiftOfMutation, VeteransOfTheLongWar |
| Отродья Кхорна † | Прочее | 48 | 4 | 20 | 5 | 8 | 3 | CloseCombatWeapon (ББ) | Rending, MarkOfKhorne, VeteransOfTheLongWar |
| Отродья Нургла † | Прочее | 48 | 4 | 20 | 5 | 8 | 3 | CloseCombatWeapon (ББ) | Rending, MarkOfNurgle, VeteransOfTheLongWar |
| Отродья Слаанеш † | Прочее | 48 | 4 | 20 | 5 | 8 | 3 | CloseCombatWeapon (ББ) | Rending, MarkOfSlaanesh, VeteransOfTheLongWar |
| Отродья Тзинча † | Прочее | 48 | 4 | 20 | 5 | 8 | 3 | CloseCombatWeapon (ББ) | Rending, MarkOfTzeentch, VeteransOfTheLongWar |
| Варповые когти | Пехота | 48 | 5 | 20 | 8 | 10 | 3 | LightningClaws (ББ, AP6); FragGrenade (R1, 1.5); KrakGrenade (R1, 2.5, AP5) | ChampionOfChaos, LeaderOfChaos, GiftOfMutation |
| Defiler | Техника/монстр | 54 | — | 48 | 6 | 10 | 3 | BattleCannon (R3, 1×, 6, AP4); PowerFist (ББ, AP6); TwinLinkedLascannon (R3, 1×, 8, AP6) | — |
| Хель-драконы | Авиация | 54 | — | 20 | 8 | 10 | 6 | Baleflamer (R1, 3×, 3, AP4); MeteoricDescent (ББ, AP6) | ItWillNotDie |
| Облитераторы | Пехота | 54 | 3 | 21 | 10 | 10 | 3 | PowerFist (ББ, AP6); AssaultCannon (R3, 3×, 3, AP2); HeavyFlamer (R1, 1×, 2, AP2) | LeaderOfChaos, VeteransOfTheLongWar |
| Chaos Land Raider | Транспорт | 60 | 1 | 64 | 10 | 12 | 4 | TwinLinkedLascannon (R3, 1×, 8, AP6); TwinLinkedHeavyBolter (R2, 3×, 2, AP2); HavocLauncher (R3, 2×, 1.5, AP1) | SoulBlaze |
| Greater Brass Scorpion Of Khorne | Техника/монстр | 72 | — | 110 | 9 | 12 | 3 | ScorpionCannon (R2, 10×, 3, AP4); HellmawCannon (R1, 1×, 3, AP4); SoulburnerCannon (R2, 1×, 12, AP6) | ItWillNotDie, MultiLeggedTerror, RunesOfTheBloodGod |

_Без цены (штабы, укрепления, призывы, варианты): Headquarters (Транспорт), Темный бастион (Транспорт)._

_† — нет прямого производства в зданиях (призыв, вариант, квест или саммон)._

**Идентичность.** Агрессивный ближний бой с Метками Хаоса, Чемпионами Хаоса и Дарами Мутации. Каждая метка даёт большой бонус и большой штраф: Кхорн +25% атак и снижение урона в ближнем бою, но −3 брони; Слаанеш +1 движение и +50% урона по раненым, но −25% HP; Нургл +25% HP и регенерация, но −1 движение; Тзинч снижение урона и «Огонь душ», но +50% получаемого урона в ближнем бою.

**Сильно.** Очень высокий потолок: Берсеркеры 20 HP за 36 с бронёй 9 и похищением жизни; Шумовые десантники; Облайторы с переключаемым оружием; Большой Медный Скорпион 110 HP за 72; Лендрейдер 64. Чемпионы и мутации дают снежок.

**Слабо.** Метки наказывают: неправильная метка под матчап может стоить отряда. Броня средняя (6.7), мораль 8. Несколько юнитов без источника производства (спавны). Ростер 35, но реально строятся 28 (33 имеют цену).

**PvP.** Сильны в агрессии и разменах, особенно против хрупких фракций. Риск — случайность мутаций и цена неправильной метки. Против дальних фракций могут не дойти.

## 4.12 Демоны Хаоса (Chaos Daemons)

_Подразделений: 60 в базе, 59 с ценой, 56 производятся в зданиях. Средняя цена: 44.7. Роли: Техника/монстр 20, Герой 13, Пехота 10, Прочее 8, Укрепление 2, Транспорт 2, Авиация 2, Колонизатор 1, Поддержка 1. Средняя броня: 5.6; средний HP отряда: 31.1._

| Юнит | Архетип | Цена | Мод. | HP отр. | Броня | Мораль | Движ. | Вооружение | Ключевые черты |
|---|---|---:|---:|---:|---:|---:|---:|---|---|
| Синий ужас | Пехота | 24 | 8 | 16 | 0 | 6 | 3 | CloseCombatWeapon (ББ); CoruscatingBlueFlames (R1, 0.75×, 3.4, AP3) | Tzeentch, SoulBlaze, WarpRift |
| Синий ужас † | Пехота | 24 | 8 | 16 | 1 | 6 | 3 | CloseCombatWeapon (ББ); CoruscatingBlueFlames (R1, 0.75×, 3.4, AP3) | Tzeentch, SoulBlaze, WarpRift |
| Культисты Хаоса | Колонизатор | 24 | 10 | 20 | 2 | 4 | 3 | Autopistol (R1, 1×, 1); CloseCombatWeapon (ББ) | WarbandDiscipline, Undivided |
| Нурглинги | Пехота | 24 | 20 | 30 | 1 | 4 | 4 | CloseCombatWeapon (ББ) | Nurgle, Regeneration, WarpRift |
| Warp Rift † | Укрепление | 24 | — | 16 | 6 | 0 | 0 | — | EternityGate, WarpRiftReady |
| Носорог Хаоса | Транспорт | 30 | 1 | 20 | 6 | 10 | 4 | CombiBolter (R2, 1×, 1.5, AP1); HavocLauncher (R3, 2×, 1.5, AP1) | Undivided, ReinforcedHulls |
| Daemon Fury | Прочее | 30 | 5 | 12 | 2 | 4 | 4 | FuryClaws (ББ) | Undivided, WarpRift, WarpTravelFromNexuses |
| Exalted Poxwalker | Прочее | 30 | 7 | 24.5 | 0 | 6 | 4 | CloseCombatWeapon (ББ) | UnendingHorde, LeaderInRange, Nurgle |
| Гончие плоти | Прочее | 30 | 6 | 16 | 4 | 4 | 5 | CloseCombatWeapon (ББ) | Khorne, WarpRift, WarpTravelFromNexuses |
| Кровавый вестник | Пехота | 36 | 8 | 16 | 6 | 8 | 3 | Hellblade (ББ, AP2) | Khorne, WarpRift, WarpTravelFromNexuses |
| Chaos Space Marine | Пехота | 36 | 5 | 15 | 8 | 8 | 3 | Boltgun (R2, 2×, 1.5, AP1); FragGrenade (R1, 1.5); KrakGrenade (R1, 2.5, AP5) | LeaderOfChaos, WarbandDiscipline, Undivided |
| Демонесса | Пехота | 36 | 8 | 16 | 4 | 8 | 2 | AlluringBlade (ББ, AP2) | Slaanesh, HarbringerOfLust, WarpRift |
| Dark Disciple | Поддержка | 36 | 7 | 14 | 4 | 6 | 3 | CloseCombatWeapon (ББ); DarkSorcery (R2, 1×, 2, AP2) | Tzeentch, DarkDisciple, LeaderInRange |
| Noctilith Crown † | Укрепление | 36 | — | 24 | 8 | 8 | 0 | LashingWarpEnergies (R2, 3×, 4, AP4) | MarkedStructure, Undivided, EternityGate |
| Розовый ужас | Пехота | 36 | 4 | 8 | 3 | 8 | 3 | CloseCombatWeapon (ББ); CoruscatingPinkFlames (R2, 1.5×, 3.4, AP5) | Tzeentch, SoulBlaze, WarpRift |
| Чумоноситель | Пехота | 36 | 8 | 28 | 1 | 8 | 3 | Plaguesword (ББ, AP2) | Nurgle, Regeneration, WarpRift |
| Bloodcrusher | Техника/монстр | 42 | 3 | 30 | 8 | 10 | 3 | Hellblade (ББ, AP2); BladedHorn (ББ, AP6) | Khorne, WarpRift, WarpTravelFromNexuses |
| Повелитель крови | Герой | 42 | — | 18 | 7 | 8 | 3 | BladeOfBlood (ББ, AP6) | DaemonHeroRivalry, Khorne, WarpRift |
| Вестник перемен | Герой | 42 | — | 16 | 5 | 8 | 3 | CloseCombatWeapon (ББ); ArcaneFireball (R2, 4×, 3, AP1); BoltOfTzeentch (R3, 1×, 6, AP8) | DaemonHeroRivalry, Tzeentch, SoulBlaze |
| Chaos Biker | Техника/монстр | 42 | 3 | 20 | 8 | 10 | 5 | Flamer (R1, 1×, 1.5, AP1); CombiBolter (R2, 1×, 1.5, AP1); FragGrenade (R1, 1.5) | Undivided, ReinforcedHulls |
| Лорд Хаоса | Герой | 42 | — | 18 | 8 | 12 | 3 | ThunderHammer (ББ, AP6); PlasmaPistol (R1, 1×, 4, AP6); FragGrenade (R1, 1.5) | WarbandDiscipline, UnholyHalo, Undivided |
| Havoc | Пехота | 42 | 3 | 12 | 8 | 8 | 3 | Autocannon (R3, 2×, 4, AP2); FragGrenade (R1, 1.5); KrakGrenade (R1, 2.5, AP5) | WarbandDiscipline, Undivided |
| Адская пленительница | Герой | 42 | — | 12 | 5 | 8 | 3 | ScreamingMelody (R2, 4×, 2, AP2) | DaemonHeroRivalry, Slaanesh, HarbringerOfLust |
| Master Of Possession | Герой | 42 | — | 18 | 8 | 12 | 3 | MasterOfPossessionForceStave (ББ, AP2) | DaemonicResilience, Undivided, MeleeHero |
| Seeker | Техника/монстр | 42 | 5 | 33.3 | 5 | 10 | 3 | AlluringBlade (ББ, AP2); LashingTounge (ББ) | Slaanesh, HarbringerOfLust, WarpRift |
| Черепная пушка Кхорна | Техника/монстр | 42 | — | 24 | 6 | 8 | 3 | BitingMaw (ББ, AP6); Skullcannon (R4, 1.6×, 8, AP4) | Khorne, WarpRift, WarpTravelFromNexuses |
| Черепная пушка Нургла | Техника/монстр | 42 | — | 24 | 5 | 8 | 3 | BitingMaw (ББ, AP6); Plaguebombardment (R4, 2×, 2, AP4) | Nurgle, WarpRift, WarpTravelFromNexuses |
| Черепная пушка Слаанеш | Техника/монстр | 42 | — | 24 | 6 | 8 | 3 | BitingMaw (ББ, AP6); Warpbarrage (R2, 6×, 2, AP4) | Slaanesh, WarpRift, WarpTravelFromNexuses |
| Черепная пушка Тзинча | Техника/монстр | 42 | — | 24 | 6 | 8 | 3 | BitingMaw (ББ, AP6); Lightningcannon (R3, 2×, 8, AP4) | Tzeentch, WarpRift, WarpTravelFromNexuses |
| Вестница Слаанеш | Герой | 42 | — | 24 | 5 | 8 | 4 | AlluringAxe (ББ, AP2) | DaemonHeroRivalry, Slaanesh, HarbringerOfLust |
| Сопливый желчедуд | Герой | 42 | — | 16 | 3 | 8 | 3 | Marotter (ББ, AP4); VileLaugh (R1, 1×, 1) | DaemonHeroRivalry, Nurgle, Regeneration |
| Warpsmith | Герой | 42 | — | 18 | 10 | 12 | 3 | PowerAxe (ББ, AP6); BoltPistol (R1, 1×, 1.5, AP1); Meltagun (R2, 1×, 6, AP8) | Undivided, WarbandDiscipline, LeaderOfChaos |
| Beast Of Nurgle | Техника/монстр | 48 | — | 36 | 2 | 10 | 3 | CloseCombatWeapon (ББ); VileVomit (R1, 1×, 2, AP1); VileVomit (R1, 1×, 2, AP1) | GrotesqueRegeneration, Nurgle, Regeneration |
| Flamer | Техника/монстр | 48 | 3 | 12 | 6 | 10 | 3 | FlickeringFlames (R1, 2×, 3, AP2) | Tzeentch, SoulBlaze, WarpRift |
| Hate Angel | Пехота | 48 | 2 | 24 | 6 | 10 | 3 | EcstaticScythe (ББ, AP4); HateAngelPlasmaCannon (R1, 1.5×, 2, AP6) | Slaanesh, HarbringerOfLust, WarpRift |
| Plague Drone | Авиация | 48 | 3 | 36 | 2 | 10 | 3 | Plaguesword (ББ, AP2); CloseCombatWeapon (ББ); DeathsHead (R1, 2, AP1) | Nurgle, Regeneration, WarpRift |
| Screamer | Авиация | 48 | 5 | 10 | 5 | 10 | 4 | SkyBite (ББ, 1, AP4) | Tzeentch, SoulBlaze, WarpRift |
| War Dog Stalker | Техника/монстр | 48 | — | 48 | 8 | 10 | 3 | DaemonbreathSpear (R2, 1×, 8, AP8); ReaperChaintalon (ББ, AP6); HeavyStubber (R2, 3×, 1.5) | PackHunt, ReinforcedHulls, Undivided |
| Кровавый жаждущий | Герой | 54 | — | 30 | 7 | 12 | 3 | AxeOfKhorne (ББ, AP4); HellfireBreath (R1, 1×, 2, AP2); AxeThrow (R2, 1×) | DaemonicRivalry, GreaterDaemon, ContemptForSorcery |
| Burning Chariot | Техника/монстр | 54 | 2 | 28 | 8 | 10 | 4 | ScreamerBite (ББ, 1, AP4); FireOfTzeentchBlue (R2, 1×, 8, AP8); FireOfTzeentchPink (R1, 1×, 2, AP2) | Tzeentch, WarpRift, WarpTravelFromNexuses |
| Великий нечистый | Герой | 54 | — | 59 | 2 | 12 | 3 | Bilesword (ББ); PutridVomit (R1, 1×, 2, AP1) | DaemonicRivalry, GreaterDaemon, Nurgle |
| Хранитель тайн | Герой | 54 | — | 40 | 3 | 12 | 2 | WitstealerSword (ББ); SnappingClaws (ББ); Phantasmagoria (R1, 2×, 1, AP2) | DaemonicRivalry, GreaterDaemon, Slaanesh |
| Владыка перемен | Герой | 54 | — | 20 | 3 | 12 | 4 | StaffOfTzeentch (ББ); BoltOfChange (R3, 2×, 10, AP8); EyeOfTzeentch (R2, 3×, 4, AP4) | DaemonicRivalry, GreaterDaemon, Tzeentch |
| Отродья | Прочее | 54 | 4 | 36 | 7 | 8 | 3 | CloseCombatWeapon (ББ); CoruscatingBlueFlames (R1, 0.75×, 3.4, AP3) | Tzeentch, SoulBlaze, WarpRift |
| Чумной мортирный ползун | Техника/монстр | 54 | 1 | 56 | 8 | 12 | 4 | PlagueburstMortar (R3, 2×, 4, AP5); PlagueburstEntropyCannon (R3, 1×, 5, AP7); PlagueburstEntropyCannon (R3, 1×, 5, AP7) | Nurgle, Regeneration, WarpRift |
| Секхетар | Техника/монстр | 54 | — | 36 | 7 | 12 | 3 | SekhetarHellfyre (R5, 5×, 5, AP4); SekhetarWarpflamer (R2, 1×, 3, AP2); SekhetarPyreflux (R3, 1×, 6, AP8) | Tzeentch, SoulBlaze, SekhetarVeil |
| Slaanesh Fiend | Техника/монстр | 54 | 2 | 53.3 | 6 | 10 | 2 | SlaaneshFiendClaws (ББ, AP7) | Slaanesh, HarbringerOfLust, WarpRift |
| Молотитель душ Кхорна | Техника/монстр | 54 | — | 53 | 7 | 10 | 3 | IronClaw (ББ); Warpsword (ББ, AP4); HadesAutocannon (R2, 4×, 6, AP2) | Khorne, WarpRift, WarpTravelFromNexuses |
| Молотитель душ Нургла | Техника/монстр | 54 | — | 53 | 6 | 10 | 3 | IronClaw (ББ); PhlegmBombardment (R3, 1×, 4, AP7) | Nurgle, WarpRift, WarpTravelFromNexuses |
| Молотитель душ Слаанеш | Техника/монстр | 54 | — | 53 | 7 | 10 | 3 | IronClaw (ББ); SoulGrinderBoltgun (R2, 2×, 1.5, AP1); Autocannon (R3, 2×, 4, AP2) | Slaanesh, WarpRift, WarpTravelFromNexuses |
| Молотитель душ Тзинча | Техника/монстр | 54 | — | 53 | 7 | 10 | 3 | IronClaw (ББ); Warpgaze (R3, 1×, 12, AP8); Warpfire (R1, 1×, 2, AP2) | Tzeentch, WarpRift, WarpTravelFromNexuses |
| Отродья Кхорна | Прочее | 54 | 4 | 36 | 8 | 8 | 3 | CloseCombatWeapon (ББ) | Khorne, WarpRift, WarpTravelFromNexuses |
| Отродья Нургла | Прочее | 54 | 4 | 36 | 7 | 8 | 3 | SpawnPoisonedCloseCombatWeapon (ББ) | Regeneration, Nurgle, WarpRift |
| Отродья Слаанеш | Прочее | 54 | 4 | 36 | 7 | 8 | 3 | CloseCombatWeapon (ББ) | Slaanesh, WarpRift, WarpTravelFromNexuses |
| Бе'лакор | Герой | 60 | — | 24 | 6 | 12 | 3 | BladeOfShadows (ББ, AP3); BetrayingShades (R2, 1×, 2, AP2) | MantleOfShadows, Undivided, Tier3 |
| Кайтан Кхорна | Техника/монстр | 60 | — | 54 | 8 | 12 | 4 | KytanCleaver (ББ, AP6); KytanGatling (R2, 8×, 3, AP3) | KhorneKytanBloodlust, Khorne, ContemptForSorcery |
| Land Raider | Транспорт | 60 | — | 64 | 10 | 12 | 4 | TwinLinkedLascannon (R3, 1×, 8, AP6); TwinLinkedHeavyBolter (R2, 3×, 2, AP2) | ReinforcedHulls, Undivided |
| Lord Of Skulls | Прочее | 72 | 1 | 120 | 9 | 12 | 3 | GreaterCleaverOfKhorne (ББ, AP14); GorestormCannon (R1, 1×, 2, AP2); HadesGatlingCannon (R2, 12×, 2, AP4) | ItWillNotDie, Rage, Khorne |
| Квестор | Техника/монстр | 72 | 1 | 106.7 | 9 | 12 | 2 | InfernoBolter (R2, 6×, 3, AP2); DoomSiren (R3, 4×, 1.5, AP2); TormentorCannon (R3, 2×, 4, AP6) | MarkOfSlaanesh, GlamourOfSlaanesh |

_Без цены (штабы, укрепления, призывы, варианты): Headquarters (Транспорт)._

_† — нет прямого производства в зданиях (призыв, вариант, квест или саммон)._

**Идентичность.** Отдельная фракция (слой D), собранная из четырёх марок (Кхорн/Нургл/Слаанеш/Тзинч + Undivided) и гибридная с Космодесантом Хаоса. Уникальная механика: `WarpRift` / `WarpTravelFromNexuses` / `WarpTravelFromRifts` (телепорт через разломы), `DaemonicResilience`, соперничество героев (`DaemonHeroRivalry`, `DaemonicRivalry`) и дополнительное энергосодержание при нескольких героях/Великих Демонах рядом (не мультипликатор ×5/×10/×15: в XML это аддитивные `energyUpkeep add` +24/+30 в радиусе 100).

**Сильно.** Самая гибкая фракция: 60 юнитов, 13 героев, полный набор пехоты, техники, монстров и чудовищ. Дешёвые рои (Нурглинги 30 HP за 24, Синие Ужасы 16 за 24), мощные Великие Демоны, техника Космодесанта Хаоса (Лендрейдер, Повелитель Черепов 120 HP за 72, Квестор 106.7 за 72). Телепорт по Варпу даёт стратегическую мобильность.

**Слабо.** Броня средняя (5.6), мораль 4–8 у многих демонов. Внутренние разрывы огромны: Великие Демоны стоят 54, но Владыка Перемен 20 HP, а Великий Нечистый 59; Повелитель Черепов 120 за 72 рядом с обычным демоном 24 за 42. Соперничество героев ограничивает смертоносные стеки, но делает одиночного героя очень дорогим. Фракция сложна для понимания новичком.

**PvP.** Сильнейший «гибрид»: может подстроиться под любой матч. Риск в том, что оптимальная сборка может быть найдена быстро (телепорт + лучшие демоны) и станет доминирующей. Обязательно нужен мониторинг цен на героев и телепорт.

## 4.13 Нейтралы (Neutral)

_Подразделений: 30 в базе, 30 с ценой, 1 производятся в зданиях. Средняя цена: 36.6. Роли: Прочее 26, Пехота 3, Укрепление 1. Средняя броня: 4.4; средний HP отряда: 20.9._

| Юнит | Архетип | Цена | Мод. | HP отр. | Броня | Мораль | Движ. | Вооружение | Ключевые черты |
|---|---|---:|---:|---:|---:|---:|---:|---|---|
| Синий ужас † | Пехота | 24 | 8 | 16 | 0 | 6 | 3 | CloseCombatWeapon (ББ); CoruscatingBlueFlames (R1, 0.75×, 3.4, AP3) | Tzeentch, SoulBlaze, BrimstoneHorrorsOnDeath |
| Колостратус Канис † | Прочее | 24 | 5 | 10 | 2 | 8 | 3 | CloseCombatWeapon (ББ) | — |
| Кибермастифф † | Прочее | 24 | 1 | 10 | 6 | 8 | 5 | CloseCombatWeapon (ББ) | — |
| Молодые Дьяволы † | Прочее | 24 | 5 | 12.5 | 2 | 4 | 3 | CloseCombatWeapon (ББ) | — |
| Владыка Крутских Гончих † | Прочее | 24 | 1 | 8 | 4 | 4 | 5 | CloseCombatWeapon (ББ) | ForestStealth |
| Дикие гончие круутов † | Прочее | 24 | 8 | 16 | 0 | 4 | 5 | CloseCombatWeapon (ББ) | NanitesInRange, ForestStalker, RuinStalker |
| Гибриды-неофиты † | Пехота | 24 | 6 | 12 | 5 | 8 | 4 | Autogun (R1, 2×, 0.75) | CultAmbush, ForestStalker, RuinStalker |
| Брюхоногие Циклопы † | Прочее | 30 | 4 | 20 | 5 | 8 | 3 | CloseCombatWeapon (ББ) | Rending |
| Чумоброды † | Прочее | 30 | 10 | 30 | 0 | 4 | 3 | CloseCombatWeapon (ББ) | MarkOfNurgle, CurseOfTheWalkingPox, UnendingHorde |
| Молодняк прометида † | Прочее | 30 | 8 | 8 | 7 | 12 | 4 | CloseCombatWeapon (ББ) | EntropicStrike, Rampage |
| Дикие веспиды † | Прочее | 30 | 6 | 18 | 1 | 4 | 4 | NeutronBlaster (R1, 2×, 0.7, AP4) | NanitesInRange, ForestStalker, RuinStalker |
| Мятежные псайкеры † | Прочее | 32 | 4 | 8 | 1 | 6 | 3 | SkyFall (R2, 1×, 2, AP2); SeismicVoid (R3, 2×, 2, AP2) | — |
| Амбули † | Прочее | 36 | 3 | 18 | 6 | 8 | 3 | CloseCombatWeapon (ББ) | Regeneration, Rending |
| Катачанский дьявол † | Прочее | 36 | 1 | 12 | 9 | 10 | 5 | CloseCombatWeapon (ББ) | — |
| Логово Катачанского дьявола † | Укрепление | 36 | — | 24 | 6 | 0 | 0 | — | — |
| Розовый Ужас † | Пехота | 36 | 4 | 8 | 3 | 8 | 3 | CloseCombatWeapon (ББ); CoruscatingPinkFlames (R2, 1.5×, 3.4, AP5) | Tzeentch, SoulBlaze, SplitHorrors |
| Молодые Амбули † | Прочее | 36 | 10 | 15 | 2 | 6 | 3 | CloseCombatWeapon (ББ) | Regeneration |
| Психнойены † | Прочее | 36 | 5 | 15 | 0 | 6 | 4 | CloseCombatWeapon (ББ) | PsychneueinInfest |
| Королева Психнойен † | Прочее | 36 | 1 | 12 | 2 | 6 | 4 | CloseCombatWeapon (ББ) | PsychneueinInfest |
| Высокая Дриада † | Прочее | 40 | 2 | 12 | 3 | 8 | 3 | CloseCombatWeapon (ББ); SpiritLightning (R2, 1×, 9, AP2) | ForestStealth |
| Дракон † | Прочее | 42 | 1 | 18 | 8 | 8 | 4 | CloseCombatWeapon (ББ) | Rending, Rampage |
| Поработители † | Прочее | 42 | 3 | 42 | 2 | 12 | 3 | CloseCombatWeapon (ББ) | PsychicLash |
| Венера Мантрап † | Прочее | 42 | 3 | 24 | 3 | 6 | 2 | CloseCombatWeapon (ББ) | ChameleonicSkin |
| Робот Кастелян | Прочее | 42 | — | 24 | 8 | 6 | 3 | TwinLinkedHeavyPhosphorBlaster (R2, 3×, 3, AP4); IncendineCombustor (R1, 1×, 1.5, AP1); HeavyPhosphorBlasterKastelan (R2, 3×, 3, AP4) | CanticlesOfTheOmnissiah, KastelanSTC, RepulsorGrid |
| Магна Дэамонус Пирос † | Прочее | 42 | 1 | 12 | 7 | 10 | 3 | CloseCombatWeapon (ББ); HellBeam (R2, 1×, 4, AP6) | Rending, Rampage |
| Прометид † | Прочее | 42 | 1 | 30 | 9 | 6 | 3 | CloseCombatWeapon (ББ) | Rampage |
| Мутанты † | Прочее | 48 | 4 | 36 | 8 | 8 | 3 | CloseCombatWeapon (ББ) | — |
| Умбра † | Прочее | 48 | — | 25 | 7 | 10 | 2 | Shadowlimbs (ББ) | AversionToLight, Deathshriek |
| Владыка Черепов † | Прочее | 66 | 1 | 120 | 9 | 12 | 3 | GreaterCleaverOfKhorne (ББ, AP14); GorestormCannon (R1, 1×, 2, AP2); HadesGatlingCannon (R2, 12×, 2, AP4) | ItWillNotDie, Rage, MarkOfKhorne |
| Техножрец Изменник † | Прочее | 72 | — | 12 | 8 | 12 | 3 | PowerAxe (ББ, AP6); ServoArm (ББ, AP8) | RefractorField |

_† — нет прямого производства в зданиях (призыв, вариант, квест или саммон)._

Нейтралы — не игровая фракция, а контент для мира: крепости, ресурсные святилища, бродячие чудовища, артефакты-юниты (9 штук: `VaulControlDevice`, `CyberMastiff`, `Horror` и др.). Для PvP они важны косвенно: нейтральные лагеря и ресурсы определяют темп на карте, а артефакты можно призывать. В таблице видны их HP и боевые профили; специального баланса для них нет, и это нормально. Единственный риск — если нейтральный юнит выставлен как награда/призыв и оказывается сильнее, чем ожидает игрок.

---

## 5. Дополнения

### 5.1 More Items and Artifacts (слой I)

Аддон добавляет **81 предмет**; они ссылаются на 49 разных трейтов (в слое I 68 файлов трейтов). Уровни редкости и цены: `Uncommon` 80 влияния (30 предметов), `Artefact` 160 (28), `Relic` 400 (16), `Mythic` 500 (3), плюс дешёвые служебные (40) вроде Полевого набора или Снаряда (4 без редкости).

| Предмет | Редкость | Влияние | Что даёт |
|---|---|---:|---|
| AmasecB | Uncommon | 80 | Alcool |
| Ange | Uncommon | 80 | Ange |
| Arkhan | Uncommon | 80 | Arkhan |
| Bayonette | Uncommon | 80 | SaignementB |
| Book | Uncommon | 80 | Book |
| CameleolineCloak | Uncommon | 80 | Infiltrate, HitAndRun |
| ElixirB | Uncommon | 80 | Elixir |
| Engramme | Uncommon | 80 | Engramme |
| FlakstormAutolauncher | Uncommon | 80 | genericUnitAbility |
| Fumigène | Uncommon | 80 | Fumigène |
| GravHarness | Uncommon | 80 | движ.1, Skimmer |
| Infiltration | Uncommon | 80 | Infiltration |
| Kurnous | Uncommon | 80 | Kurnous |
| LunettedeLarkin | Uncommon | 80 | LunettedeLarkin |
| Munitionexplosive | Uncommon | 80 | Munitionexplosive |
| OD | Uncommon | 80 | genericUnitAbility |
| OY | Uncommon | 80 | genericUnitAbility |
| Orbe | Uncommon | 80 | necrodermisRepair |
| PsyberHawk | Uncommon | 80 | PsyberHawkInner, PsyberHawkOuter |
| SC | Uncommon | 80 | SC |
| SacraB | Uncommon | 80 | SacraB |
| SacrificeATK | Uncommon | 80 | SacrificeATK |
| SacrificeDMG | Uncommon | 80 | SacrificeDMG |
| SacrificePRES | Uncommon | 80 | SacrificePRES |
| SacrificePV | Uncommon | 80 | SacrificePV |
| Talos | Uncommon | 80 | mediPack |
| Transport | Uncommon | 80 | призыв VenomSummoned |
| Tusakh | Uncommon | 80 | Tu'Sakh |
| Vox | Uncommon | 80 | Vox |
| Wulfen | Uncommon | 80 | Wulfen |
| Arlequin | Artefact | 160 | призыв Warlock, Summon |
| AugurArray | Artefact | 160 | AugurArray |
| Baiser | Artefact | 160 | Baiser |
| BatteriedeVaul | Artefact | 160 | BatteriedeVaul |
| BiomassReservoir | Artefact | 160 | BiomassReservoir |
| Echec | Artefact | 160 | Echec |
| Endurance | Artefact | 160 | forbiddenKnowledge |
| Epaulière | Artefact | 160 | Epaulière |
| Foreusedemagma | Artefact | 160 | Foreusedemagma |
| GWB | Artefact | 160 | GWB |
| Grimoire | Artefact | 160 | призыв RubricMarine, Summon |
| Honourifica | Artefact | 160 | HonourificaSquad |
| Ignatus | Artefact | 160 | Ignatus |
| InfluEXP | Artefact | 160 | InfluEXP |
| Jumelles | Artefact | 160 | Jumelles |
| MEN | Artefact | 160 | призыв Mandrake, Summon |
| Mastiff | Artefact | 160 | призыв CyberMastiff, Summon |
| Mekarmure | Artefact | 160 | Stunned |
| Norne | Artefact | 160 | SynapseLink |
| Onagre | Artefact | 160 | Onagre |
| Orbe+ | Artefact | 160 | necrodermisRepair |
| PresentdeNurgle | Artefact | 160 | PresentdeNurgle |
| RechEXP | Artefact | 160 | RechEXP |
| Rosarius | Artefact | 160 | Rosarius |
| Servocrane | Artefact | 160 | Servocrane |
| TauSupportImplant | Artefact | 160 | TauSupportImplant |
| Tutélaire | Artefact | 160 | призыв Horror, Summon, Psyker, TutelaireDeath |
| Voile | Artefact | 160 | Voile, Voile |
| Abysse | Relic | 400 | призыв TranscendentCtan, Summon |
| AegisHarness | Relic | 400 | PsychicBlock, AegisHarness |
| Contrôle | Relic | 400 | мораль, Enslaved |
| DigitalMantle | Relic | 400 | HitAndRun |
| Etoile | Relic | 400 | EtoileSquad |
| Faux | Relic | 400 | Faux |
| Hache | Relic | 400 | Hache |
| Larme | Relic | 400 | Larme |
| MiniatureForceField | Relic | 400 | MiniatureForceField |
| Multitool | Relic | 400 | HP+24 |
| Oeil | Relic | 400 | crucibleOfMalediction |
| Plastron | Relic | 400 | Plastron |
| Splitter | Relic | 400 | Splitter |
| Tableau | Relic | 400 | Tableau |
| Transpositium | Relic | 400 | daJump |
| Uldanorethi | Relic | 400 | Uldanorethi |
| EverburningBronzes | Mythic | 500 | EverburningBronzesPassive |
| SphereOfImmortality | Mythic | 500 | necrodermisRepair |
| Technomitre | Mythic | 500 | Technomitre |
| Edit | — | 40 | EditB |
| FieldKit | — | 40 | genericUnitAbility |
| FoodFungus | — | 40 | genericUnitAbility |
| Sceau | — | 40 | Sceau |

Что важно из этой таблицы:

- **Предметы призывают юнитов.** `Abysse` (Relic, 400) призывает Трансцендентного К’тана, `Grimoire` (Artefact, 160) — Рубрического десантника, `MEN` (160) — Мандрагору, `Mastiff` (160) — Кибер-мастифа, `Transport` (80) — копию Венома, `Tutélaire` (160) — Ужаса, `Arlequin` (160) — Колдуна. Призыв К’тан за 400 влияния — самый сильный эффект в моде: это боевой герой/монстр с сильными способностями и без затрат производства.
- **Есть контроль разума.** `Contrôle` (Relic, 400) накладывает `Enslaved` на цель с положительной моралью. Это потенциал полностью забрать вражеский отряд.
- **Есть лекари и бафферы.** `Multitool` (Relic) лечит 24 HP; `Orbe`/`Orbe+` дают ремонт; множество предметов дают трейты снижения урона, дальности, движения.
- **Цена в влиянии, а не в производстве.** Это значит, что предметы конкурируют за влияние с героями, зданиями и исследованиями. Фракции с сильной экономикой влияния (Друкхари через `SoulHunger`, Орки через `MightMakesRight`, Демоны) получат их быстрее.

**Риск:** предметы усиливают именно героев, которые и так получили +100–200% HP. Комбинация «герой 18–28 HP + 6 слотов + реликвии» может стать непобедимой в PvP. Рекомендую лимитировать число высоких редкостей на героя или на армию и протестировать `Abysse`/`Contrôle` в живых матчах.

### 5.2 Heroes of Legend (слой S, только Тау)

Аддон добавляет Тау 10 подразделений (все — из слоя S), производимых через расширения зданий, плюс патч на дрон-ускоритель импульсного оружия:

| Юнит | Архетип | Цена | Мод. | HP отр. | Броня | Мораль | Движ. | Вооружение |
|---|---|---:|---:|---:|---:|---:|---:|---|
| Гуэ'веса'ла | Пехота | 24 | 8 | 16 | 5 | 6 | 3 | PulseRifle (R2, 2×, 2, AP1); PhotonGrenade (R1, 2, AP1); EMPGrenade (R1, 0.75) |
| Guevesaui+ | Пехота | 24 | 5 | 18 | 5 | 6 | 3 | PulseCarbine+ (R1, 2×, 2, AP3); PhotonGrenade (R1, 2, AP1); EMPGrenade (R1, 0.75) |
| Снайперские дроны MV71 | Пехота | 24 | 3 | 6 | 6 | 6 | 3 | LongshotPulseRifle+ (R3, 1×, 3) |
| Guevesaui Medic+ | Поддержка | 30 | 5 | 18 | 5 | 6 | 4 | PulsePistol+ (R1, 1×, 2, AP1); PhotonGrenade (R1, 2, AP1); EMPGrenade (R1, 0.75) |
| Bike+ | Техника/монстр | 36 | 3 | 9 | 6 | 8 | 5 | FusionBlaster (R2, 1×, 6, AP8); TwinLinkedPulseCarbine (R1, 2×, 2, AP1) |
| Tetra+ | Техника/монстр | 36 | — | 16 | 6 | 10 | 6 | PulseRifle (R2, 2×, 2, AP1) |
| Firesight+ | Пехота | 42 | — | 6 | 6 | 8 | 3 | PulsePistol+ (R1, 1×, 2, AP1); PhotonGrenade (R1, 2, AP1); EMPGrenade (R1, 0.75) |
| XV882+ | Пехота | 48 | 3 | 24 | 10 | 10 | 3 | TwinLinkedHeavyRailRifle+ (R4, 1×, 5, AP8); SmartMissileSystem+ (R1, 4×, 2, AP1) |
| Hazard Pulse+ | Пехота | 54 | 2 | 24 | 9 | 12 | 3 | PulseSubmunitionsRifleIEM+ (R2, 2×, 1.5); PulseSubmunitionsRifleIon+ (R2, 1×, 4, AP2); PhasedIonGun+ (R2, 2×, 5, AP4) |
| Crayfish+ | Техника/монстр | 72 | — | 56 | 11 | 10 | 3 | RailDestroyer+ (R4, 1×, 12, AP8); MissilePod+ (R2, 2×, 4, AP2) |

Комментарий: это в основном вспомогательные отряды (Гуэ’веса, дроны, байки), а не «герои» в смысле лидеров. Самое заметное: `Crayfish+` (56 HP, броня 11, 72 цена) — фактически титан; `HazardPulse+` (24 HP за 54, 5 атак в залпе) и `XV882+` (24 HP за 48 с рельсовой пушкой 5 урона AP8). `SniperDrone+` и `Firesight+` очень хрупкие (6 HP) и дорогие (24/42) — скорее поддержка, чем бойцы.

Аддон усиливает Тау в их и без того сильной нише (дальний бой, поддержка). Опасность не в отдельном юните, а в сумме: Тау с 50 юнитами и почти любым ответом на любой матчап.

### 5.3 Chaos Demons [Factions Redux Integration] (слой D)

Это не маленький аддон, а отдельная фракция на 60 юнитов, 74 апгрейда, 188 файлов трейтов и 83 файла оружия. Её ядро:

| Юнит | Тип | Цена | Мод. | HP отр. | Броня | Мораль | Движ. |
|---|---|---:|---:|---:|---:|---:|---:|
| Синий ужас | Пехота | 24 | 8 | 16 | 0 | 6 | 3 |
| Синий ужас | Пехота | 24 | 8 | 16 | 1 | 6 | 3 |
| Культисты Хаоса | Колонизатор | 24 | 10 | 20 | 2 | 4 | 3 |
| Нурглинги | Пехота | 24 | 20 | 30 | 1 | 4 | 4 |
| Warp Rift | Укрепление | 24 | — | 16 | 6 | 0 | 0 |
| Носорог Хаоса | Транспорт | 30 | 1 | 20 | 6 | 10 | 4 |
| Daemon Fury | Прочее | 30 | 5 | 12 | 2 | 4 | 4 |
| Exalted Poxwalker | Прочее | 30 | 7 | 24.5 | 0 | 6 | 4 |
| Гончие плоти | Прочее | 30 | 6 | 16 | 4 | 4 | 5 |
| Кровавый вестник | Пехота | 36 | 8 | 16 | 6 | 8 | 3 |
| Chaos Space Marine | Пехота | 36 | 5 | 15 | 8 | 8 | 3 |
| Демонесса | Пехота | 36 | 8 | 16 | 4 | 8 | 2 |
| Dark Disciple | Поддержка | 36 | 7 | 14 | 4 | 6 | 3 |
| Noctilith Crown | Укрепление | 36 | — | 24 | 8 | 8 | 0 |
| Розовый ужас | Пехота | 36 | 4 | 8 | 3 | 8 | 3 |
| Чумоноситель | Пехота | 36 | 8 | 28 | 1 | 8 | 3 |
| Bloodcrusher | Техника/монстр | 42 | 3 | 30 | 8 | 10 | 3 |
| Повелитель крови | Герой | 42 | — | 18 | 7 | 8 | 3 |
| Вестник перемен | Герой | 42 | — | 16 | 5 | 8 | 3 |
| Chaos Biker | Техника/монстр | 42 | 3 | 20 | 8 | 10 | 5 |
| Лорд Хаоса | Герой | 42 | — | 18 | 8 | 12 | 3 |
| Havoc | Пехота | 42 | 3 | 12 | 8 | 8 | 3 |
| Адская пленительница | Герой | 42 | — | 12 | 5 | 8 | 3 |
| Master Of Possession | Герой | 42 | — | 18 | 8 | 12 | 3 |
| Seeker | Техника/монстр | 42 | 5 | 33.3 | 5 | 10 | 3 |
| Черепная пушка Кхорна | Техника/монстр | 42 | — | 24 | 6 | 8 | 3 |
| Черепная пушка Нургла | Техника/монстр | 42 | — | 24 | 5 | 8 | 3 |
| Черепная пушка Слаанеш | Техника/монстр | 42 | — | 24 | 6 | 8 | 3 |
| Черепная пушка Тзинча | Техника/монстр | 42 | — | 24 | 6 | 8 | 3 |
| Вестница Слаанеш | Герой | 42 | — | 24 | 5 | 8 | 4 |
| Сопливый желчедуд | Герой | 42 | — | 16 | 3 | 8 | 3 |
| Warpsmith | Герой | 42 | — | 18 | 10 | 12 | 3 |
| Beast Of Nurgle | Техника/монстр | 48 | — | 36 | 2 | 10 | 3 |
| Flamer | Техника/монстр | 48 | 3 | 12 | 6 | 10 | 3 |
| Hate Angel | Пехота | 48 | 2 | 24 | 6 | 10 | 3 |
| Plague Drone | Авиация | 48 | 3 | 36 | 2 | 10 | 3 |
| Screamer | Авиация | 48 | 5 | 10 | 5 | 10 | 4 |
| War Dog Stalker | Техника/монстр | 48 | — | 48 | 8 | 10 | 3 |
| Кровавый жаждущий | Герой | 54 | — | 30 | 7 | 12 | 3 |
| Burning Chariot | Техника/монстр | 54 | 2 | 28 | 8 | 10 | 4 |
| Великий нечистый | Герой | 54 | — | 59 | 2 | 12 | 3 |
| Хранитель тайн | Герой | 54 | — | 40 | 3 | 12 | 2 |
| Владыка перемен | Герой | 54 | — | 20 | 3 | 12 | 4 |
| Отродья | Прочее | 54 | 4 | 36 | 7 | 8 | 3 |
| Чумной мортирный ползун | Техника/монстр | 54 | 1 | 56 | 8 | 12 | 4 |
| Секхетар | Техника/монстр | 54 | — | 36 | 7 | 12 | 3 |
| Slaanesh Fiend | Техника/монстр | 54 | 2 | 53.3 | 6 | 10 | 2 |
| Молотитель душ Кхорна | Техника/монстр | 54 | — | 53 | 7 | 10 | 3 |
| Молотитель душ Нургла | Техника/монстр | 54 | — | 53 | 6 | 10 | 3 |
| Молотитель душ Слаанеш | Техника/монстр | 54 | — | 53 | 7 | 10 | 3 |
| Молотитель душ Тзинча | Техника/монстр | 54 | — | 53 | 7 | 10 | 3 |
| Отродья Кхорна | Прочее | 54 | 4 | 36 | 8 | 8 | 3 |
| Отродья Нургла | Прочее | 54 | 4 | 36 | 7 | 8 | 3 |
| Отродья Слаанеш | Прочее | 54 | 4 | 36 | 7 | 8 | 3 |
| Бе'лакор | Герой | 60 | — | 24 | 6 | 12 | 3 |
| Кайтан Кхорна | Техника/монстр | 60 | — | 54 | 8 | 12 | 4 |
| Land Raider | Транспорт | 60 | — | 64 | 10 | 12 | 4 |

Дизайнерски она собрана из четырёх «богов» с разными профилями:

- **Кхорн** — агрессивный мили без магии (`ContemptForSorcery`), Берсеркеры, Меченосцы Кхорна, Кровопускатели, Великие Демоны.
- **Нургл** — регенерация и живучесть (`Regeneration`), Нурглинги, Чумные Носители, Великий Нечистый 59 HP.
- **Слаанеш** — скорость и добивание раненых (`HarbringerOfLust`), Демонетки, Искатели.
- **Тзинч** — магия и `SoulBlaze`, Ужасы, Владыка Перемен.
- **Undivided** и смертные хаоситы связывают всё это.

Главные проблемы фракции: (1) огромный разброс силы внутри одной цены, (2) сложность для игрока, (3) дополнительное энергосодержание при нескольких героях/Великих Демонах рядом, которое может быть как балансным тормозом, так и «налогом на героев», и (4) телепорт по Варпу, который сильнее всего в руках опытного игрока.

---

## 6. PvP: архетипы и опасные пары

Условные архетипы по данным:

| Архетип | Фракции | Профиль |
|---|---|---|
| Рой/аттришн | Орки, Тираниды | Много дешёвых тел, регенерация, слабая броня |
| Крепость/аттришн | Некроны, Адептус Механикус | Высокий HP, регенерация, средняя цена |
| Элита/универсалы | Космодесант, Сёстры Битвы | Высокая броня, дорого, герои |
| Мобильность/стекло | Эльдары, Тау, Друкхари | Высокая скорость и урон, низкий HP |
| Агрессия/гибрид | Космодесант Хаоса, Демоны Хаоса | Ближний бой, снежок, высокая вариативность |
| Пушка/линия | Астра Милитарум, Тау | Дальний урон, артиллерия, слабый мили |

Наиболее поляризованные пары:

1. **Тау/Эльдары против Орков/Тиранидов/Демонов.** Кто первым реализует свой план, тот побеждает. Если милишный игрок дошёл до линии — стрелковая фракция рассыпается; если нет — рой сгорает под огнём.
2. **Некроны против бурстовых фракций (Космодесант, Астра Милитарум).** Аттришн против урона. Некроны выигрывают в длинном бою, бурст выигрывает в коротком.
3. **Астра Милитарум против Космодесанта Хаоса/Демонов.** У АМ есть «Деcтстрайк» и артиллерия, но у хаоситов есть быстрое давление.
4. **Друкхари против АМ/Тау.** Стекло против стекла; скорость Друкхари обычно побеждает, если есть укрытия.
5. **Сёстры Битвы против всех с Blast.** Их маленькие отряды по 4–5 моделей страдают от шаблонов.

Общие PvP-риски, не привязанные к конкретной паре:

- **Герой-доминирование.** Герои 14–28 HP + 6 предметов + уровни. Один герой может «танковать» армию.
- **Сверхдальние и одноразовые угрозы.** «Деcтстрайк» (30 урона AP12), К’тан, титаны. Они делают матчи «всё решит один юнит».
- **Авиация после нерфов.** Возможно, что летающие юниты не окупаются ни в одном матче (кроме анти-авиации), особенно у Космодесанта и Астра Милитарум.
- **Телепорт/орбитальная высадка.** Космодесант (орбитальная высадка), Демоны (Варп), Эльдары (Врата Паутины), Некроны (Врата Вечности). На картах с тылами это может ломать позиционную игру.

---

## 7. Проблемы и риски (по приоритету)

**Высокий приоритет:**

1. **Герои + предметы = потенциальный дисбаланс.** HP героев вырос в 2–3 раза; аддон предметов добавляет 81 предмет, включая призыв К’тан и контроль разума. Нужен либо лимит на редкости/героя, либо пересмотр HP героев.
2. **«Деcтстрайк»: 30 урона AP12 за 48.** Проверено по XML: 1 атака, 30 урона, AP12, R4, `fireInterval 5.0`, черты `ApocalypticBlast/Barrage/IgnoresCover/Ordnance`; в ванили было 12 урона, AP8 и дальность 12. Один юнит может удалить почти любого. Проверить частоту применения и живучесть носителя, при необходимости ограничить или поднять цену.
3. **Авиация переоценена после нерфа HP у части фракций.** Тандерхок 40 за 72, Мародёр 26 за 60, Валькирия 20 за 42, Грозовой ворон 20 за 54, Хель-дракон 20 за 54. У Орков и Некронов авиация, наоборот, усилена (Важбом 40 за 60, Ночная коса 30 за 48). Для переоценённых либо вернуть часть HP, либо снизить цену.
4. **Внутренние разрывы при одинаковой цене 54:** Владыка Перемен 20 HP, Кровавый Жаждущий 30, Хранитель Тайн 40, Великий Нечистый 59; у Тау Риптайд 34, у Орков Горканаут 60. Это прямое нарушение ожиданий игрока.
5. **Технические дубликаты и «пустые» варианты** (`CanoptekScarab1`, `BlueHorrorSummoned`, `VenomSummoned`, `Headquarters1`). Основная чистка уже проведена; остались варианты, которые нельзя удалить без замены ссылок. Могут стать утечкой баланса при любом призыве/доступе.

**Средний приоритет:**

6. **Перекос ценовой кривой** (47% юнитов в диапазоне 36–47, из них 29% всего ростера стоят ровно 42). Убирает выбор в середине игры.
7. **Стартовые ресурсы Тиранидов** (25 влияния + 100 биомассы по XML, без энергии/руды/еды) против стандартных 25/25/25/50. Проверить в игре, сбалансирован ли такой старт, а не считать его автоматически сломанным.
8. **Соперничество К’тан и героев Демонов**: дополнительное энергосодержание (+24/+30 за каждого второго/третьего в радиусе 100) может быть слишком жёстким для игрока, который хочет второго героя.
9. **`InstinctiveBehaviour` у Тиранидов (15 юнитов)**: в PvP непредсказуемое управление.
10. **Единообразие техники АМ** (Camo/Recovery/Relic/Dozer почти у всех): потеря тактической индивидуальности.

**Низкий приоритет / гигиена:**

11. Неразрешённые ключи локализации (`<string name='Units/...'/>` в имени/описании) у большого числа юнитов: около 195 записей ростера остаются без RU/EN имени и показываются как ID. Стоит проверить, какие из них реально видны игроку.
12. `None`-оружие в профилях (Вихрь, Экзорцист, Кастигатор, Валькирия и др.): проверить, что это не пустые слоты.
13. `SpawnOfKhorne/Nurgle/Slaanesh/Tzeentch` в Космодесанте Хаоса: сейчас имеют 5 HP модели / 20 HP отряда / броню 5 / мораль 8, но не производятся. Проверить, откуда они должны появляться.
14. Одинаковые имена у разных юнитов (например `Headquarters` и `Headquarters1`), что путает и игроков, и инструменты.

---

## 8. Что делать дальше: план для команды

1. **Прогнать PvP-тесты на героях и предметах.** Собрать «герой + 6 предметов» и проверить, может ли он в одиночку держать армию. Особенно `Abysse`, `Contrôle`, `Multitool`, `MiniatureForceField`.
2. **Проверить артиллерию-выбросы.** «Деcтстрайк», «Василиск», «Стомпа», «Повелитель Черепов», «К’тан-Ковчег».
3. **Решить судьбу авиации.** Либо системный бафф HP/скидка цены всем летунам, либо явное признание её «ситуативной».
4. **Выровнять Великих Демонов.** Один ориентир: HP за 54 должно быть в узком коридоре (например 40–50), а исключения либо дешевле, либо дороже.
5. **Провести ревизию оставшихся дубликатов.** Для `CanoptekScarab1`, `BlueHorrorSummoned`, `VenomSummoned` и `Headquarters1` зафиксировать источник (призыв/квест/суммон) и переименовать по схеме `*Summoned`/`*Resource`; удалённые ранее варианты больше не возвращать.
6. **Проверить стартовые ресурсы и экономику.** Тираниды (25 влияния + 100 биомассы), Космодесант/Сёстры (75 реквизиции), Некроны (50 энергии).
7. **Зафиксировать базу в валидаторе.** `gladius_validate.py` + `gladius_inspect.py diff` на текущей ревизии, чтобы отделить свои изменения от унаследованных.

---

## 9. Реестр кандидатов на исправления

Сводка для итогового разбора: каждая строка — проверяемый факт из XML плюс предлагаемое действие. Приоритет: **P1** — влияет на исход матчей или ломает ожидания игрока, **P2** — структурный перекос, **P3** — гигиена и техдолг. Столбец «Проверка»: **XML** — подтверждено данными, **гипотеза** — требует живого матча, **исправлено** — решено в `e6b3c853`.

| ID | Приоритет | Проблема | Доказательство | Рекомендация | Проверка |
|---|---|---|---|---|---|
| AV-01 | P1 | Авиация Космодесанта/АМ дорогая за HP | Тандерхок 40 @72, Грозовой ворон 20 @54, Мародёр 26 @60, Валькирия 20 @42 | Снизить цену на 6–12 или вернуть часть HP | XML |
| AV-02 | P2 | Авиация Орков/Некронов, наоборот, усилена | Важбом 40 @60 (ваниль 24), Ночная коса 30 @48, Гибельная коса 30 @60 | Не трогать без теста; проверить обратный перекос | XML |
| GD-01 | P1 | Великие Демоны за 54 различаются по HP в 3 раза | Владыка Перемен 20, Кровавый Жаждущий 30, Хранитель Тайн 40, Великий Нечистый 59 | Ввести коридор 40–50 или развести цену | XML |
| PR-01 | P1 | Разрыв HP при одинаковой цене | Цена 24: 4–40; 42: 6–40; 48: 10–48; 54: 20–60; 60: 24–120; 72: 40–192 | Разобрать каждый экстремум: часть разницы компенсируется оружием и чертами | XML |
| HE-01 | P1 | Герои + предметы | 55 героев, у всех 6 слотов и уровень 9; 81 предмет, включая призыв К’тана (`Abysse`, 400), контроль разума (`Contrôle`, 400), +24 HP (`Multitool`) | Ограничить редкости на героя/армию, протестировать `Abysse`/`Contrôle` | гипотеза |
| DS-01 | P1 | «Деcтстрайк» | 1 атака × 30 урона, AP12, R4, `fireInterval 5.0`; в ванили 12 урона, AP8, R12 | Ограничить боезапас/перезарядку или поднять цену | XML + гипотеза |
| PR-02 | P2 | Ценовая кривая | 42 — 117 юнитов (29%), 48 — 68, 36 — 66, 54 — 45; 47% в диапазоне 36–47 | Ввести осознанные ступени или гейтить зданиями/апгрейдами | XML |
| EC-01 | P2 | Старт Тиранидов | 25 влияния + 100 биомассы, без энергии/руды/еды; у большинства остальных 25 влияния / 25 энергии / 25 еды / 50 руды (у Космодесанта и Сестёр — 75 реквизиции вместо руды/еды, у Некронов — 50 энергии) | Проверить в игре; не менять до теста | XML + гипотеза |
| RI-01 | P2 | Соперничество | `CtanRivalry`/`DaemonicRivalry`: +24/+30 `energyUpkeep` за 2-го/3-го в радиусе 100, частично снижается вблизи | Оценить в матче; мультипликатора ×5/×10/×15 нет | XML |
| IB-01 | P2 | `InstinctiveBehaviour` | 15 из 32 тиранидских юнитов | Проверить управляемость в PvP | XML |
| AM-01 | P3 | Однообразие техники АМ | `CamoNetting/RecoveryGear/RelicPlating` + `DozerBlade` почти у всех; у «Рогал Дорна» нет `DozerBlade` | Дать 2–3 танкам уникальные черты | XML |
| DU-01 | P2 | `CanoptekScarab1` | Саммон Реаниматора/Паука: 3 модели, 12 HP, броня 2 | Переименовать в `CanoptekScarabSummoned`, не удалять | XML |
| DU-02 | P2 | `BlueHorrorSummoned` | Броня 1 против 0 у обычного | Выровнять броню | XML |
| DU-03 | P3 | `VenomSummoned` | Выдаётся предметом `Transport` за 80 | Решить, должен ли предмет давать полноценный Веном | XML |
| DU-04 | P3 | `Headquarters1` | 9 фракций, `secondaryHeadquarters` | Переименовать в `HeadquartersResource` | XML |
| LO-01 | P3 | Локализация | 176 юнитов без RU/EN имени | Проверить видимые игроку и добавить ключи | XML |
| WP-01 | P3 | `None`-оружие | Вихрь, Экзорцист, Кастигатор, Валькирия и др. | Проверить, что это не пустые слоты | XML |
| SP-01 | P3 | Спавны Космодесанта Хаоса | 5 HP модели / 20 HP отряда / броня 5 / мораль 8, не производятся | Определить источник появления | XML |

Разброс HP при одинаковой цене (по 404 юнитам с ценой, без Нейтралов):

| Цена | Юнитов | HP мин | HP макс | Отношение |
|---:|---:|---:|---:|---:|
| 24 | 28 | 4 | 40 | 10.0× |
| 30 | 31 | 6 | 32 | 5.3× |
| 36 | 66 | 7.5 | 50 | 6.7× |
| 42 | 117 | 6 | 40 | 6.7× |
| 48 | 68 | 10 | 48 | 4.8× |
| 54 | 45 | 20 | 60 | 3.0× |
| 60 | 22 | 24 | 120 | 5.0× |
| 72 | 11 | 40 | 192 | 4.8× |

Как пользоваться: идти по P1 сверху вниз, каждый пункт закрывать либо правкой XML, либо явной записью «оставлено осознанно» с причиной. Для P1, помеченных «гипотеза», нужен хотя бы один живой матч до правки.

### Что исправлено относительно версии `b799d2c7`

Краткая история правок, чтобы человек видел, какие претензии уже сняты, а какие остались:

- **Дубликаты.** Удалены `TacticalSpaceMarine1`, `Warrior1`, `CanoptekSpyder1`, `Wrack1`, `FireWarrior1`, `FireWarriorBreacher1`, сведён `Wyche1`, объединён нейтральный `SummonedBlueHorror`, `VenomCopy` переименован в `VenomSummoned`. Остались только `CanoptekScarab1`, `BlueHorrorSummoned`, `VenomSummoned` и `Headquarters1`.
- **Кривая цены.** Прежняя формулировка «47% стоят 36, ещё 28% — 48» смешивала диапазоны с точными ценами. Реально доминирует цена 42 (29%), затем 48 (17%), 36 (16%) и 54 (11%).
- **Авиация.** Нерф HP подтверждён для Космодесанта, АМ, Тиранидов и КСМ, но у Орков и Некронов авиация усилена; «у всех фракций» — неверно.
- **Соперничество.** Утверждение о «×5/×10/×15» не подтвердилось: в XML это аддитивное `energyUpkeep` (+24/+30) за дополнительных героев/Великих Демонов в радиусе.
- **Стартовые ресурсы Тиранидов.** Не «только 25 влияния», а 25 влияния + 100 биомассы; экономика фракции построена на биомассе.
- **Числа ростеров.** После чистки: Тау 50 (было 52), Друкхари 24 (26), Некроны 36 (38), Космодесант 35 (36), Нейтралы 30 (31); всего 465 юнитов, из них 404 с ценой без Нейтралов.
- **Спавны Космодесанта Хаоса.** Уже не с нулевыми статами: 5 HP модели, 20 HP отряда, броня 5, мораль 8; по-прежнему не производятся.
- **Мелкие правки имён.** «Догматик» заменён на «Диалогус», «Сикарийские Ловцы» — на `Sicarian Ruststalker`, «Стормсёрдж» — на «Нагон».

---

## 10. Приложение: ограничения и где искать

- **Это статический анализ XML**, а не результат матчей. В живом бою точность, спас-броски, способности, доктрины и наложения могут существенно менять итог.
- **Таблицы отражают базовые безусловные модификаторы.** Апгрейды зданий (`InfantryOffensivUpgrade` и т.п.), доктрины, метки и предметы описаны в тексте, но не приплюсованы к числам.
- **Источники:** `Data/World/Units`, `Weapons`, `Traits`, `Upgrades`, `Buildings`, `Factions` во всех слоях; локализация в `Core/Languages/{English,Russian}`.
- **Повторная проверка:** скрипты разбора и сгенерированные промежуточные данные лежат во временной рабочей папке `D:\Temp\opencode\gladius-design-analysis-u8` (не в репозитории). Для повторного прогона: `python parse_units.py`, `python enrich.py`, `python build_doc.py`.
- **Версия игры:** Gladius 1.19 (по `Documentation/README.md`).
