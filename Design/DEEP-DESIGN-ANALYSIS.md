# DEEP DESIGN ANALYSIS — Faction Reworks All-In-One + Chaos Daemons Rework

**Статус:** рабочая аналитическая записка для гейм-дизайна и тестовых игр.
**Дата:** 12.12.2026.
**Объект анализа:**
- `Faction Reworks All-In-One Fixed + Eradication Integrated` (далее **AIO**) — 11 играбельных фракций;
- `Chaos Demons Faction Rework [FRAIO Integration]` (далее **CDR**) — отдельная фракция Chaos Daemons, зависящая от AIO.

**Что это за документ.** Это не патчноут и не предложение правок. Это карта текущего состояния модов: что реально записано в XML, как это должно играться, где возникают сильные и слабые места, какие комбинации выглядят намеренными, а какие — случайными или требующими проверки. Файлы модов не изменялись; создан только данный документ.

**Главные выводы (кратко).**
1. **[XML]** AIO резко усилил широкую экспансию: Штаб даёт +17 лояльности вместо +6, а продвинутые здания часто открывают элиту без отдельного апгрейда.
2. **[XML/ИНТЕРПРЕТАЦИЯ]** Главные кандидаты в «слишком сильные» по сырым статам/цене: Terminators (SM), Meganobz (Orks), Crisis/Broadside/R'Varna (Tau), Carnifex/Tyrannofex (Tyranids), Immortal/Skorpekh (Necrons), Paragon Warsuits (SoB).
3. **[XML]** У Chaos Daemons есть три нерешённых системных риска: универсальные баффы территории, пустые traits ривалри и аура Lord of Change radius5 с постоянным +50% melee DR.
4. **[ИНТЕРПРЕТАЦИЯ]** Многие фракции стали «кнопочными» (Eldar, Tau, SoB, AdMech, Daemons); человек получает преимущество над ИИ за счёт активных способностей.
5. **[XML]** Есть мёртвый/недостижимый контент и дубликаты (`*1`, отключённые здания, `Wyche1`), а у CSM-юнитов в CDR нет локализации.
6. **[ТЕСТ]** P0-проверки: территории/ривалри/аура LoC, сложение invuln, Tau support slots, SoB Divine Shielding, CSM marks/icons, AdMech Power Surge/Canticles, Ork Waaagh, Necron repair.

**Содержание.**
0. Как читать документ и уровень доверия
1. Общие правила (экономика, бой, лояльность, тиры)
2. Сводная карта фракций
3. Сквозные выводы
4–15. Фракции: Space Marines, Astra Militarum, Adeptus Mechanicus, Chaos Space Marines, Drukhari, Eldar, Necrons, Orks, Sisters of Battle, Tau, Tyranids, Chaos Daemons
16. Сквозной баланс: сильное, слабое, сломанное
17. Неподтверждённое и требующее тестов
18. Метод, формулы, ограничения
19. Итоговое резюме для тестовой группы

---

## 0. Как читать документ и уровень доверия

В тексте используются метки:

- **[XML]** — факт прочитан в текущих XML AIO/CDR (или в ванильном файле, который эти моды не переопределяют). Это конфигурация, а не обязательно фактическое поведение движка.
- **[РАСЧЁТ]** — вывод из чисел XML по формулам, описанным в игре/локализации. Приблизительно, без учёта всех способностей.
- **[ИНТЕРПРЕТАЦИЯ]** — дизайнерская оценка: роль, сила, риск, «токсичность» механики.
- **[ТЕСТ]** — требует запуска игры: движковые правила, приоритеты, скрытые взаимодействия, поведение ИИ.

**Важное ограничение.** XML показывает, *что настроено*, но не показывает, *как это фактически работает* в бою. Например, стекинг снижения урона, порядок применения модификаторов, работа `addTrait` без длительности, поведение ИИ с территорией и способностями — всё это требует тестов. В разделе 17 собраны конкретные проверки.

**Источники.**
- `Faction Reworks All-In-One Fixed + Eradication Integrated/Data/World/**` — юниты, здания, апгрейды, черты, оружие, фракции, города.
- `Chaos Demons Faction Rework [FRAIO Integration]/Data/World/**`.
- `ORIGINAL VANILLA FILES/World/**` — база для сравнения и для файлов, которые AIO не переопределяет.
- Локализация `Data/Core/Languages/English/*.xml` — описания юнитов, зданий, способностей и свойств фракций. Локализация — важный источник *замысла*, но она может отставать от XML.
- Ранее созданные заметки в пакетах (`design_review.md`, `design_document.txt`) **не использовались как доказательство**: они могут быть устаревшими. Где они расходятся с текущим XML, приоритет у XML.

---

## 1. Общие правила, без которых анализ фракций бессмысленен

### 1.1. Экономика: «производство» — это не ресурс

В XML у юнитов есть `productionCost`, `requisitionsCost`, `energyCost`, `oreCost`, `foodCost`, `influenceCost`, `biomassCost`. Это разные вещи:

- **Production (P)** — стоимость/время в очереди производства здания. Она не хранится как ресурс и не пулится между городами. В таблицах ниже она показана как `P`.
- **Requisitions / Energy / Ore / Food / Influence / Biomass** — реальные ресурсы фракции.
- **Upkeep** — содержание юнита за ход (обычно малый ресурс, часто энергия/еда/руда/влияние).

Это важно: юнит с «P48» не стоит 48 ресурсов; он занимает очередь производства. Для сравнения экономик смотреть надо на ресурсную часть и на содержание, а не на P.

### 1.2. Базовые боевые формулы (подтверждены локализацией)

| Параметр | Правило | Статус |
|---|---|---|
| Точность | 1 очко ≈ +8,3% шанса попасть | [XML] |
| Броня | 1 очко ≈ −8,3% получаемого урона, максимум 83% (10 брони). Пробитие оружия вычитает броню | [XML] |
| Мораль | <66% — Shaken: −точность, +17% получаемого урона. <33% — Broken: −точность, +33% получаемого урона. Восстанавливается, если юнит не получал урон в этот ход | [XML] |
| Уровень | Каждый уровень выше 1: +5% HP и урона, +10% морали | [XML] |
| Daemon | 33% invulnerable damage reduction (не броня, пробитием не снимается) | [XML] |
| Greater Daemon | 50% invulnerable damage reduction | [XML] |
| Hero | 50% hero damage reduction для пехотных героев (не техника/монстр/флаер) | [XML] |
| Vehicle / Monstrous Creature | При падении HP ниже порогов 75/50/25% юнит теряет 25/50/75% урона (по описанию в локализации) | [XML] |
| Flyer | Наземное ближнее оружие не бьёт; без Skyfire трудно попасть; игнорирует ZoC; не может захватывать артефакты/аутпосты | [XML] |
| Hero duplicate cost | Каждый дубликат того же героя удваивает стоимость (`duplicateTypeCost mul=1.0`) | [XML] |

**Следствие [ИНТЕРПРЕТАЦИЯ].** Юниты с высокой бронёй (8–10) и герои/демоны с invulnerable reduction сильно недооцениваются «сырым» HP. Например, 5 моделей по 4 HP с бронёй 10 — это не 20 «эффективных HP», а примерно 118 eHP против оружия без пробития. С другой стороны, оружие с пробитием 6–8 и способности, игнорирующие reduction, полностью меняют картину.

### 1.3. Лояльность и экспансия: главный глобальный сдвиг AIO

В ванильной игре Штаб даёт **+6 лояльности**, в AIO — **+17** практически у всех фракций [XML]. Механика лояльности:
- каждый положительный пункт лояльности даёт +1% ко всему производству ресурсов города;
- каждый отрицательный — −2% (до −50%);
- каждый новый город после первого снижает лояльность **во всех городах на 6**.

Это означает: при 2 городах ванильная база даёт 6−6 = 0 (нет бонуса), AIO — 17−6 = +11% к производству каждого города. При 3 городах: ваниль −6 (−12%), AIO +5 (+5%). **Широкая экспансия в AIO резко выгоднее, чем в ванили.** Это влияет на все фракции, но особенно на те, у кого много дешёвых городов/аутпостов (Orks, Tyranids, Necrons, Tau).

### 1.4. Города, здания и население

- Штаб даёт `cityRadius +1`, `populationLimit +6`, `loyalty +17`, `research +6` и по +6 основных ресурсов (у Necrons — +12 руды/+9 энергии; у Tyranids — +9 биомассы/+9 влияния; у Sisters/Space Marines — +12 реквизиций).
- Типовые ресурсные здания: стоимость `P24` + 30 профильного ресурса, содержание 1, выход +6 ресурса, 1 слот, 1 население.
- Жильё: `P30` + 40 ресурса, +6 лимита населения, 0 населения, 1 слот.
- Производственные здания: 1 население + 1 слот (базовые), 2 населения + 2 слота (продвинутые). Продвинутые дают больше производства и обычно открывают элиту.
- **AIO убрал +2 исследования у многих базовых производственных зданий** и заменил их ресурсами/влиянием. Исследование теперь сосредоточено в Штабе (+6), Research-здании (+6), некоторых геройских зданиях. Это замедляет раннюю науку, если не строить Research, но компенсируется сильным Штабом.

### 1.5. Технологические окна: асимметрия — ключевой балансный фактор

Тир юнита в таблицах ниже — это **фактический** тир: максимум из тира здания, которое его производит, и тира апгрейда, который требуется для юнита. Тир здесь — позиция технологии в дереве исследований, а не номер хода. Важно: у многих продвинутых зданий есть юниты **без дополнительного апгрейда** — они доступны сразу после постройки здания. Это создаёт резкие силовые пики.

| Фракция | Базовые здания (тир) | Продвинутые здания (тир) | Особые окна |
|---|---|---|---|
| Adeptus Mechanicus | Infantry 0, Vehicles 1 | AdvancedInfantry 5, AdvancedVehicles 6, Monastery 6 | Heroes 5 — поздние герои; Kataphron Breacher сразу на T5 |
| Astra Militarum | Infantry 0, Vehicles 1 | AdvancedVehicles2 4, AdvancedVehicles 5 | Heroes 3; AdvancedInfantry/Aircraft/Psykers/Upgrades фактически отключены |
| Chaos Space Marines | Infantry 1, Vehicles 1, Heroes 0, Cult 0 | AdvancedInfantry 5, AdvancedVehicles 5 | Rubric Marine и Daemon Prince сразу на T5 |
| Drukhari | Infantry 1, Vehicles 1, Heroes 1 | AdvancedInfantry 5, AdvancedVehicles 6 | Hellion/Archon сразу на T5 |
| Eldar | Infantry 1, Vehicles 1 | AdvancedInfantry 5, AdvancedVehicles 5 | Wraithlord/Wave Serpent сразу на T5 |
| Necrons | Infantry 1, Vehicles 1, Heroes 1 | AdvancedInfantry 5, AdvancedVehicles 5 | Immortal/Hexmark/Wraith сразу на T5 |
| Orks | Infantry 1, Vehicles 1 | Heroes 4, AdvancedVehicles 5, Colonizers 2 | Warboss/Flash Gitz сразу на T4; Deff Dread сразу на T5 |
| Sisters of Battle | Infantry 1, Vehicles 1, Heroes 1 | AdvancedInfantry 5, AdvancedVehicles 5 | Zephyrim/Castigator сразу на T5 |
| Space Marines | Infantry 1, Vehicles 1, Heroes 1, Aircraft 2 | AdvancedVehicles 5, AdvancedInfantry 7 | Terminator/Stormtalon сразу на T7; Vindicator сразу на T5 |
| Tau | Infantry 1, Vehicles 1, Heroes 1 | AdvancedInfantry 4, AdvancedVehicles 5 | Crisis Battlesuit сразу на T4; Ghostkeel сразу на T5 |
| Tyranids | Infantry 1, Heroes 1, Thropes 2 | AdvancedInfantry 4, AdvancedVehicles 5, LateGameUnits 9 | Biovore на T4; Carnifex на T5; Norn Emissary сразу на T9 |
| Chaos Daemons | Cult 0, Heroes 1, Vehicles 1 | God buildings 2, AdvancedVehicles 7 | Bloodletter/Plaguebearer и т.п. на T2; Heldrake сразу на T7 |

**Вывод [ИНТЕРПРЕТАЦИЯ].** Самые быстрые окна элиты — Tau (T4 Crisis), Tyranids (T4 Biovore/T5 Carnifex), Orks (T4 Heroes) и CSM (T5 Rubric/Daemon Prince). Space Marines получают Terminators только на T7, но их базовая эффективность и доктрины компенсируют задержку. Chaos Daemons получают доступ к богам на T2, но их экономика сложнее.

---

## 2. Сводная карта фракций

| Фракция | Старт | Ресурсная модель | Экспансия | Уникальная механика | Главная сила | Главный риск |
|---|---|---|---|---|---|---|
| Adeptus Mechanicus | 25/25/50/25, 1 Datasmith + 2 Vanguard | E/F/O/I + P | Обычная, город на тайле | Две суб-фракции (Doctrina/Canticles), Monolithic buildings, Power Surge | Экономический буст +33% производства и +66% ресурсов на тайле; сильная стрельба | Смешанная армия теряет эффективность; герои поздние; хрупкая пехота |
| Astra Militarum | 25/25/50/25, 1 Enginseer + 3 Guardsmen | E/F/O/I | Обычная | 5 глобальных команд, городские эдикты | Дешёвая масса, артиллерия, танки, командные баффы | Низкая броня пехоты, зависимость от позиции и влияния |
| Chaos Space Marines | 25/25/50/25, 1 CSM + 2 Cultists | E/F/O/I | Обычная | 4 марки, 5 икон, Boons of Chaos, культисты-жертвы | Гибкие роли через марки/иконы, сильные герои, дешёвые культисты | Случайность Boons, хрупкость марочных юнитов, дорогие герои |
| Drukhari | 25/25/50/25, 2 Kabalites | E/F/O/I | Только Webway Gates | Webway travel, боевые наркотики, Soul Hunger | Скорость, альфа-страйк, транспорт, влияние за убийства | Хрупкость, мало юнитов, зависимость от ворот |
| Eldar | 25/25/50/25, 2 Guardians | E/F/O/I | Только Webway Gates | Webway travel, Battle Focus, активные аспектные способности | Мобильность, точность, сильные аспекты и конструкты | Хрупкость, перегрузка влиянием, сложность для ИИ |
| Necrons | 50/0/50/25, 1 Spyder + 2 Warriors | E/O + I | Только Tomb-тайлы | Самопочинка, телепорт к городам/Монолитам, Reanimation | Живучесть, дешёвые апгрейды, сильная техника | Медленность, зависимость от влияния на ремонт/телепорт |
| Orks | 25/25/50/25, 1 Mek + 3 Boyz | E/F/O/I | Обычная, быстрый рост | Waaagh!/Animosity, влияние за атаки, руда за убийства, грибы | Масса, дешёвая пехота, снежный ком от боя | Низкая броня/мораль, экономика зависит от агрессии |
| Sisters of Battle | 25/0/0/25 + 75 R, 1 Hospitaller + 2 Battle Sisters | R/E/I | 1 крупный город + энклейвы | Вера/чудеса, Shield of Faith, Acts of Faith, Holy Sites | Живучесть при высокой морали, сильные баффы, дешёвая реквизиция | Хрупкость при Broken, мало городов, зависимость от морали |
| Space Marines | 25/0/0/25 + 75 R, 2 Tactical | R/E/I | Один город + крепости | Доктрины, орбитальный десант, Fortress of Redemption | Элитная пехота, доктрины, мобильность | Один город, дорогие юниты, зависимость от влияния |
| Tau | 25/25/50/25, 1 Builder Drone + 2 Fire Warriors | E/F/O/I | Обычная | Дроны, поддержка, Markerlight, обмен влияния на ресурсы | Стрельба, баффы, гибкая экономика | Хрупкость в ближнем бою, перегрузка влияния |
| Tyranids | 25 I, 1 Malanthrope + 3 Termagants | Только биомасса + I | Много малых городов | Synapse, биоадаптации, туннели, пожирание тайлов | Масса, регенерация, дешёвые тела, монстры | Очень тесная экономика, зависимость от Synapse, низкая мораль |
| Chaos Daemons | 25/25/50/25, 1 Cultist + 1 CSM + Be'lakor | E/F/O/I + B | Обычная, но с варп-территорией | Варп-территория, марки, Loci, ривалри, варп-путешествия | Баффы территории, демоническая живучесть, герои | Сложность, риск неработающих ривалри, дорогие герои, экономика 4 ресурсов |

---

## 3. Сквозные выводы до фракционных разделов

1. **[XML] Глобальный сдвиг в пользу широкой игры.** +17 лояльности у Штаба вместо +6 делает второй–третий город почти безнаказанным. Фракции с дешёвыми городами/аутпостами (Orks, Tyranids, Necrons, Tau) выигрывают больше всех.
2. **[XML] Продвинутые здания — главный силовой пик.** Многие элитные юниты не требуют отдельного апгрейда: постройка здания сразу открывает производство. Это делает «раш здания» сильнее, чем «раш апгрейда юнита».
3. **[XML] Исследование перераспределено.** Базовые производственные здания часто больше не дают +2 исследования; Research-здание и Штаб стали важнее. Это замедляет науку у фракций, которые строят много производства и мало Research.
4. **[XML] Герои стали значительно живучее.** У многих героев HP вырос в 2–3 раза по сравнению с ванилью; Hero даёт 50% снижения урона. Герои — не «стеклянные командиры», а полноценные боевые единицы.
5. **[XML] Демоны и Greater Daemons имеют встроенное invulnerable reduction.** 33% у Daemon и 50% у Greater Daemon (плюс броня, регенерация, территории). «Сырые» HP демонов сильно занижают их живучесть.
6. **[XML] У ряда фракций есть «мёртвые» или недостижимые опции.** Отключённые здания, юниты без производства, дубликаты `*1`. Это не всегда влияет на бой, но засоряет интерфейс и усложняет баланс (см. раздел 16.4).
7. **[ТЕСТ] Ключевые механики демонов выглядят недоделанными.** Территории, ривалри, аура Lord of Change, наложение снижений урона — всё это требует проверки в игре; в XML есть признаки как минимум двух несоответствий (пустые traits ривалри, универсальные баффы территории).

---


## 4. Space Marines (AIO)

### 4.1. Идентичность и заявленный дизайн

Space Marines — «элитная армия одного города». Заявленная механика: единственный город, который высаживается с орбиты; доктрины, усиливающие части армии; орбитальный десант за влияние; крепости Искупления, собирающие ресурсы с соседних особенностей. Армия — независимые сильные пехотные отряды и ролевые машины, получающие бонусы в парах.

### 4.2. Экономика и экспансия

- Старт: 25 энергии, 25 влияния, 75 реквизиций; 2 тактических отделения. Еды и руды нет — экономика на реквизициях.
- Штаб: +12 реквизиций, +6 энергии, +6 влияния, +6 исследования, +6 лимита населения, +17 лояльности, радиус города +1.
- Базовые здания: Refectory (+6 реквизиций), Generatorum (+6 энергии), Librarium (+6 исследования), Assimularum (+6 влияния), Dormitories (+6 населения), Company Chapel (+6 лояльности).
- **Один город.** `deployCity` имеет `charges="1"`. Второй город невозможен; экспансия — через `Fortress of Redemption` (20 влияния, кулдаун 10, снижается тирами города). Крепость собирает ресурсы с соседних special resource features и даёт `Gathering` (руда/исследование/влияние).
- Юниты и здания стоят в основном реквизиции; энергия — содержание и часть цены; влияние — доктрины, орбитальный десант, крепости, герои.
- `GeneseedBunker` — награда квеста, не обязательна для базовой экономики.

**Оценка [ИНТЕРПРЕТАЦИЯ].** Экономика простая и устойчивая: один ресурс для производства, энергия для содержания. Но она уязвима к потере города и к картам без ресурсных особенностей: без крепостей и аутпостов реквизиции ограничены. На картах с плотными ресурсами Fortress of Redemption может дать очень высокий доход за 20 влияния.

### 4.3. Технологические окна

| Тир | Ключевые открытия | Значение |
|---:|---|---|
| 0 | Tactical Space Marine | Ядро ранней армии |
| 1 | Scouts, Captain, Heroes building, Vehicles building | Ранний герой, разведка, транспорт |
| 2 | Apothecary, Chaplain, Razorback, Aircraft building, Land Speeder | Поддержка, транспорт, дешёвый скиммер |
| 3 | Assault Marines, Devastators, Hunter, Librarian, Thunderfire Cannon, Primaris Invader ATV | Первый серьёзный набор ролей |
| 4 | Primaris Intercessor, Aggressor, Dreadnought, Whirlwind, Construction | Усиление пехоты и техники |
| 5 | AdvancedVehicles (Forge Sanctum), Vindicator, Storm Speeder, Orbital Bombardment | Vindicator сразу; доступ к тяжёлой технике |
| 6 | Predator, Primaris Inceptor, Infantry Defensive Upgrade | Танк и доктринальная пехота |
| 7 | AdvancedInfantry (Reliquary), Terminators, Stormtalon, Redemptor, Machine Empathy | **Главный пик:** Terminators сразу |
| 8 | Land Raider, Devastator Centurions, City Tier 4 | Тяжёлый транспорт и анти-танк |
| 9 | Assault Terminators, Repulsor Executioner, Stormraven, Teleport Homer | Элитный ближний бой и авиация |
| 10 | Thunderhawk, Locator Beacon, Advanced Offensive Upgrade | Супертяжёлый транспорт |

### 4.4. Ростер и роли

| Юнит | Тир | Роль | Цена (P + ресурсы) | Содержание | Статы | Ключевое оружие/способности | Оценка |
|---|---:|---|---|---|---|---|---|
| Tactical Space Marine | 0 | Универсальная пехота | P36 + 40R | 2R | 5×HP3, A8, M8, MV3 | 2×1.5, pen1, r2; гранаты; orbital deployment | Ядро; эффективен по цене, особенно с доктриной |
| Scout | 1 | Разведка/инфильтрация | P36 + 40R | 2R | 5×HP2.6, A6, M8, MV3 | 2×1, r3; Infiltrate, MoveThroughCover, кластерные мины | Дешёвый скрин и разведка; не боец первой линии |
| Captain | 1 | Герой ближнего боя | P42 + 30R + 30E + 120I | 1.5R + 1.5E | 1×HP18, A8, M12, MV3 | Power Sword pen6; powerStrike; healingSurge; Humanity's Finest; orbitalStrike | Сильный герой-баффер; 50% Hero DR + IronHalo |
| Scout Biker | 1 | Быстрый разведчик | P36 + 40R | 2R | 3×HP5, A4, M8, MV4 | 2×1.5 r1; turboBoost, jink, scout, гранаты | Дешёвый мобильный отряд; хорош для захвата/скрина |
| Apothecary | 2 | Поддержка/лечение | P36 + 20R + 40E | 0.75R + 0.75E | 3×HP3, A8, M10, MV3 | Narthecium; orbital deployment | Лечит пехоту; хрупкий, держать позади |
| Chaplain | 2 | Герой-баффер морали | P42 + 30R + 30E + 120I | 1.5R + 1.5E | 1×HP22, A10, M12, MV3 | Rites of War, Canticles of Wrath, Fortress of Will, Oration of Restoration | Сильный саппорт; 22 HP, A10, Zealot |
| Razorback | 2 | Транспорт/огневая поддержка | P36 + 40R | 2R | 1×HP24, A7, M10, MV4 | 3×2 pen2 + 2×1.5 pen1, r2; Transport; Razortwin | Хороший транспорт для Tactical/Devastator |
| Land Speeder | 2 | Дешёвый скиммер | P36 + 20R + 20E | 1R + 1E | 1×HP16, A6, M8, MV4 | 3×2 pen2 + 3×3 pen2, r2/r3; jink | Очень дешёвый и мобильный; хорош на флангах |
| Assault Space Marine | 3 | Ближний бой/джамп-пак | P36 + 30R + 30E | 1.5R + 1.5E | 4×HP5, A8, M8, MV3 | Melee pen2; jumpPack; MeltaBomb | Быстрый удар по тылам и технике |
| Devastator Space Marine | 3 | Анти-танк | P42 + 60R | 3R | 3×HP4, A8, M8, MV3 | 1×8 pen6, r3; signum | Надёжный анти-танк; хрупкий |
| Hunter | 3 | Анти-танк/ПВО-подобный | P42 + 60R | 3R | 1×HP24, A8, M10, MV4 | 1×10 pen4, r2; HunterKiller; +1 range stationary | Хорош против техники; пара Hunter даёт точность |
| Librarian | 3 | Псайкер-герой | P42 + 30R + 30E + 120I | 1.5R + 1.5E | 1×HP18, A8, M12, MV3 | Objuration Mechanicum, Shockwave, Levitate, Telekine Dome | Контроль/защита; хрупкий, но 50% Hero DR |
| Thunderfire Cannon | 3 | Артиллерия/саппорт | P42 + 30R + 30E | 1.5R + 1.5E | 1×HP12, A8, M10, MV3 | 6×3 pen1, r3; ClearTile; blessings; bolsterDefences | Барраж и утилита; очень хрупкий |
| Primaris Invader ATV | 3 | Быстрая техника | P42 + 60R | 3R | 2×HP12, A8, M8, MV4 | 6×2 pen0 + 1×1.5 pen2, r2; turboBoost, jink | Хорош против пехоты; дешёвый |
| Primaris Intercessor | 4 | Универсальная пехота | P42 + 60R | 3R | 4×HP7, A8, M8, MV3 | 3×1.5 pen2, r2; MeltaBomb | Крепче Tactical, но дороже; хорош с доктриной |
| Helbrute | 4 | Штурмовой шагоход | P42 + 30E + 30O | 1.5E + 1.5O | 1×HP30, A7, M10, MV3 | 4 melee + pen6 ×3 + 1×4 r2; Daemonforge; Crazed | Хорош в ближнем бою; случайные баффы |
| Primaris Aggressor | 4 | Ближний бой/огнемёт | P42 + 60R | 3R | 2×HP8, A8, M8, MV3 | 1×1.5 r1 + melee pen6 ×2; CloseQuartersFirepower | Штурмовой отряд; хорош в городах/лесах |
| Dreadnought | 4 | Тяжёлый шагоход | P42 + 30R + 30E | 1.5R + 1.5E | 1×HP30, A8, M10, MV3 | 1×6 pen8 r2 + melee pen6 ×2 + 2×1.5 r2 | Универсальный; хорош с доктринами Assault/Devastator |
| Whirlwind | 4 | Артиллерия | P42 + 60R | 3R | 1×HP24, A8, M10, MV4 | 1×8 pen3, r3; cycleWeapon; SuppressiveBombardment | Барраж; пара Whirlwind даёт дальность/урон |
| Vindicator | 5 | Тяжёлый танк | P42 + 60R | 3R | 1×HP36, A8, M10, MV4 | 1×12 pen6, r2; LinebreakerBombardment; SiegeShield | Очень сильный урон по технике/строениям; доступен сразу на T5 |
| Storm Speeder Thunderstrike | 5 | Авиация/анти-танк | P42 + 30R + 30E | 1.5R + 1.5E | 1×HP18, A8, M8, MV5 | 2×6 pen6 + 1×12 pen6 + 1×4 pen2; Thunderstrike | Бафф урона союзников по цели; хорош в паре |
| Predator | 6 | Основной танк | P48 + 80R | 4R | 1×HP36, A8, M10, MV4 | 1×8 pen6 + 3×2 pen2; Killshot | Надёжный танк; пара Predator усиливает друг друга |
| Primaris Inceptor | 6 | Джамп-пехота | P48 + 40R + 40E | 2R + 2E | 2×HP10, A8, M8, MV3 | 2×4 pen4, r1; jumpPack; cycleWeapon | Глубокий удар; хорош против техники |
| Terminator | 7 | Элитная пехота | P48 + 40R + 40E | 2R + 2E | 5×HP4, A10, M10, MV3 | 2×1.5 r2 + melee pen6 ×2; TerminatorArmour; Relentless | **Очень эффективен по цене**; ядро поздней армии |
| Stormtalon Gunship | 7 | Авиация | P42 + 30R + 30E | 1.5R + 1.5E | 1×HP16, A7, M10, MV6 | 4×3 pen2 + 1×6 pen6; StrafingRun | Дешёвый самолёт; доступен сразу с Reliquary |
| Redemptor Dreadnought | 7 | Тяжёлый шагоход | P54 + 120R | 6R | 1×HP48, A8, M10, MV3 | 1×6 pen6 + melee pen6 ×2 + 6×2 + 2×1.5×2 | Много оружия; хорош с Assault Doctrine |
| Land Raider | 8 | Тяжёлый транспорт | P60 + 160R | 8R | 1×HP64, A10, M12, MV4 | 1×8 pen6 + 3×2 pen2 + 1×6 pen8; Transport; Power of the Machine Spirit | Очень крепкий; перевозит Terminators |
| Devastator Centurion | 8 | Анти-танк | P54 + 60R + 60E | 3R + 3E | 3×HP8, A10, M10, MV3 | 1×8 pen6 + 1×6 pen4, r3; Omniscope | Отличный анти-танк; SlowAndPurposeful |
| Assault Terminator | 9 | Элитный ближний бой | P54 + 60R + 60E | 3R + 3E | 5×HP4, A10, M10, MV3 | Melee pen6 ×2; StormShield; TerminatorArmour | Крепче Terminator, но дороже; хорош в ближнем бою |
| Primaris Repulsor Executioner | 9 | Тяжёлый танк-транспорт | P60 + 160R | 8R | 1×HP48, A8, M12, MV4 | 2×12 pen8 + 12×2 + 3×1.5×2 + 1×1.5; Transport | Огромный залп; дорогой |
| Stormraven Gunship | 9 | Тяжёлый транспорт-самолёт | P54 + 60R + 60E | 3R + 3E | 1×HP36, A8, M12, MV6 | 4×3 + 3×2 + 2×1 + 1×6; Transport | Доставка Terminators/Assault Terminators |
| Thunderhawk Gunship | 10 | Супертяжёлый транспорт | P84 + 160R + 160E | 8R + 8E | 1×HP40, A8, M12, MV6 | 1×8 pen6 + 4×3×1 pen2 + 1×4 pen6; SuperHeavy | HP сильно снижен (108→40); выглядит переоценённым |
| Fortress of Redemption | — | Крепость-экономика | P36 + 40I | 2I | 1×HP32, A10 | 3×2 + 1×8 + 1×6; HarvestResourceFeatures; Gathering | Ключ к экономике на ресурсных картах |
| Aquila Macro-Cannon | — | Фортификация | P66 + 240R | 12R | 1×HP96, A11 | 2×12 pen8 r5 + 3×2 r2 | Дорогая стационарная пушка; ситуативно |

### 4.5. Доктрины и комбинации

- **Tactical Doctrine**: +10% атак и +10% bypass ranged DR для Tactical/Intercessor/Scout/Hellblaster/Terminator/Razorback/Hunter/LandSpeeder/Stormraven/Stormtalon/LandRaider/Predator/Repulsor. 6 влияния, 5 ходов.
- **Assault Doctrine**: +10% ranged DR и +1 melee accuracy для Assault/ScoutBiker/ATV/Inceptor/Aggressor/LandSpeeder/StormSpeeder/Razorback/Apothecary/Dreadnought/Redemptor/AssaultTerminator/LandRaider/Stormraven/Stormtalon. 6 влияния.
- **Devastator Doctrine**: +15% ranged accuracy для Devastator/Centurion/Whirlwind/Vindicator/Thunderfire/Aggressor/LandRaider/Dreadnought/StormSpeeder/Stormraven/Stormtalon. 8 влияния.
- **Advanced**: Swift Strike (+1 MV пехоте/байкам/ATV), Stalwart Defense (+17% DR всем), Armored Fist (+3 HP/ход технике и фортификациям, +1 остальным), Last Stand (при смерти союзника — +1 accuracy, +1 armour, +10% damage nearby).
- Можно одновременно держать **одну базовую и одну продвинутую** доктрину. Это ключевая особенность: например, Tactical + Stalwart Defense делает Terminators почти неубиваемыми, а Assault + Swift Strike — очень быстрыми.
- **Орбитальный десант**: все юниты имеют `orbitalDeployment` (40 влияния, дешевле с Orbital Relay 1/2). Scouts имеют TeleportHomer, Scout Bikers — LocatorBeacon: десант рядом с ними не тратит action points. Это позволяет высаживать Terminators/Land Raider в тыл и сразу атаковать.
- **Fortress of Redemption** можно ставить на ресурсные тайлы; она собирает ресурсы с соседних features. Несколько крепостей могут стать основной экономикой на богатой карте.
- **Last Stand** (после квеста) — сильный снежный ком: смерть союзников баффает выживших. В теории может поощрять «жертвенные» отряды; требует теста на стакинг.

### 4.6. План игры

- **Ранняя игра (T0–T3):** Tactical + Scout + Captain/Chaplain. Строить Refectory/Generatorum, Research, Housing. Взять Heroes и Vehicles на T1, Aircraft на T2. Doctrine Tactical для стрельбы, Assault для Aggressors/Assault Marines. Захватывать ресурсные features.
- **Средняя игра (T4–T6):** Intercessors/Aggressors, Dreadnought, Whirlwind, Vindicator, Predator. AdvancedVehicles на T5 — силовой пик: Vindicator сразу. Использовать орбитальный десант для давления на точки. Начать ставить Fortresses на ресурсных тайлах.
- **Поздняя игра (T7–T10):** Reliquary на T7 — Terminators и Stormtalon сразу. Terminators + Land Raider + Redemptor + доктрины. T9 — Assault Terminators/Stormraven. T10 — Thunderhawk (осторожно: переоценён). Держать Stalwart Defense на ключевых боях, Last Stand для затяжных.

### 4.7. Слабые места и флаги баланса

- **[XML] Terminators выглядят самым эффективным юнитом фракции.** 5 моделей, HP4, A10, power fist, стоимость 40R+40E, содержание 2+2 — при доступе сразу на T7 без отдельного апгрейда. Assault Terminators на T9 стоят на 50% дороже и дают +1 armour/StormShield, но не настолько, чтобы оправдать задержку на 2 тира. Проверить в бою.
- **[XML] Vindicator доступен сразу на T5** (AdvancedVehicles), без апгрейда: 12 pen6 r2 за 60R. Это очень ранний тяжёлый анти-танк; сравнить с Predator (T6, 80R) и Devastator (T3, 60R).
- **[XML] Один город — риск.** Потеря города = потеря всей экономики; Fortress of Redemption не даёт population/науки. На картах с агрессивными соседями нужно держать резерв.
- **[XML] Thunderhawk Gunship** имеет 40 HP (ваниль 108) при цене 160R+160E и содержании 8+8. Выглядит как кандидат на «бесполезный/переоценённый» юнит; нужен тест.
- **[XML] `TacticalSpaceMarine1`** — непроизводимый дубликат с ценой 36P+20R+20E и содержанием 1+1. Мёртвый контент; если он где-то призывается, это дешёвый Tactical.
- **[ТЕСТ] Last Stand** — стакается ли бафф от нескольких смертей, действует ли на технику/героев, суммируется ли с доктринами.
- **[ТЕСТ] Орбитальный десант + TeleportHomer/LocatorBeacon** — можно ли высаживать несколько отрядов бесплатно по действиям в один ход; как это влияет на альфа-страйк.
- **[ТЕСТ] Fortress of Redemption** — сколько ресурсов реально собирает с features, складывается ли с city output, можно ли ставить на тайлы с outposts.

**Итоговая оценка [ИНТЕРПРЕТАЦИЯ].** Space Marines — одна из самых простых для понимания и сильных фракций в AIO: понятная экономика, мощная базовая пехота, доктрины и очень эффективные Terminators. Главные риски — «один город» и возможный перекос в сторону Terminators/Vindicator. На тестах смотреть, не превращается ли армия в «Terminator + доктрина» и не слишком ли силён ранний Vindicator.

---


## 5. Astra Militarum (AIO)

### 5.1. Идентичность и заявленный дизайн

Astra Militarum — «combined arms»: дешёвая пехота, сидящая в обороне, плюс танки, артиллерия и авиация. Заявленная механика — приказы (Commands), которые выдают герои, Штаб и некоторые юниты; армия должна выигрывать за счёт координации и позиции, а не за счёт отдельных сверхюнитов.

### 5.2. Экономика и экспансия

- Старт: 25 энергии, 25 еды, 50 руды, 25 влияния; Techpriest Enginseer + 3 Guardsmen.
- Штаб: +6 E/F/O/I, +6 исследования, +17 лояльности, +6 населения.
- Экономика использует все четыре основных ресурса; танки — руда, пехота — еда/руда, энергия — содержание и часть цены.
- Городские эдикты (пассивные апгрейды города): `AstraDefence` (T1), `AstraUtility` (T2), `AstraProd` (T3: +25% производства Infantry/Vehicles/AdvancedInfantry, +10% Construction), `AstraRes` (T6), `AstraProd2` (T8). Это сильный экономический слой, не требующий влияния.
- Продвинутые здания: `AdvancedVehicles2` на T4 (артиллерия/авиация: Basilisk, Valkyrie, Thunderbolt, Deathstrike, Marauder), `AdvancedVehicles` на T5 (Leman Russ, Rogal Dorn, Baneblade, TankCommander). `Heroes` на T3 (LordCommissar, Tempestus Scion, Wyrdvane Psyker, Field Ordnance, Attilan, Bullgryn). `AdvancedInfantry`, `Psykers`, `Aircraft`, `Upgrades` фактически отключены (см. раздел 16.4).

### 5.3. Технологические окна

| Тир | Ключевые открытия | Значение |
|---:|---|---|
| 0 | Guardsman, Infantry building | Дешёвая масса |
| 1 | Ratling, Vehicles building, TakeAim | Снайперы, транспорт, первый приказ |
| 2 | Heavy Weapons Squad, Chimera, Armoured Sentinel, Primaris Psyker, AstraUtility | Анти-танк, транспорт, герой-псайкер |
| 3 | Heroes building, LordCommissar, Tempestus Scion, Wyrdvane Psyker, Hydra, Techpriest | Командный слой и ПВО |
| 4 | AdvancedVehicles2, Basilisk, Field Ordnance Battery, DevilDog, Construction | Артиллерия и штурмовые танки |
| 5 | AdvancedVehicles, Leman Russ, Bullgryn, Attilan Rough Rider, TankCommander, Infantry upgrades | **Главный пик:** танки и элитная пехота |
| 6 | Valkyrie, Thunderbolt, AstraRes, ExpandedRanks, DutyAndHonour | Авиация, экономика, мораль |
| 7 | Deathstrike, MediPack1, CamoNetting, Void Shield | Дальняя артиллерия, выживаемость |
| 8 | Rogal Dorn, AstraProd2, Chaff Launcher | Тяжёлый танк |
| 9 | Marauder Bomber, BetterCommands, MoreSoldiers!, Advanced upgrades | Авиация, усиление приказов и пехоты |
| 10 | Baneblade, PowerfulPowerPacks | Супертяжёлый танк |

### 5.4. Ростер и роли

| Юнит | Тир | Роль | Цена (P + ресурсы) | Содержание | Статы | Ключевое оружие/способности | Оценка |
|---|---:|---|---|---|---|---|---|
| Guardsman | 0 | Дешёвая пехота | P24 + 10O + 10F | 1F | 7×HP2, A4, M6, MV3 | 2×1, r2; окопы; медипак; grenade launchers | Очень дешёвая масса; слабая броня/мораль |
| Ratling | 1 | Снайпер/разведка | P30 + 15O + 15F | 1.5F | 5×HP2, A4, M6, MV3 | 2×1, r3; Infiltrate; ShootSharpAndScarper | Дешёвый снайпер; полезен против героев |
| Heavy Weapons Squad | 2 | Анти-танк | P30 + 15O + 15F | 1.5F | 4×HP4, A4, M6, MV3 | 1×6 pen4, r2; cycleWeapon | Дешёвый анти-танк; хрупкий |
| Chimera | 2 | Транспорт | P36 + 40O | 2O | 1×HP24, A6, M8, MV4 | 5×3 + 3×2 + 8×1; Transport; MobileCommand | Хороший транспорт для команд/пехоты |
| Armoured Sentinel | 2 | Огневая поддержка | P42 + 60O | 3O | 2×HP16, A6, M8, MV3 | 1×4 pen6, r2; HunterKiller | Дешёвый анти-танк/скрин |
| Primaris Psyker | 2 | Герой-псайкер | P36 + 20E + 20F + 80I | 1E + 1F | 1×HP12, A4, M10, MV3 | Scier's Gaze, Sacrifice, LifeLeech, Iron Will | Лечение/контроль; хрупкий |
| Hydra | 3 | ПВО/подавление | P39 + 50O | 2O | 1×HP24, A6, M8, MV4 | 2×4 pen4 + 3×2; cycleWeapon | Хорош против авиации/скиммеров |
| Lord Commissar | 3 | Герой-баффер | P36 + 20E + 20F + 80I | 1E + 1F | 1×HP14, A6, M12, MV3 | Summary Execution, Aura of Discipline, Bring It Down, Hear My Command, Bullgryn Reinforcements | Сильный саппорт; даёт extra action и мораль |
| Tempestus Scion | 3 | Глубокий удар | P36 + 20E + 20F | 2E + 2F | 5×HP2, A6, M8, MV3 | 2×1 pen4, r2; deep strike; Forest/City Fighter | Хорош для захвата/точечных ударов |
| Wyrdvane Psyker | 3 | Псайкер | P36 + 20E + 20F | 1E + 1F | 5×HP2, A4, M8, MV3 | Психические способности | Доступен через Heroes; роль поддержки |
| Techpriest Enginseer | 3 | Инженер/город | P30 + 15E + 15F | 0.75E + 0.75F | 3×HP3, A8, M10, MV3 | Found City, ClearTile, ремонт, укрепления | Обязателен для экспансии/фортификаций |
| Devil Dog | 4 | Штурмовой танк | P42 + 60O | 3O | 1×HP30, A7, M8, MV4 | 1×6 pen8 + 1×2, r1/r2; smoke | Хорош против пехоты и техники |
| Field Ordnance Battery | 4 | Анти-танк | P42 + 30O + 30F | 2.5F | 2×HP10, A6, M6, MV3 | 1×9 pen6, r3; Ambush (в лесу/городе) | Сильный анти-танк; требует позиции |
| Basilisk | 4 | Артиллерия | P42 + 60O | 3O | 1×HP20, A6, M8, MV4 | 2×6 pen4, r4; Aiming | Дальний барраж; хорош против скоплений |
| Leman Russ | 5 | Основной танк | P48 + 80O | 4O | 1×HP42, A8, M8, MV3 | 1×6 pen4 + 1×8 pen6 + 3×2; smoke; HunterKiller | Надёжный танк; ядро армии |
| Bullgryn | 5 | Тяжёлая пехота | P48 + 40O + 40F | 3F | 3×HP12, A6, M8, MV3 | Melee pen2 +1; BruteShield; Stubborn | Очень живучий скрин/танк-пехота |
| Attilan Rough Rider | 5 | Быстрая кавалерия | P42 + 30O + 30F | 2.5F | 5×HP5.5, A6, M8, MV3 | Melee pen2; hammerOfWrath; mediPack | Быстрый удар/фланг |
| Tank Commander | 5 | Герой-танк | P48 + 80O + 160I | 8O | 1×HP42, A8, M10, MV3 | Full Throttle, Gunners Kill on Sight, Roll Over Them, Strike and Shroud | Сильный баффер танков; сам танк |
| Valkyrie | 6 | Транспорт-самолёт | P42 + 30E + 30O | 3E | 1×HP32, A8, M8, MV5 | 3×3 r2 + 1×8 pen6 + 3×2; Transport; Flyer | Доставка пехоты; хрупкий |
| Thunderbolt | 6 | Истребитель | P48 + 40E + 40O | 4E | 1×HP24, A7, M8, MV6 | 1×8 pen6 + 2×4 pen2 + 1×4 pen4 (Skyfire); Flyer | ПВО/авиация |
| Deathstrike | 7 | Дальняя артиллерия | P48 + 80O | 4O | 1×HP24, A6, M8, MV4 | Одна мощная ракета; smoke | Одноразовый удар; требует охраны |
| Rogal Dorn | 8 | Тяжёлый танк | P60 + 160O | 8O | 1×HP64, A9, M10, MV3 | 1×12 pen6 + 2×4 + 12×2 + 3×2×2 | Очень сильный залп; дорогой |
| Marauder Bomber | 9 | Тяжёлый бомбардировщик | P60 + 80E + 80O | 8E | 1×HP54, A7, M10, MV5 | 1×8 pen6 + 2×3×2 + bomb clusters | Сильный, но дорогой |
| Baneblade | 10 | Супертяжёлый танк | P66 + 240O | 12O | 1×HP110, A9, M10, MV3 | 2×4 + 1×8 pen6 + 3×2×2 + 3×2×2; smoke | Очень крепкий; главный поздний юнит |

### 5.5. Приказы и комбинации

Все приказы стоят 20 влияния, радиус 1, кулдаун 5 (с `BetterCommands` — 3), действуют 1 ход:
- **Move, Move, Move!** — +1 MP, даже если юнит уже двигался. Лучший приказ для артиллерии/захвата.
- **Fix Bayonets!** — +20% melee damage reduction. Для Bullgryn/Attilan/Guardsman в ближнем бою.
- **Take Aim!** — +2 accuracy (+17% hit), если юнит не двигался. Для Heavy Weapons/Field Ordnance/Leman Russ/Basilisk.
- **Take Cover!** — +20% ranged damage reduction, если не двигался. Для перестрелок.
- **Duty and Honour!** — +2 морали и −25% потерь морали. Ключевой приказ против страха/подавления.

Комбинации:
- **Guardsman + Take Aim/Take Cover + Grenade Launchers/More Soldiers** — дешёвая огневая линия; с эдиктами и апгрейдами превращается в массу с приличным уроном.
- **Leman Russ/Rogal Dorn + Tank Commander + Take Aim** — танковый кулак; Tank Commander баффает, приказ повышает точность.
- **Basilisk/Deathstrike + Ratling/Scout** — spotting для дальнего барража.
- **Bullgryn + Fix Bayonets + Lord Commissar (Hear My Command)** — очень живучий скрин, который может действовать дважды.
- **Techpriest + Imperial Strongpoint/Void Shield Generator** — оборона ключевых точек.
- **Tempestus Scion + Move Move Move/Take Aim** — быстрый захват/удар.

### 5.6. План игры

- **Ранняя игра (T0–T3):** Guardsmen + Heavy Weapons + Chimera/Armoured Sentinel. Строить Food/Ore/Energy/Research, Housing. Взять Heroes на T3 — Lord Commissar/Primaris Psyker. Использовать Take Aim/Take Cover на ключевых линиях.
- **Средняя игра (T4–T6):** AdvancedVehicles2 на T4 — Basilisk/Field Ordnance/DevilDog; AdvancedVehicles на T5 — Leman Russ/Bullgryn/Tank Commander. Эдикты AstraProd/AstraRes усиливают экономику. Играть от позиции: артиллерия + танки + окопанная пехота.
- **Поздняя игра (T7–T10):** Deathstrike/Rogal Dorn/Baneblade/Marauder. BetterCommands и MoreSoldiers! усиливают приказы и массу. Держать Take Cover/Take Aim на ключевых отрядах, Duty and Honour против моральных атак.

### 5.7. Слабые места и флаги баланса

- **[XML] Guardsman — очень дешёвая масса.** 7 моделей за 24P+10O+10F, содержание 1F. С `MoreSoldiers!` и `ExpandedRanks` отряд растёт; это может быть сильнее, чем задумано, особенно с приказами. Проверить, не превращается ли Astra в «спам Guardsmen + приказы».
- **[XML] Take Aim! очень эффективен.** +2 точности = примерно +17% попаданий для всех юнитов в радиусе 1 за 20 влияния; с BetterCommands кулдаун 3. Для артиллерии/танков это огромный бафф.
- **[XML] Leman Russ на T5** — 42 HP, A8, три оружия, 80 руды. После нерфа ванильной версии (armor9→8, HP48→42) он всё ещё очень эффективен. Сравнить с Predator/Doomstalker и другими T5-танками.
- **[XML] Bullgryn** — 3×HP12, A6, melee +1, BruteShield; 40O+40F. Очень живучий за свою цену; с Fix Bayonets и медипаком может быть слишком устойчивым.
- **[XML] AdvancedInfantry/Psykers/Aircraft/Upgrades здания отключены**, но их `constructBuilding`-опции остались. Игрок может видеть недоступные здания/юнитов; это UX-баг, не баланс.
- **[ТЕСТ] Commands**: складываются ли все пять приказов на одном юните, влияет ли Radius 1 на технику, работает ли Take Aim на артиллерию после движения (должен не работать).
- **[ТЕСТ] AstraProd/AstraRes**: суммируются ли эдикты, влияют ли на аутпосты, округляются ли проценты.
- **[ТЕСТ] Baneblade/Rogal Dorn**: не слишком ли силён залп по пехоте; как работает vehicle damage falloff.

**Итоговая оценка [ИНТЕРПРЕТАЦИЯ].** Astra Militarum — сильная «позиционная» фракция: дешёвая пехота, мощные приказы и хорошие танки. Главный риск — массовый Guardsman + Take Aim/Take Cover, который может обесценить более дорогие юниты. На тестах проверить, не является ли оптимальной стратегией «спам Guardsmen + приказы» вместо combined arms.

---


## 6. Adeptus Mechanicus (AIO)

### 6.1. Идентичность и заявленный дизайн

Adeptus Mechanicus — «две армии в одной»: **Doctrina Imperatives** (Скитарии, техника, шагоходы) и **Canticles of the Omnissiah** (Кастеланы, Катафроны, Фулгуриты, Тех-жрецы). Заявленная механика: глобальные имперские приказы и гимны, сила которых растёт от числа соответствующих юнитов; экономика поощряет одинаковые здания на одном тайле и наказывает смешивание.

### 6.2. Экономика и экспансия

- Старт: 25 E/F/I, 50 руды; Cybernetica Datasmith + 2 Skitarii Vanguard.
- Штаб: +6 E/F/O/I, +6 исследования, +17 лояльности, +6 населения.
- `MonolithicBuildings` (черта города): одинаковые здания на тайле дают `+4%` бонуса, разные — `−4%` (по одному модулю на каждое здание). Это поощряет «этажные» тайлы: например, 3 Food-здания на одном тайле.
- `Power Surge`: 20 влияния, кулдаун 6 (3 с `BlessedConduits`), на 3 хода даёт **+33% производства и +66% ко всем ресурсам** не-Штабным зданиям на тайле. Это один из самых сильных экономических бустов в моде.
- `AdeptusMechanicus/Monastery` (T6) — производство Fulgurite Electro-Priests; `Heroes` (T5) — поздние герои; `AdvancedInfantry` (T5), `AdvancedVehicles` (T6).
- Datasmith — колонизатор: `foundCity` за 40 влияния + 15 O/F/E. Это ключ к экспансии.

### 6.3. Технологические окна

| Тир | Ключевые открытия | Значение |
|---:|---|---|
| 0 | Skitarii Vanguard, Infantry building, Cybernetica Datasmith | Дешёвая пехота и колонизатор |
| 1 | Sydonian Dragoon, Vehicles building, Xenarite Acceptance | Быстрый мили-шагоход |
| 2 | Serberys Sulphurhound, Enhanced Data-Tether, Shroudpsalm | Кавалерия/дебафф, первый гимн |
| 3 | Skitarii Ranger, Pteraxii Sterylizor, Omnispex, Protector Imperative | Снайперы, джамп-пехота, анти-DR |
| 4 | Cinderfang, Construction, Infantry Defensive Upgrade, Litany of the Electromancer | Штурмовой танк и первый урон-гимн |
| 5 | AdvancedInfantry, Heroes, Kastelan Robot, Kataphron Breacher, Sicarian Infiltrator, Incantation of the Iron Soul | **Пик:** Kataphron и Кастелан; герои |
| 6 | AdvancedVehicles, Monastery, Aggressor Imperative, Vehicle Offensive Upgrade | Fulgurite, тяжёлая техника |
| 7 | Armiger Helverin, Kataphron Destroyer, Ruststalker, Conqueror Imperative, BlessedConduits | Элитная пехота и рыцарь |
| 8 | Skorpius Disintegrator, Archaeopter Stratoraptor, Advanced upgrades, City Tier 3 | Тяжёлая стрельба |
| 9 | Canticles/Doctrina Perfection, Ruststalker Precision | Усиление гимнов/приказов |
| 10 | Knight Crusader, Hammer of Wrath | Супертяжёлый рыцарь |

### 6.4. Ростер и роли

| Юнит | Тир | Роль | Цена (P + ресурсы) | Содержание | Статы | Ключевое оружие/способности | Оценка |
|---|---:|---|---|---|---|---|---|
| Skitarii Vanguard | 0 | Базовая пехота | P30 + 15O + 15F | 1.5F | 5×HP2, A6, M6, MV3 | 3×1 pen1, r2; Rad Saturation; Omnispex | Дешёвая, но хрупкая; аура радиации |
| Sydonian Dragoon | 1 | Быстрый мили-шагоход | P36 + 40O | 2O | 1×HP16, A7, M10, MV3 | Melee pen4; Broad Spectrum Data-Tether; Hammer of Wrath | Хорош против техники/строений |
| Ironstrider Ballistarius | 1 | Дальний огонь | P36 + 40O | 1.5O | 1×HP16, A7, M10, MV3 | 4×2 pen2, r3; Omnispex; Hammer of Wrath | Дешёвый дальний отряд |
| Skitarii Marshal | 1 | Герой-баффер | P36 + 20O + 20F + 80I | 2O | 1×HP14, A6, M12, MV3 | Gift of the Omnissiah, Cybernetica Enhancement, Servo-Skull Uplink, Enriched Rounds | Сильный баффер пехоты; Luminagen |
| Serberys Sulphurhound | 2 | Живучая кавалерия/дебафф | P36 + 20O + 20F | 2.5F | 2×HP10, A6, M6, MV4 | 1×1 pen2×2; Rad Saturation; Luminagen | Очень живучий для своей цены; дебафф |
| Tech-Priest Manipulus | 5 | Герой-саппорт | P42 + 30E + 30F + 120I | 1.5E + 1.5F | 1×HP12, A8, M12, MV3 | Master of Machines, Galvanic Aegis, Electro-Shocked, Galvanic Field | Лечение/бафф брони/станы; доступен с Heroes T5 |
| Skitarii Ranger | 3 | Снайпер | P42 + 30O + 30F | 3F | 5×HP2.6, A6, M6, MV3 | 2×1 pen4, r3; scout; Omnispex | Дешёвый снайпер; хорош против героев |
| Pteraxii Sterylizor | 3 | Джамп-пехота | P36 + 20O + 20F | 2.5F | 4×HP3.5, A6, M6, MV4 | 1×1.5 pen2, r1; jumpPack; Orbs | Быстрый зачистчик |
| Tech-Priest Dominus | 5 | Герой-анти-танк | P42 + 30E + 30F + 120I | 1.5E + 1.5F | 1×HP18, A8, M12, MV3 | Master of Machines, Digital Weapons, Armorbane, Scryerskull, Deploy Breacher | Сильный анти-танк/саппорт; доступен с Heroes T5 |
| Cinderfang | 4 | Штурмовой танк | P42 + 60O | 3O | 1×HP30, A6, M8, MV4 | 1×6 pen8 + 3×3 pen4; smoke; Emanatus Force Field | Хороший анти-танк |
| Kastelan Robot | 5 | Тяжёлый робот | P42 + 30E + 30O | 1.5E + 1.5O | 1×HP24, A8, M6, MV3 | 3×3 pen4 + flamer; Canticles; Fearless; FNP; RepulsorGrid | Очень эффективен; ядро Canticles; доступен с Heroes T5 |
| Kataphron Breacher | 5 | Анти-танк | P42 + 30O + 30F | 3F | 2×HP8, A8, M10, MV3 | 2×3 pen1 + melee; Canticles; Relentless | Крепкий анти-танк; доступен сразу T5 |
| Sicarian Infiltrator | 5 | Скирмишер | P42 + 30O + 30F | 3F | 3×HP6, A6, M6, MV3 | 5×0.7 pen2 + melee pen4; Infiltrate; Stealth | Хорош против пехоты/героев |
| Fulgurite Electro-Priest | 6 | Меlee-элита | P48 + 20E + 20F | 2E + 2F | 4×HP4, A0, M12, MV3 | Melee pen4; FNP; Zealot; Siphon Vigour | Стеклянный, но с FNP и вампиризмом |
| Onager Dunecrawler | 5 | Дальний шагоход | P42 + 60O | 3O | 1×HP30, A8, M10, MV3 | 2×4 pen2 + 1×5 pen6 + 5×3; Omnispex; Emanatus | Универсальный; хорош против авиации |
| Kataphron Destroyer | 7 | Анти-танк | P48 + 40O + 40F | 4F | 3×HP8, A6, M10, MV3 | 5×2.5 pen6; Canticles; Relentless | Сильный залп; хрупче Breacher |
| Sicarian Ruststalker | 7 | Меlee-элита | P54 + 50O + 50F | 5F | 4×HP7.5, A6, M6, MV3 | Melee pen2; FuriousCharge; Precision | Хорош в затяжном бою |
| Armiger Helverin | 7 | Тяжёлый шагоход | P54 + 60E + 60O | 3E + 3O | 1×HP56, A6, M10, MV3 | 4×4 pen4 + 1×6 pen8; Ion Shield; Hammer of Wrath | Очень живучий; хорош против техники |
| Skorpius Disintegrator | 8 | Тяжёлый танк | P54 + 120O | 6O | 1×HP48, A8, M10, MV4 | 3×6 pen6 + 3×4 pen4 + 3×1.5; Skimmer | Сильный залп; дорогой |
| Archaeopter Stratoraptor | 8 | Авиация | P54 + 60E + 60O | 3E + 3O | 1×HP24, A8, M12, MV6 | 3×3 pen4 + 1×8 pen6 + 3×1.5; Flyer | Хорош против техники/авиации |
| Archaeopter Transvector | 6 | Транспорт-самолёт | P42 + 30E + 30O | 1.5E + 1.5O | 1×HP24, A8, M12, MV6 | 3×3 + 3×1.5; Transport; Flyer; Broad Spectrum Data-Tether | Доставка пехоты; хрупкий |
| Knight Crusader | 10 | Супертяжёлый рыцарь | P66 + 120E + 120O | 6E + 6O | 1×HP72, A8, M10, MV3 | 6×3 pen4 + 2×3 + 3×1.5 + 1×2 + 2×4; Ion Shield | Очень сильный, но дорогой |
| Cybernetica Datasmith | 0 | Колонизатор/инженер | P36 + 20E + 20F | 1E + 1F | 1×HP9, A8, M12, MV3 | foundCity, ClearTile, Master of Machines, Reprogram Kastelan, Voidshield Bastion | Обязателен для экспансии |
| Tech-Priest Dominus/Manipulus | 5 | Герои | см. выше | — | — | — | Сильные саппорты; доступны только с Heroes T5 |
| Voidshield Bastion | — | Фортификация | P46 + 30E + 30O | 3E + 3O | 1×HP40, A6 | Projected Void Shield | Полезен для обороны |

### 6.5. Доктрины, гимны и комбинации

**Doctrina Imperatives** (4 влияния, кулдаун 3, 2 хода, все Doctrina-юниты):
- **Bulwark**: +2 armour, −1 movement (с `ControlEdict` — без минуса).
- **Protector**: +2 ranged accuracy, −2 armour.
- **Conqueror**: +2 melee accuracy, −1 sight.
- **Aggressor**: +1 movement, −2 accuracy.

**Canticles of the Omnissiah** (влияние, кулдаун 5, сила растёт от числа Canticles-юнитов до 10):
- **Shroudpsalm** (4): снижает точность врага; сила растёт от числа Canticles.
- **Incantation of the Iron Soul** (6): +2…+5 морали в радиусе 1.
- **Benediction of Omniscience** (7): +21%…+51% damage reduction.
- **Litany of the Electromancer** (8): глобальный урон, 1…11 атак.

Комбинации:
- **Kastelan + Canticles + Benediction** — очень живучий кулак; Kastelan имеет FNP и RepulsorGrid.
- **Kataphron Breacher/Destroyer + Canticles** — анти-танк, масштабируемый гимнами.
- **Doctrina-танки (Onager/Cinderfang/Disintegrator) + Protector/Aggressor** — стрелковый кулак; с ControlEdict минусы исчезают.
- **Power Surge на тайле с 3–4 ресурсными/производственными зданиями** — экономический взрыв; ставить на самый ценный тайл.
- **Datasmith + Voidshield Bastion + Kastelan** — оборона города/точки.

### 6.6. План игры

- **Ранняя игра (T0–T3):** Vanguard + Ironstrider/Dragoon; Datasmith для города; построить Food/Ore/Energy/Research и Housing. Взять Vehicles T1, Serberys T2, Ranger/Pteraxii T3. Использовать Shroudpsalm/Protector по ситуации.
- **Средняя игра (T4–T6):** Cinderfang на T4; на T5 — Heroes (Kastelan/Manipulus/Dominus), Kataphron Breacher/Infiltrator; на T6 — Fulgurite/Onager/Monastery. Строить AdvancedInfantry T5 и Monastery T6. Power Surge на экономическом тайле. Canticles-армия начинает масштабироваться.
- **Поздняя игра (T7–T10):** Ruststalker/Destroyer/Helverin, затем Disintegrator/Stratoraptor/Knight. Canticles Perfection/Doctrina Perfection на T9. Держать один тип суб-фракции, чтобы не терять скалирование.

### 6.7. Слабые места и флаги баланса

- **[XML] Power Surge очень силён.** +66% ко всем ресурсам и +33% производства на тайле за 20 влияния, 3 хода, кулдаун 6 (3 с апгрейдом). Если на тайле 3–4 здания, это огромный доход. Проверить, не является ли оптимальной стратегией «один супер-тайл + Power Surge» вместо развития городов.
- **[XML] Canticles-скалирование.** Benediction даёт до +51% DR, Litany — до 11 атак, Incantation — до +5 морали. Армия из 10 Canticles-юнитов получает очень сильные глобальные баффы. Проверить, нет ли возможности держать 10 Canticles-юнитов «в тылу» для скалирования, не вводя их в бой.
- **[XML] Kataphron Breacher и Kastelan Robot очень эффективны по цене.** Breacher: 2×HP8 A8 за 60 ресурсов; Kastelan: 24HP A8 за 60 ресурсов + FNP. С Canticles они могут быть слишком сильными на T5.
- **[XML] Doctrina-минусы могут быть сняты `ControlEdict`.** Если апгрейд доступен, Doctrina становится чистым баффом; проверить.
- **[XML] Смешанная армия наказывается.** Canticles и Doctrina не пересекаются; это интересный выбор, но ИИ может строить смешанную армию и проигрывать.
- **[XML] Heroes building на T5** — поздние герои. Datasmith и Skitarii Marshal доступны раньше, но Manipulus/Dominus/Kastelan Robot появляются только с Heroes T5. Это сильно задерживает геройский слой AdMech.
- **[ТЕСТ] MonolithicBuildings**: как именно считается бонус/штраф, влияет ли на аутпосты, складывается ли с Power Surge.
- **[ТЕСТ] Canticles**: считается ли число юнитов на поле, в радиусе, или всех; действует ли на юнитов без Canticles.

**Итоговая оценка [ИНТЕРПРЕТАЦИЯ].** AdMech — экономически одна из самых сильных фракций благодаря Power Surge и Monolithic buildings, но требует планировки тайлов. В бою — сильная стрельба и очень эффективные Canticles-юниты; главный риск — «супер-тайл» и скалирование гимнов. На тестах проверить, не превращается ли фракция в «Power Surge + 10 Canticles» с недооценкой остальных юнитов.

---


## 7. Chaos Space Marines (AIO)

### 7.1. Идентичность и заявленный дизайн

Chaos Space Marines — «гибкая армия, где один и тот же юнит может выполнять разные роли». Заявленная механика: четыре благословения богов (Marks), иконы, шанс получить Boon of Chaos за убийства, возможность превратиться в Chaos Spawn или Daemon Prince; культисты как дешёвая масса, колонизаторы и жертвы для роста городов.

### 7.2. Экономика и экспансия

- Старт: 25 E/F/I, 50 руды; 1 Chaos Space Marine + 2 Chaos Cultists.
- Штаб: +6 E/F/O/I, +6 исследования, +17 лояльности, +6 населения.
- `Cult` и `Heroes` — базовые здания (T0); `Infantry` и `Vehicles` — T1; `Loyalty` — T3; `AdvancedInfantry`/`AdvancedVehicles` — T5; `Construction` — T4.
- **Культисты** — ключ: `foundCity`, `ClearTile`, `CultistSacrifice` (удаляет культиста, даёт городу +35% growth на 10 ходов; с `OurLivesForTheGods` ещё +25%), `constructNoctilithCrown`.
- `Loyalty` building у CSM дороже, чем у других: P48+90O, 2 слота, +10 лояльности, 4 энергии содержания. При HQ +17 лояльности он нужен редко; вероятно, переоценён.
- Экономика использует E/F/O/I; марки/иконы бесплатны, но герои и Daemon Prince стоят влияния.

### 7.3. Технологические окна

| Тир | Ключевые открытия | Значение |
|---:|---|---|
| 0 | Cult, Heroes, Chaos Cultist, Chaos Space Marine, Chaos Rhino | Дешёвая масса и транспорт |
| 1 | Infantry building | Доступ к базовой пехоте |
| 2 | Chaos Lord, Warpsmith, Exalted Poxwalker, Dark Disciple, Frag Grenade | Герои и культисты |
| 3 | Master of Possession, Havoc, Plague Marine, Chaos Spawn, Venomcrawler, Loyalty | Дальний огонь и поддержка |
| 4 | Khorne Berzerker, Noise Marine, Construction, Noctilith Crown, City Tier 2 | Элитная пехота и экономика |
| 5 | AdvancedInfantry, AdvancedVehicles, Rubric Marine, Daemon Prince, Maulerfiend, Icon of Vengeance, Infantry/Vehicle Upgrades | **Главный пик:** Rubric и Daemon Prince сразу |
| 6 | Warp Talon, Forgefiend, Mutant, Icon of Despair/Flame | Прыжковая пехота и демон-движки |
| 7 | Chaos Terminator, Defiler, Heldrake, Icon of Excess/Wrath | Терминаторы и авиация |
| 8 | Land Raider, Obliterator, Advanced upgrades, City Tier 3 | Тяжёлый транспорт и элита |
| 9 | Gift of Mutation, Advanced Offensive Upgrade | Массовые Boons |
| 10 | Greater Brass Scorpion, Veterans of the Long War | Супертяжёлый юнит и финальный бафф |

### 7.4. Ростер и роли

| Юнит | Тир | Роль | Цена (P + ресурсы) | Содержание | Статы | Ключевое оружие/способности | Оценка |
|---|---:|---|---|---|---|---|---|
| Chaos Cultist | 0 | Масса/колонизатор | P24 + 10E + 10F | 1F | 10×HP2, A2, M4, MV3 | 1×1 r1; foundCity, ClearTile, CultistSacrifice, Noctilith Crown | Дешёвая масса и экономика; слабый боец |
| Chaos Space Marine | 0 | Универсальная пехота | P36 + 20O + 20F | 2F | 5×HP3, A8, M8, MV3 | 2×1.5 pen1, r2; ChampionOfChaos, Marks, Icons | Ядро; марки меняют роль |
| Chaos Rhino | 0 | Транспорт | P30 + 40O | 2O | 1×HP20, A6, M10, MV4 | 1×1.5 r2 + 2×1.5 r3; Transport; SelfRepair; DirgeCaster | Дешёвый транспорт; полезен |
| Chaos Lord | 2 | Герой ближнего боя | P42 + 30O + 30F + 120I | 1.5O + 1.5F | 1×HP18, A8, M12, MV3 | Melee pen6 ×2; Ichor Blood, Worthy Offering, Dark Glory, Exalted Strike | Сильный герой; 50% Hero DR |
| Warpsmith | 2 | Герой-техник | P42 + 30E + 30O + 120I | 1.5E + 1.5O | 1×HP18, A10, M12, MV3 | Melee pen6; Master of Mechanisms, Shatter Defences, Infernal Industry | Ремонт/бафф техники |
| Exalted Poxwalker | 2 | Живучая пехота | P30 + 15E + 15F | 0.75E + 0.75F | 7×HP3.5, A0, M6, MV4 | Melee; Skullsquirm Blight; Mark of Nurgle; Regeneration | Очень дешёвый и живучий; медленный |
| Dark Disciple | 2 | Поддержка | P36 + 20E + 20F | 0.75E + 0.75F | 7×HP2, A4, M6, MV3 | Deferred Absolution, Martyrdom; Mark of Tzeentch | Лечение/защита; хрупкий |
| Master of Possession | 3 | Герой-псайкер | P42 + 30E + 30F + 120I | 1.5E + 1.5F | 1×HP18, A8, M12, MV3 | Sacrifice, Infernal Power, Possession, Incursion, Bind Horror | Призывы/поддержка; сильный |
| Havoc | 3 | Дальний огонь | P42 + 30O + 30F | 3F | 3×HP4, A8, M8, MV3 | 2×4 pen2, r3; ChampionOfChaos | Хорош на дистанции; хрупкий |
| Plague Marine | 3 | Живучая пехота | P42 + 30O + 30F | 3F | 3×HP7, A8, M8, MV4 | 1×2 r1; Nurgle's Gift; Mark of Nurgle; Regeneration | Очень живучий; медленный |
| Chaos Spawn | 3 | Быстрый мили | P39 + 25E + 25F | 1.25E + 1.25F | 3×HP8, A0, M12, MV4 | Melee pen3; Mind Breaking Mutations; мутации | Дешёвый и быстрый; случайный |
| Venomcrawler | 3 | Быстрый демон-движок | P42 + 60O | 3O | 1×HP24, A4, M10, MV3 | 6×1 pen3 + melee pen5 ×3; Daemonforge Bullets | Хорош против пехоты; слабая броня |
| Khorne Berzerker | 4 | Меlee-элита | P36 + 30O + 30F | 3F | 5×HP4, A9, M8, MV3 | Melee pen2 + pistol; BloodForTheBloodGod (33% lifesteal); Mark of Khorne | Очень сильный в ближнем бою; −3 armor от марки |
| Noise Marine | 4 | Дальний огонь | P42 + 30O + 30F | 3F | 5×HP4, A9, M10, MV3 | 2×2 pen7, r2; Malicious Volleys; Mark of Slaanesh; Terrifying Crescendo | Отличный анти-танк; хрупкий |
| Rubric Marine | 5 | Элитная пехота | P42 + 30E + 30F | 1.5E + 1.5F | 5×HP3, A8, M8, MV3 | 2×2 pen4, r2; Aura of Dark Glory; Mark of Tzeentch; SoulBlaze | Очень живучий от FNP; доступен сразу T5 |
| Daemon Prince | 5 | Герой-монстр | P54 + 60E + 60O + 240I | 3E + 3O | 1×HP25, A8, M12, MV3 | Melee 3×3; Prince of Chaos, Boon of Mutation, Gift of Contagion, Sensory Overload, God Chosen Warlord | Сильный герой; 33% Daemon DR |
| Maulerfiend | 5 | Быстрый мили-движок | P48 + 80O | 4O | 1×HP36, A5, M10, MV4 | Melee pen6 ×2; Lasher Tendrils; Daemonforge | Дешёвый анти-танк; слабая броня |
| Warp Talon | 6 | Джамп-мили | P48 + 40E + 20O + 20F | 2E + 1O + 1F | 5×HP3, A8, M10, MV3 | Melee pen6; Warpflame Strike; Daemon | Быстрый удар по тылам |
| Forgefiend | 6 | Дальний демон-движок | P48 + 80O | 4O | 1×HP32, A5, M10, MV3 | 4×6 pen2, r2; Daemonforge Bullets | Хорош против пехоты |
| Chaos Terminator | 7 | Элитная пехота | P48 + 40E + 20O + 20F | 2E + 1O + 1F | 5×HP4, A10, M10, MV3 | 2×1.5 r2 + melee pen4; TerminatorArmour; Relentless | Очень эффективен; ядро поздней армии |
| Defiler | 7 | Тяжёлый демон-движок | P54 + 120O | 8O | 1×HP48, A6, M10, MV3 | 1×6 pen4 + melee pen6 ×2 + 1×8 pen6; Daemonforge | Универсальный; дорогой |
| Heldrake | 7 | Авиация | P54 + 60E + 60O | 3E + 3O | 1×HP36, A8, M10, MV6 | 3×3 pen4 + melee pen6 ×2; Flyer; ItWillNotDie | Хорош против авиации/пехоты |
| Land Raider | 8 | Тяжёлый транспорт | P60 + 160O | 8O | 1×HP64, A10, M12, MV4 | 1×8 pen6 + 3×2 + 2×1.5 + melee 3×; Transport | Очень крепкий; дорогой |
| Obliterator | 8 | Элитная стрельба | P54 + 60E + 30O + 30F | 3E + 1.5O + 1.5F | 3×HP7, A10, M10, MV3 | Cyclable weapons (3×3 pen2 / melee pen6 ×2); SlowAndPurposeful | Гибкий; хорош против всего |
| Greater Brass Scorpion | 10 | Супертяжёлый | P66 + 240O | 12O | 1×HP110, A9, M12, MV3 | 10×3 pen4 + melee 3 pen4; ItWillNotDie; Runes of the Blood God | Очень сильный; дорогой |
| Noctilith Crown | — | Фортификация | P36 + 20E + 20O | 2E | 1×HP24, A8 | 3×4 pen4; Loathsome Aura, Malevolent Locus | Полезен для обороны/аур |

### 7.5. Марки, иконы, Boons и комбинации

**Marks** (бесплатно, кулдаун 0, одна на юнит, только Undivided):
- **Khorne**: −3 armour, +25% attacks, +25% melee damage reduction. Идеально для Berzerkers/melee, но резко снижает выживаемость против стрельбы.
- **Nurgle**: +25% HP, −1 movement, +Regeneration. Идеально для Plague Marines/живучих отрядов.
- **Slaanesh**: −25% HP, +1 movement, +Harbringer of Lust (+damage vs <50% HP). Для быстрых добивающих отрядов.
- **Tzeentch**: +17% FNP, +SoulBlaze, но +50% melee damage taken. Для стрелковых отрядов, которые не должны вступать в ближний бой.

**Icons** (открываются T5–T7, одна на юнит, работают с любой маркой):
- **Vengeance**: Fearless (−67% потерь морали).
- **Wrath**: +25% attacks, если врагов рядом больше, чем союзников.
- **Despair**: отражает 25% melee-урона.
- **Excess**: позволяет двигаться после атаки.
- **Flame**: по действию добавляет `Infiltrate` (юнит нельзя выбрать целью overwatch), хотя в traits есть отдельный `IconOfFlame` с `preventEnemyOverwatch`. Это расхождение: возможно, задумывалось «запретить overwatch врагам», а работает «скрыть носителя от overwatch». [TEST]

**Комбинации:**
- **Khorne Berzerker + Mark of Khorne + Icon of Wrath** — очень высокий melee-урон; но −3 armor и низкая мораль. С `BloodForTheBloodGod` (33% lifesteal) может выживать за счёт вампиризма.
- **Plague Marine + Mark of Nurgle + Icon of Despair** — extremely tanky; отражает melee, регенерирует.
- **Noise Marine + Mark of Slaanesh + Icon of Excess** — стреляет и отходит; `Malicious Volleys` при стоянии.
- **Rubric Marine + Mark of Tzeentch** — 17% FNP + SoulBlaze; хорош в обороне.
- **Chaos Lord + Worthy Offering** — повышает шанс Boons у себя и соседних Champions; можно «фармить» Boons.
- **Daemon Prince + Gift of Mutation/Boon of Mutation** — раздаёт Boons, лечит/проклинает; сильный саппорт.
- **Master of Possession + Incursion** — временный Soul Grinder; хорош для давления.
- **Cultist Sacrifice** — ускоряет рост города; с `OurLivesForTheGods` — ещё сильнее. Культисты также строят Noctilith Crown.

### 7.6. План игры

- **Ранняя игра (T0–T3):** Cultists + CSM + Chaos Lord/Warpsmith. Строить Cult/Heroes (базовые), Infantry/Vehicles T1, Food/Ore/Energy/Research. Культистами основывать города и/или жертвовать для роста. Взять Havoc/Plague Marine на T3 для огня/живучести.
- **Средняя игра (T4–T6):** Berzerkers/Noise Marines, Construction T4, AdvancedInfantry/Vehicles T5 — Rubric Marine и Daemon Prince сразу. Maulerfiend для анти-танка. Марки/иконы подбирать под роль. Начать использовать Boons и Daemon Prince.
- **Поздняя игра (T7–T10):** Chaos Terminators, Defiler, Heldrake, Land Raider, Obliterators, Brass Scorpion. Gift of Mutation на T9 — массовые Boons. Держать баланс марок: моно-Кхорн или моно-Нургл может быть сильнее смеси.

### 7.7. Слабые места и флаги баланса

- **[XML] Марки бесплатны и постоянны.** Одна марка на юнит, смена невозможна. Это создаёт сильные, но необратимые решения; ИИ может выбирать плохие марки.
- **[XML] Mark of Khorne −3 armour** — на CSM (A8→A5) это очень серьёзно; Berzerkers (A9→A6) тоже теряют много. Компенсация +25% attacks/DR может не окупаться против стрелковых армий.
- **[XML] Icon of Vengeance (Fearless)** — очень сильный: −67% потерь морали. На Plague Marines/Terminators может сделать отряд почти невосприимчивым к морали.
- **[XML] Icon of Flame расходится с traits.** Действие добавляет `Infiltrate`, а не `IconOfFlame` (`preventEnemyOverwatch`). Если задумано «запретить overwatch врагам», текущая реализация это не делает; если задумано «скрыть носителя», то лишний trait-файл вводит в заблуждение.
- **[XML] Noise Marine 2×2 pen7 r2** — один из лучших анти-танковых пехотных профилей; с Mark of Slaanesh/Icon of Excess может быть слишком эффективным.
- **[XML] Rubric Marine 5×HP3 A8 с 17% FNP** — очень живучий для T5; сравнить с Immortal/Terminator.
- **[XML] Daemon Prince** — 25HP A8, 33% Daemon DR, 240 влияния. Сильный, но дорогой; проверить, не является ли он обязательным.
- **[XML] Gift of Mutation (T9)** — массовые случайные Boons; высокий разброс силы. Может дать одной армии огромное преимущество; тест на распределение.
- **[XML] Loyalty building** — P48+90O, +10 лояльности; при HQ +17 выглядит переоценённым. Возможно, мёртвая опция.
- **[XML] Chaos Biker не производится** — мёртвый юнит.
- **[ТЕСТ] Boons of Chaos**: какие бонусы, стакаются ли, могут ли превратить юнита в Spawn/Daemon Prince, как часто.
- **[ТЕСТ] Icons**: складываются ли с марками, работают ли на технику, можно ли менять икону.

**Итоговая оценка [ИНТЕРПРЕТАЦИЯ].** CSM — самая гибкая фракция по ролям: марки и иконы позволяют из одного отряда сделать танк, стрелка или мили-убийцу. Главный риск — случайность Boons и перекос в сторону Berzerkers/Noise Marines. На тестах проверить, не является ли «Khorne Berzerker + Icon of Wrath» слишком сильным, и не обесценивают ли бесплатные марки остальные юниты.

---


## 8. Drukhari (AIO)

### 8.1. Идентичность и заявленный дизайн

Drukhari — «хит-энд-ран»: быстрые, хрупкие, агрессивные отряды, транспорт, боевые наркотики и экономика, зависящая от убийств. Заявленная механика: города только на Webway Gates, быстрое перемещение между воротами, наркотики, влияние за убийства.

### 8.2. Экономика и экспансия

- Старт: 25 E/F/I, 50 руды; 2 Kabalite Warriors.
- Штаб: +6 E/F/O/I, +6 исследования, +17 лояльности, +6 населения.
- Города только на Webway Gates: `ActivateWebwayGate` (10 влияния), `RaiderFortress` (60 влияния + 30 руды + 30 еды) — основывает город на воротах. `RevealWebwayGate` (240 влияния) создаёт новые ворота.
- `Soul Hunger`: убийства дают влияние; есть пять способностей за 80 влияния на 10 ходов: `Archon's Inspection` (+output зданий), `Studies in Agony` (research за убийства), `Feast of Torment` (регенерация), `Sacrifice to Khaine` (+damage), `Soulbread and Circuses` (+loyalty), `Soul Tithe` (+resource output outposts). `Webway Artillery` — 40 влияния, прямой урон.
- Экономика E/F/O/I; здания обычные; `Influence` building даёт +6 влияния и +2 населения (уникально).

### 8.3. Технологические окна

| Тир | Ключевые открытия | Значение |
|---:|---|---|
| 0 | Kabalite Warrior, Infantry building | Базовая стрелковая пехота |
| 1 | Succubus, Heroes building, Vehicles building, Influence building | Герой ближнего боя, транспорт |
| 2 | Reaver, Wrack, Enhanced Combat Drugs 1/4, Raider Readiness | Быстрый анти-танк, живучий мили |
| 3 | Mandrake, Haemonculus, Haywire Grenade, Blood for Souls | Стелс/телепорт, поддержка |
| 4 | Cronos, Scourge, Raider, Construction, Grave Lotus | Транспорт и анти-танк |
| 5 | AdvancedInfantry, Hellion, Archon, Night Shields, Infantry/Vehicle upgrades | **Пик:** Hellion/Archon сразу |
| 6 | AdvancedVehicles, Kabalite Trueborn, Raiders Tactics Damage, Soul Hunger upgrades | Элитная стрельба и транспорт |
| 7 | Incubi, Talos, Razorwing, Field Repairs, Enhanced Combat Drugs 4/4 | Элитный мили и авиация |
| 8 | Voidraven, Torment Grenade Launchers, War for Souls, City Tier 3 | Бомбардировщик |
| 9 | Tantalus, Shroud Gate, Soul Shelling, Advanced upgrades | Супертяжёлый транспорт |
| 10 | Hammer of Wrath, Webway Travel Action | Финальные баффы |

### 8.4. Ростер и роли

| Юнит | Тир | Роль | Цена (P + ресурсы) | Содержание | Статы | Ключевое оружие/способности | Оценка |
|---|---:|---|---|---|---|---|---|
| Kabalite Warrior | 0 | Базовая стрелковая пехота | P30 + 15O + 15F | 1.5F | 6×HP2, A4, M8, MV3 | 2×1.5 pen1, r1; Webway Travel; Hypex/Grave Lotus | Дешёвая, но очень хрупкая |
| Wyche | 0 | Быстрый мили | P30 + 15O + 15F | 1.5F | 6×HP2, A4, M8, MV4 | Melee; Fleet; combat drugs | Дешёвый мили-скрин; хрупкий |
| Succubus | 1 | Герой ближнего боя | P36 + 20O + 20F + 80I | 2F | 1×HP20, A5, M10, MV4 | Melee pen6; Siren's Call, No Escape, Brides of Death, Whirling Death | Сильный мили-герой; 50% Hero DR |
| Reaver | 2 | Быстрый анти-танк | P36 + 40O | 2O | 3×HP4, A6, M8, MV5 | 1×5 pen8, r1; turboBoost, SkilledJink, Hammer of Wrath | Отличный анти-танк; очень хрупкий |
| Wrack | 2 | Живучий мили | P36 + 20E + 20F | 1E + 1F | 6×HP3, A2, M8, MV4 | Melee; ClearTile; Grave Lotus | Дешёвый скрин/мили |
| Mandrake | 3 | Стелс/скирмишер | P42 + 30O + 30F | 2F | 4×HP4, A0, M8, MV3 | 3×2 r1; Stealth, Infiltrate, Fade Away | Хорош против стрелков; хрупкий |
| Haemonculus | 3 | Герой-поддержка | P42 + 30E + 30F + 120I | 1.5E + 1.5F | 1×HP18, A2, M10, MV3 | Twisted Animator, Fleshcraft, Crucible of Malediction, Master of Pain | Лечение/бафф; слабая броня |
| Cronos | 4 | Монстр-поддержка | P42 + 30E + 30O | 1.5E + 1.5O | 1×HP24, A8, M12, MV3 | Reservoir of Pain, Lasher Tendrils; Fearless, FNP | Живучий саппорт; хорош с Wracks |
| Scourge | 4 | Джамп-анти-танк | P42 + 30O + 30F | 3F | 5×HP2.5, A6, M8, MV3 | 1×1.5 pen2, r1; jumpPack; Haywire | Анти-танк; очень хрупкий |
| Raider | 4 | Транспорт | P42 + 60O | 2O | 1×HP24, A6, M8, MV5 | 3×3 pen6 + 3×2 pen8 + 2×1.5; Transport; WeaponRacks | Ключевой транспорт; даёт twin-linked десанту |
| Hellion | 5 | Быстрый мили | P36 + 30O + 30F | 3F | 5×HP3, A4, M8, MV3 | Melee pen5; jumpPack; HitAndRun | Мобильный мили; хрупкий |
| Archon | 5 | Герой-баффер | P48 + 40E + 40F + 160I | 2E + 2F | 1×HP28, A6, M12, MV4 | Hypex/Grave Lotus/Painbringer, Shadowfield, Overlord, Animus Vitae, Honor Guard | Очень сильный герой; 28 HP |
| Kabalite Trueborn | 6 | Элитная стрельба | P48 + 40O + 40F | 4F | 5×HP4, A6, M10, MV3 | 4×2 pen3, r2; Webway Travel; Hypex | Хороший стрелковый отряд |
| Incubi | 7 | Элитный мили | P48 + 40O + 40F | 4F | 4×HP6, A8, M10, MV3 | Melee pen6; Rampage; Blade Artists | Сильный мили; хрупкий |
| Talos | 7 | Тяжёлый монстр | P54 + 60E + 60O | 3E + 3O | 1×HP32, A8, M12, MV3 | Melee; Pain Engine; Lasher Tendrils; Fearless | Живучий; хорош в ближнем бою |
| Razorwing Jetfighter | 7 | Авиация | P54 + 60E + 60O | 4E | 1×HP24, A6, M8, MV6 | 3×3 pen6 + 1×4; Flyer; supersonic | Хорош против техники/пехоты |
| Voidraven Bomber | 8 | Бомбардировщик | P60 + 80E + 80O | 6E | 1×HP24, A6, M8, MV6 | 1×8 pen6 + 1×3 pen6 + bombs; Flyer | Сильный, но дорогой |
| Ravager | 6 | Тяжёлый скиммер | P48 + 80O | 4O | 1×HP24, A7, M8, MV5 | 3×3 pen6 + 3×2 pen8; jink; NightShields | Отличный анти-танк; хрупкий |
| Tantalus | 9 | Супертяжёлый транспорт | P60 + 160O | 8O | 1×HP60, A8, M8, MV5 | 6×2 pen6 + 3×2 pen8 + 2×1.5; Transport; WeaponRacks | Очень сильный транспорт/стрелок |
| Venom | 1 | Лёгкий транспорт | P30 + 30O | 1.5O | 1×HP16, A6, M8, MV5 | 4×2 pen3 + 2×1.5; Transport; Flickerfield | Дешёвый транспорт для одного отряда |

### 8.5. Наркотики, Soul Hunger и комбинации

- **Combat Drugs** (10 влияния, кулдаун 5, 5 ходов, один эффект за раз, общий кулдаун):
  - **Hypex**: +1 range; с Enhanced Drugs — +accuracy/DR/morale.
  - **Grave Lotus**: +1 armour (только после `EnhancedCombatDrugs1`); далее FNP 10%, lifesteal 20%, −33% morale loss.
  - **Painbringer**: +33% melee damage; далее DR/accuracy/morale.
- **Soul Hunger** (80 влияния, 10 ходов; с `SoulHungerCost` −20%):
  - `Archon's Inspection` — +output зданий.
  - `Studies in Agony` — research за убийства.
  - `Feast of Torment` — регенерация.
  - `Sacrifice to Khaine` — +damage.
  - `Soulbread and Circuses` — +loyalty.
  - `Soul Tithe` — +resource output outposts.
- **RaidersTactics/WeaponRacks**: десант из Raider/Tantalus получает twin-linked к ranged-оружию; `Grisly Trophies` — аура снижения моральных потерь; `NightShields` — ranged DR; `FieldRepairs` — ремонт техники.
- Комбинации:
  - **Raider + Incubi/Wracks** — доставка мили-отряда с twin-linked; `WeaponRacks` усиливает стрельбу десанта.
  - **Archon + Succubus + Incubi** — мили-кулак; Archon баффает, Succubus добивает.
  - **Reaver/Scourge + Hypex/Painbringer** — быстрый анти-танк.
  - **Cronos + Wracks** — живучая мили-группа с лечением.
  - **Tantalus + Trueborn/Incubi** — поздний alpha strike.

### 8.6. План игры

- **Ранняя игра (T0–T3):** Kabalites + Reaver/Wrack; активировать ворота и основать Raider Fortress; строить Food/Ore/Energy/Research. Взять Succubus T1, Haemonculus T3. Использовать наркотики на ключевых отрядах.
- **Средняя игра (T4–T6):** Raider/Scourge/Cronos; AdvancedInfantry T5 — Hellion/Archon; AdvancedVehicles T6 — Ravager/Trueborn. Играть от транспорта и флангов; Soul Hunger buffs.
- **Поздняя игра (T7–T10):** Incubi/Talos/Razorwing, Voidraven, Tantalus. Держать давление на ворота и аутпосты; использовать Webway Artillery для добивания.

### 8.7. Слабые места и флаги баланса

- **[XML] Очень хрупкая пехота.** Kabalites 6×HP2 A4, Scourge 5×HP2.5 A6, Hellion 5×HP3 A4. Любая ошибка стоит отряда. Компенсация — скорость, транспорт и наркотики.
- **[XML] Raider + WeaponRacks** может быть слишком сильным alpha strike: twin-linked на десанте + высокая мобильность. Проверить, складывается ли с Hypex/Painbringer.
- **[XML] Archon 28HP A6** — один из самых живучих героев (50% Hero DR); с Shadowfield/Animus Vitae может быть почти неубиваемым.
- **[XML] Soul Hunger abilities по 80 влияния** — дорого, но дают сильные 10-ходовые баффы. Если фракция убивает, влияние приходит быстро; если нет — buffs недоступны.
- **[XML] Нет дальней артиллерии.** Максимальная дальность — r2 у Raider/Ravager/Tantalus, r1 у Reaver/Scourge. Против Basilisk/Whirlwind/Doomsday Ark нужен быстрый сближение или авиация.
- **[XML] Webway Gates** — критическая уязвимость: потеря/блокировка ворот ограничивает экспансию и перемещение.
- **[XML] `Wyche1` — строго лучший дубль Wyche.** Он производится в Heroes на T1: те же статы/оружие/способности, но цена P30+15F вместо P30+15O+15F и содержание 0.75F вместо 1.5F. Это делает базовую Wyche почти бессмысленной; либо баг, либо забытый тестовый юнит.
- **[XML] Aircraft building отключён**, но Razorwing/Voidraven доступны через AdvancedInfantry/AdvancedVehicles. Это UX-мусор.
- **[ТЕСТ] Наркотики**: складываются ли эффекты Enhanced Drugs, можно ли менять наркотик до истечения, работает ли shared cooldown.
- **[ТЕСТ] WeaponRacks**: даёт ли twin-linked всем десантируемым отрядам, включая Incubi/Trueborn.

**Итоговая оценка [ИНТЕРПРЕТАЦИЯ].** Drukhari — фракция высокого скилла: очень быстрая, очень хрупкая, с сильным alpha strike через транспорт и наркотики. Главный риск — «Raider + Incubi/Trueborn + WeaponRacks» может убивать ключевые отряды до ответа. На тестах проверить, не слишком ли силён этот контур и не страдает ли фракция от отсутствия дальней артиллерии.

---


## 9. Eldar (AIO)

### 9.1. Идентичность и заявленный дизайн

Eldar — «быстрая, точная, хрупкая» армия с сильными активными способностями. Заявленная механика: города только на Webway Gates, быстрое перемещение через ворота, Battle Focus (действия не тратят движение), пехота быстрее и может двигаться после атаки; конструкты — живучие и медленные.

### 9.2. Экономика и экспансия

- Старт: 25 E/F/I, 50 руды; 2 Guardians.
- Штаб: +6 E/F/O/I, +6 исследования, +17 лояльности, +6 населения.
- Города только на Webway Gates: `WebwayRedoubt` (60I+30O+30F), `RevealWebwayGate` (240I), `WebwayScan` (10I, радиус2).
- Городские баффы: `AsuryaniTranquility`, `MaidenWorldMastery`, `AsuryaniArrivalsBonus` — ускоряют рост/производство; часть за влияние.
- Экономика E/F/O/I; `SpiritPreservation` даёт энергию при смерти юнита — необычная компенсация потерь.
- Продвинутые здания: AdvancedInfantry/Vehicles на T5; FirePrism/Warlock/WarpSpider на T6; Avatar/CrimsonHunter/Hemlock на T7; Wraithknight/WarWalker на T8; Scorpion на T10.

### 9.3. Технологические окна

| Тир | Ключевые открытия | Значение |
|---:|---|---|
| 0 | Guardian, Infantry building | Базовая пехота |
| 1 | Autarch, Ranger, Wayfarer Enclave, Webway Scan | Герой и разведка |
| 2 | Howling Banshees, Spiritseer, Farseer Skyrunner, Pycho-Reactive Armor, Expert Hunter | Аспекты и герои |
| 3 | Fire Dragons, Hornet, Vaul's Wrath, Stalker's Grace | Анти-танк и артиллерия |
| 4 | Dark Reapers, Wraithblades, Construction, CrackShot | Дальний огонь и конструкты |
| 5 | AdvancedInfantry, AdvancedVehicles, Wraithlord, Wave Serpent, VoidStrike, Infantry/Vehicle upgrades | **Пик:** Wraithlord/Wave Serpent сразу |
| 6 | Fire Prism, Warlock, Warp Spider, Asuryani Arrivals 2 | Танк, псайкеры, прыжковая пехота |
| 7 | Avatar of Khaine, Crimson Hunter, Hemlock, Maiden World Mastery 2, Reveal Webway Gate | Великий герой и авиация |
| 8 | Wraithknight, War Walker, Asuryani Warborn, City Tier 3 | Тяжёлые конструкты |
| 9 | Dominate, Star Engines, Vectored Engines, Wraithknight Starcannon | Усиление авиации/конструктов |
| 10 | Scorpion, Hammer of Wrath | Супертяжёлый скиммер |

### 9.4. Ростер и роли

| Юнит | Тир | Роль | Цена (P + ресурсы) | Содержание | Статы | Ключевое оружие/способности | Оценка |
|---|---:|---|---|---|---|---|---|
| Guardian | 0 | Базовая пехота | P30 + 15O + 15F | 1.5F | 6×HP2, A6, M8, MV3 | 2×1.5 pen1, r2; BattleFocus; Pycho-Reactive Armor | Дешёвая, но хрупкая; быстрая |
| Shining Spear | 1 | Экспертный скирмишер | P36 + 40O | 2O | 2×HP5, A8, M10, MV5 | Melee pen4 + ranged; ExpertHunter; turboBoost | Быстрый мили; хрупкий |
| Autarch | 1 | Герой | P36 + 20O + 20F + 80I | 2F | 1×HP18, A6, M12, MV4 | Melee pen4 + ranged pen8; Khaine's Might, Command, Autarch's Assault, Return of the Aeldari | Сильный баффер; 50% Hero DR |
| Ranger | 1 | Снайпер/разведка | P36 + 20E + 20F | 1E + 1F | 5×HP2, A4, M8, MV3 | 2×1 pen2, r3; Infiltrate, Stealth, Stalker's Grace | Дешёвый снайпер |
| Howling Banshee | 2 | Меlee-аспект | P39 + 25O + 25F | 2F | 4×HP4.5, A6, M10, MV4 | Melee pen4; Banshee Mask; War Shout | Быстрый мили; хрупкий |
| Spiritseer | 2 | Герой-псайкер | P36 + 20E + 20F + 80I | 1E + 1F | 1×HP16, A0, M10, MV3 | Spirit Mark, Destructor/Renewer, Protect/Jinx, Embolden/Horrify, Hallucination | Гибкий саппорт; хрупкий |
| Farseer Skyrunner | 2 | Герой-псайкер на байке | P42 + 30O + 30F + 120I | 1.5O + 1.5F | 1×HP18, A8, M12, MV5 | Mind War, Doom, JetBike Assault, Eldritch Storm | Сильный дебаффер; мобильный |
| Fire Dragon | 3 | Анти-танк | P42 + 30O + 30F | 3F | 4×HP3.5, A8, M10, MV3 | 1×6 pen8, r1; CrackShot | Отличный анти-танк; очень хрупкий |
| Hornet | 3 | Скиммер-разведка | P36 + 40O | 2O | 1×HP20, A6, M10, MV4 | 5×2 pen4, r2; scout, jink, HoloFields | Хороший стрелок; хрупкий |
| Vaul's Wrath Support Battery | 3 | Артиллерия | P42 + 30E + 30O | 1.5E + 1.5O | 2×HP12, A6, M8, MV3 | 1×10 pen8, r3; ClearTile; Stalker's Grace | Дальний анти-танк; хрупкий |
| Dark Reaper | 4 | Дальний огонь | P42 + 30O + 30F | 3F | 3×HP3, A8, M10, MV3 | 1×8 pen4, r3; VoidStrike; Reaper Rangefinder | Хорош против техники/авиации |
| Wraithblade | 4 | Живучий мили | P48 + 40E + 40O | 2E + 2O | 5×HP5.5, A5, M12, MV3 | Melee pen4 +1; Forceshield; Fearless; Rage | Крепкий мили; медленный |
| Vyper | 4 | Скиммер | P42 + 60O | 3O | 1×HP24, A6, M10, MV4 | 4×1.5 + 2×1.5; jink, HoloFields | Дешёвый скиммер |
| Wraithlord | 5 | Конструкт | P48 + 40E + 40O | 2E + 2O | 1×HP36, A8, M12, MV3 | 1×6 pen6 + 1×1.5 + melee pen6; Fearless | Очень живучий; доступен сразу T5 |
| Wave Serpent | 5 | Транспорт | P42 + 60O | 3O | 1×HP32, A6, M10, MV4 | 3×3 + 2×1.5; Transport; Serpent Shield | Ключевой транспорт; хорош с Wraithblades |
| Fire Prism | 6 | Танк | P48 + 80O | 4O | 1×HP36, A8, M10, MV4 | 1×8 pen7 + 3×2; Linked Fire; HoloFields | Сильный анти-танк; пара Fire Prism |
| Warlock | 6 | Псайкер | P48 + 40E + 40F | 3E | 4×HP4, A0, M10, MV3 | Gate of Infinity, Hammerhand, Cleansing Flame | Телепорт/бафф; хрупкий |
| Warp Spider | 6 | Хит-энд-ран | P39 + 25O + 25F | 2F | 5×HP3.5, A8, M10, MV3 | 2×3, r1; Warp Jump Generator; HitAndRun | Очень мобильный; хрупкий |
| Avatar of Khaine | 7 | Великий герой | P54 + 60E + 60O + 240I | 2E + 2O | 1×HP30, A8, M12, MV3 | Melee pen8; Khaine Awakened, Presence of Khaine, Impaled, God of War | Сильный мили-баффер; уникальный |
| Crimson Hunter | 7 | Авиация | P48 + 40E + 40O | 4E | 1×HP24, A6, M10, MV6 | 1×6 pen6 + 4×3 pen6; Flyer; Skyhunter | Отличный анти-авиация/анти-танк |
| Hemlock Wraithfighter | 7 | Авиация-саппорт | P54 + 60E + 60O | 6E | 1×HP24, A6, M10, MV6 | 1×12 pen6; Shrouding, Dominate, Vector Dancer | Контроль/защита; хрупкий |
| Wraithknight | 8 | Гаргантюан | P60 + 80E + 80O | 4E + 4O | 1×HP56, A8, M12, MV3 | 8×3 pen6 + 3×3 pen6; Scattershield; Fearless | Очень живучий; сильный |
| War Walker | 8 | Шагоход | P60 + 160O | 8O | 3×HP16, A6, M10, MV3 | 1×6 pen6 + 3×3 pen6; scout; PowerField | Дорогой; хрупкий для своей цены |
| Scorpion | 10 | Супертяжёлый скиммер | P66 + 240O | 12O | 1×HP92, A8, M10, MV3 | 6×6 pen8 + 3×3; SuperHeavy; HoloFields | Очень сильный; дорогой |
| Webway Gate | — | Фортификация/точка | P24 | — | 1×HP32, A6 | Webway travel | Ключ к экспансии |

### 9.5. Активные способности и комбинации

Eldar — самая «кнопочная» фракция: многие способности открываются апгрейдами и стоят влияния.
- **CrackShot** (Fire Dragons): +range на 1 ход за влияние.
- **VoidStrike** (Dark Reapers/Hornets): bypass ranged DR.
- **Stalker's Grace** (Rangers/Vaul's Wrath): игнорировать Heavy.
- **ExpertHunter** (Shining Spears/Farseer): +damage vs monsters/vehicles/fortifications.
- **PychoReactiveArmor** (Guardians/Autarch): +armour.
- **CrystalTargetingMatrix** (Fire Prism/Hornet/Vyper/Wave Serpent/War Walker): +accuracy.
- **VectoredEngines** (Fire Prism/Hornet/Vyper/War Walker/Wave Serpent/Scorpion): +armour vs ranged.
- **LinkedFire** (Fire Prism): +damage/pen, можно связывать несколько.
- **SerpentShield** (Wave Serpent): +armour, пока щит не на кулдауне.
- **BattleFocus**: действия не тратят движение; ключ к «выстрелил и ушёл».
- **SpiritPreservation**: энергия при смерти; помогает экономике.

Комбинации:
- **Wave Serpent + Wraithblades** — доставка живучего мили.
- **Farseer/Spiritseer + Dark Reapers/Fire Dragons** — дебаффы (Doom/Protect/Jinx) усиливают урон.
- **Fire Prism + LinkedFire + CrystalTargetingMatrix** — дальний анти-танк.
- **Hemlock + Shrouding/Dominate** — защита/контроль.
- **Avatar + Wraithblades/Wraithknight** — мили-кулак с аурами.
- **Autarch + Guardian/Fire Dragons** — Command/Khaine's Might.

### 9.6. План игры

- **Ранняя игра (T0–T3):** Guardians + Rangers/Howling Banshees; Autarch/Spiritseer. Активировать ворота, основать город. Строить Food/Ore/Energy/Research. Взять Fire Dragons/Hornet/Vaul's Wrath на T3 для анти-танка.
- **Средняя игра (T4–T6):** Dark Reapers/Wraithblades/Wave Serpent; AdvancedInfantry/Vehicles T5 — Wraithlord/Wave Serpent сразу. Fire Prism/Warlock/Warp Spider на T6. Играть от мобильности: BattleFocus, Wave Serpent, Fire Prism.
- **Поздняя игра (T7–T10):** Avatar, Crimson Hunter, Hemlock, Wraithknight, War Walker, Scorpion. Держать активные способности на ключевых отрядах; не забывать про влияние.

### 9.7. Слабые места и флаги баланса

- **[XML] Очень хрупкая пехота.** Guardian 6×HP2 A6, Fire Dragon 4×HP3.5 A8, Dark Reaper 3×HP3 A8. Любая ошибка — потеря отряда. Компенсация — скорость, BattleFocus, Wave Serpent.
- **[XML] Wraithlord на T5** — 36HP A8 за 80 ресурсов, сразу после здания. Очень эффективен; сравнить с Dreadnought/Carnifex.
- **[XML] Avatar of Khaine** — 30HP A8, melee pen8, ауры; 240 влияния. Сильный, но не сверх-танк; проверить, не является ли он обязательным.
- **[XML] Wraithknight** — 56HP A8, 8×3 pen6 + 3×3; очень сильный на T8. С `Scattershield` может быть слишком живучим.
- **[XML] Активные способности стоят влияния.** Игрок, который не использует их, играет слабее; ИИ может не использовать. Это разрыв между человеком и ИИ.
- **[XML] Hemlock/Dominate** — контроль на 1 ход; может быть очень сильным против героев/монстров. Проверить.
- **[XML] War Walker** — 3×HP16 A6 за 160 руды; выглядит переоценённым по сравнению с Wraithlord/Wraithknight.
- **[XML] SwoopingHawk не производится** — мёртвый юнит.
- **[ТЕСТ] BattleFocus + атака**: действительно ли действия не тратят движение; можно ли стрелять и отходить каждый ход.
- **[ТЕСТ] LinkedFire**: складывается ли урон от нескольких Fire Prism, есть ли кап.

**Итоговая оценка [ИНТЕРПРЕТАЦИЯ].** Eldar — фракция высокой мобильности и высокого урона, но очень хрупкая и требовательная к управлению. Главные риски — Wraithlord/Wraithknight как слишком эффективные конструкты и «кнопочность», которая даёт человеку преимущество над ИИ. На тестах проверить, не слишком ли силён Wraithlord на T5 и не превращается ли армия в «Wraith-кулак».

---


## 10. Necrons (AIO)

### 10.1. Идентичность и заявленный дизайн

Necrons — «медленная, но почти неубиваемая» армия. Заявленная механика: города только на Tomb-тайлах, самопочинка всех юнитов, телепорт пехоты к городам/Монолитам, Reanimation Protocols, техника с Quantum Shielding. Экономика — руда и энергия, без еды.

### 10.2. Экономика и экспансия

- Старт: 50 энергии, 50 руды, 25 влияния; 1 Canoptek Spyder + 2 Warriors.
- Штаб: +12 руды, +9 энергии, +6 влияния, +6 исследования, +17 лояльности, +6 населения. Нет еды.
- Ресурсные здания дешевле по ресурсам (15 O/E вместо 30), но с двойным содержанием (0.5+0.5). `EnergyOre` на T7 даёт +7/+7 и +1 населения.
- `Matter–Conversion` / `Energy Conversion`: 25 энергии → 20 руды и наоборот. Гибкость, но с потерей 20%.
- Города только на Necron Tombs; `FoundCityNecrons` потребляет юнита (Reanimator/Spyder) и требует отсутствия других городов в радиусе 4. Каждый новый город — −6 лояльности всем.
- Респавн/ремонт: `NecrodermisRepair` — 10 влияния, 25% HP, кулдаун 5; апгрейды делают его бесплатным по действию, +15% HP и −2 кулдаун. `DimensionalCorridor` — 20 влияния, телепорт к городу/Монолиту; апгрейд убирает трату действия/движения.
- Экономика устойчивая, но экспансия медленная и привязана к Tombs; влияние тратится на ремонт/телепорт.

### 10.3. Технологические окна

| Тир | Ключевые открытия | Значение |
|---:|---|---|
| 0 | Warrior, Tomb Blade, Infantry/Vehicles buildings | Базовые войска |
| 1 | Lord, Flayed One, Heroes building, Canoptek Matrix | Герой и мили |
| 2 | Deathmark, Ghost Ark, Necrodermis Repair 2, Purchase | Снайперы, транспорт, обмен ресурсов |
| 3 | Heavy Destroyer, Canoptek Spyder, Canoptek Reanimator, Annihilation Barge, Reanimation 2 | Анти-танк и поддержка |
| 4 | Triarch Praetorian, Destroyer Lord, Triarch Stalker, Construction, Scarab Hive | Элитная пехота и шагоход |
| 5 | AdvancedInfantry, AdvancedVehicles, Immortal, Hexmark, Wraith, Reanimation 3 | **Пик:** Immortal/Wraith сразу |
| 6 | Doomsday Ark, Night Scythe, Transcendent C'tan, Infantry/Vehicle upgrades | Танк, транспорт, C'tan |
| 7 | Doom Scythe, EnergyOre, Quantum Shielding, Necrodermis 3 | Авиация и экономика |
| 8 | Monolith, Obelisk, City Tier 3, Gloom Prism, Reanimation 4 | Тяжёлые машины |
| 9 | Advanced Offensive, Dominion 3, Hammer of Wrath | Финальные баффы |
| 10 | Seraptek, Tesseract Vault, Advanced Defensive | Супертяжёлые конструкты |

### 10.4. Ростер и роли

| Юнит | Тир | Роль | Цена (P + ресурсы) | Содержание | Статы | Ключевое оружие/способности | Оценка |
|---|---:|---|---|---|---|---|---|
| Warrior | 0 | Базовая пехота | P30 + 30E | 1.5E | 5×HP3, A6, M10, MV3 | 1×1.5 pen1, r2; NecrodermisRepair, DimensionalCorridor, Reanimation | Дешёвая и живучая; медленная |
| Canoptek Scarab | 1 | Роевой мили | P30 + 15E + 15O | 0.75E + 0.75O | 5×HP5, A2, M12, MV4 | Melee; Endless Swarm; Swarms | Дешёвый скрин/дебафф |
| Tomb Blade | 1 | Быстрый разведчик | P36 + 40O | 2O | 2×HP7, A6, M10, MV5 | 2×1 r2; turboBoost, jink, Nebuloscope | Дешёвый мобильный отряд |
| Lord | 1 | Герой | P36 + 40O + 80I | 2O | 1×HP22, A8, M12, MV3 | Melee pen3 + ranged pen4; VoidStrike, Staff of Searing Light, The Art of War, Royal Guard | Сильный баффер; 50% Hero DR |
| Flayed One | 1 | Меlee-пехота | P30 + 30E | 1.5E | 5×HP3, A6, M10, MV3 | Melee pen1; Infiltrate; Reanimation | Дешёвый мили; игнорирует overwatch |
| Deathmark | 2 | Снайпер | P36 + 40O | 2O | 5×HP3, A6, M10, MV3 | 2×1 pen1, r3; Hunters from Hyperspace; scout | Телепорт-снайпер; хорош против героев |
| Ghost Ark | 2 | Транспорт | P36 + 40O | 2O | 1×HP24, A6, M12, MV4 | 6×1.5×2; Transport; QuantumShielding | Хороший транспорт/стрелок |
| Heavy Destroyer | 3 | Анти-танк | P42 + 60E | 3E | 2×HP10, A8, M12, MV3 | 1×8 pen6, r2; DimensionalCorridor | Отличный анти-танк; живучий |
| Canoptek Spyder | 3 | Поддержка/город | P36 + 20E + 20O | 1E + 1O | 1×HP24, A6, M12, MV3 | Scarab Hive, Fabricator Claw, Gloom Prism, Small Gauss Pylon, FoundCity | Ключевой саппорт/колонизатор |
| Canoptek Reanimator | 3 | Поддержка/город | P36 + 20E + 20O | 1E + 1O | 1×HP24, A6, M12, MV3 | Nanoscarab Reanimation Beam, Gloom Prism, FoundCity | Лечение пехоты; хрупкий |
| Annihilation Barge | 3 | Быстрая техника | P42 + 60O | 3O | 1×HP24, A7, M12, MV4 | 2×2 pen4 + 6.5×2; QuantumShielding | Хорош против пехоты |
| Triarch Praetorian | 4 | Элитный мили | P42 + 60E | 3E | 3×HP7, A8, M12, MV4 | Melee pen6; jumpPack; Fearless | Быстрый мили; хорош против техники |
| Destroyer Lord | 4 | Герой-мили | P42 + 30E + 30O + 120I | 1.5E + 1.5O | 1×HP32, A8, M12, MV3 | Melee pen6; JetCharge, BloodyCrusade, DestructionProtocols, Reaper | Очень сильный герой; 32 HP |
| Triarch Stalker | 4 | Анти-танк/бафф | P42 + 60O | 3O | 1×HP24, A7, M12, MV4 | 3×6 pen8, r2; TargetingRelay; QuantumShielding | Хорош в паре с дальними юнитами |
| Immortal | 5 | Элитная пехота | P42 + 60E | 3E | 4×HP6, A8, M12, MV3 | 1.5×3 pen3, r2; Reanimation | Очень эффективен; ядро |
| Hexmark Destroyer | 5 | Специалист | P36 + 60O | 2O | 2×HP15, A6, M12, MV3 | 1×1.2 pen2, r1; 2 actions; InescapableDeath; DimensionalTranslocation | Два действия/overwatch; ситуативный |
| Canoptek Wraith | 5 | Мобильный монстр | P42 + 30E + 30O | 1.5E + 1.5O | 2×HP10, A8, M12, MV5 | Melee pen3; WraithForm/Wraithflight; Fearless | Очень мобильный; хорош против стрелков |
| Transcendent C'tan | 6 | Монстр-псайкер | P48 + 50E + 50O + 100I | 2.5E + 2.5O | 1×HP20, A6, M12, MV3 | Writhing Worldscape, Thunderbolt, Sky of Falling Stars, Seismic Assault; The Bound Coalescent | Сильные способности; 20 HP — хрупкий |
| Doomsday Ark | 6 | Танк | P48 + 80O | 4O | 1×HP32, A8, M12, MV4 | 1×10 pen8 + 1×6 pen4; QuantumShielding | Отличный анти-танк |
| Night Scythe | 6 | Транспорт-самолёт | P42 + 30E + 30O | 3E + 3O | 1×HP30, A7, M12, MV5 | 5×2, r2; Transport; Flyer | Доставка пехоты |
| Doom Scythe | 7 | Авиация | P48 + 40E + 40O | 4E + 4O | 1×HP24, A7, M12, MV6 | 1×12 pen8; Flyer | Очень сильный анти-танк |
| Skorpekh Destroyer | 7 | Элитный мили | P48 + 80E | 4E | 5×HP8, A8, M12, MV3 | Melee pen6; Hardwired for Destruction | Очень эффективен; ядро |
| Monolith | 8 | Тяжёлый скиммер | P60 + 160O | 8O | 1×HP64, A10, M12, MV3 | 1×10 pen6; EternityGate; LivingMetal | Очень крепкий; телепорт-хаб |
| Obelisk | 8 | Супертяжёлый скиммер | P60 + 80E + 80O | 4E + 4O | 1×HP64, A10, M12, MV3 | 5×4; GravityPulse; SleepingSentry | Анти-авиация/контроль |
| Seraptek Heavy Construct | 10 | Супертяжёлый шагоход | P72 + 160E + 160O | 8E + 8O | 1×HP72, A8, M12, MV3 | 2×12 pen6 + 1×3 pen4; ContainmentField | Сильный; дорогой |
| Tesseract Vault | 10 | Супертяжёлый скиммер | P72 + 160E + 160O | 8E + 8O | 1×HP100, A10, M12, MV3 | 5×4 + abilities; Vengeance of the Enchained | Очень крепкий; сильные способности |

### 10.5. Ремонт, телепорт и комбинации

- **NecrodermisRepair** (10I, 25% HP, кулдаун 5): основной источник sustain. Апгрейды (`NecrodermisRepair2/3/4`) делают его бесплатным по действию, +15% HP, −2 кулдаун.
- **DimensionalCorridor** (20I): телепорт пехоты/ Tomb Blades к городу или Монолиту; апгрейд убирает трату действия/движения.
- **QuantumShielding** (Annihilation Barge/Ghost Ark/Doomsday Ark/Triarch Stalker): invulnerable reduction, уходит на кулдаун при получении урона.
- **Reanimation Protocols**: пассивная регенерация; апгрейды усиливают.
- **Triarch Stalker Targeting Relay**: +accuracy против цели для всех Necron.
- **Cryptek**: Resurrection Orb, Chronometron, Mindshackle Scarabs, Solar Pulse; сильный саппорт.
- **Canoptek Spyder/Reanimator**: Scarab Hive, Gloom Prism, Nanoscarab Beam; поддержка и фортификации.
- **Transcendent C'tan + Obelisk** → Tesseract Vault (The Bound Coalescent).
- **Destroyer Lord + Skorpekh Destroyers** — мили-кулак с баффами.
- **Monolith + DimensionalCorridor** — телепорт-сеть.

### 10.6. План игры

- **Ранняя игра (T0–T3):** Warriors + Tomb Blades + Lord/Flayed Ones; строить Ore/Energy/Research, Housing. Взять Heroes T1, Heavy Destroyer/Spyder/Reanimator T3. Использовать ремонт для удержания линий.
- **Средняя игра (T4–T6):** Triarch Praetorian/Stalker, Destroyer Lord; AdvancedInfantry/Vehicles T5 — Immortal/Wraith/Hexmark сразу. Doomsday Ark/Night Scythe/C'tan T6. Играть от медленного, но живучего фронта; телепорт для реакции.
- **Поздняя игра (T7–T10):** Doom Scythe, Skorpekh, Monolith, Obelisk, Seraptek, Tesseract Vault. Держать ремонт/телепорт на ключевых отрядах; использовать Monolith как мобильную базу.

### 10.7. Слабые места и флаги баланса

- **[XML] Immortal на T5** — 4×HP6 A8 за 60 энергии, с Reanimation. Очень эффективен; сравнить с Tactical/CSM.
- **[XML] Skorpekh Destroyer на T7** — 5×HP8 A8, melee pen6 за 80 энергии; очень сильный мили-отряд.
- **[XML] Monolith** — 64HP A10, телепорт-хаб, 160 руды. Очень крепкий; может быть слишком сильным как мобильная база.
- **[XML] Doomsday Ark** — 32HP A8, 1×10 pen8 + Quantum; отличный анти-танк на T6.
- **[XML] Transcendent C'tan** — 20HP за 100 влияния; способности сильные, но HP низкий. Может быть «стеклянной пушкой»; тест.
- **[XML] Ремонт за 10 влияния** — 25% HP, кулдаун 5; с апгрейдами бесплатный по действию. Это сильный sustain, но требует влияния. Проверить, не превращается ли Necron-армия в бесконечную стену.
- **[XML] Города только на Tombs** — экспансия медленная и предсказуемая; на картах с малым числом Tombs фракция слабее.
- **[XML] `Warrior1`, `Scarab1`, `Spyder1`** — непроизводимые дубликаты; `OphydianDestroyer`, `Doom` не производятся. Мёртвый контент.
- **[ТЕСТ] QuantumShielding**: складывается ли с бронёй, уходит ли на кулдаун при любом уроне, работает ли против способностей.
- **[ТЕСТ] Реанимация/ремонт**: складываются ли LivingMetal, Reanimation Protocols и NecrodermisRepair; есть ли кап.

**Итоговая оценка [ИНТЕРПРЕТАЦИЯ].** Necrons — самая «танковая» фракция: медленная, но очень живучая, с сильным ремонтом и телепортом. Главные риски — Immortal/Skorpekh/Monolith могут быть слишком эффективны по цене, а ремонт за влияние — слишком сильным sustain. На тестах проверить, не превращается ли армия в «стену, которую невозможно пробить».

---


## 11. Orks (AIO)

### 11.1. Идентичность и заявленный дизайн

Orks — «агрессивная масса, которая становится сильнее от боя». Заявленная механика: Waaagh! (бонус к атакам при высоком влиянии), Animosity (штраф при низком), влияние за атаки и содержание у всех юнитов, руда за убийства, грибы (food/heal), быстрый рост городов. Нет фракционных активных действий: вся механика пассивная.

### 11.2. Экономика и экспансия

- Старт: 25 E/F/I, 50 руды; 1 Mek + 3 Boyz.
- Штаб: +6 E/F/O/I, +6 исследования, +17 лояльности, +6 населения.
- `MightMakesRight`: `influencePerCombatFromUpkeepFactor +3.0` — влияние приходит от боя (по фактору содержания). `Scavenger`: +3 руды за kill value. `CreateOrkoidFungusOnDeath`: грибы на месте смерти; `OrkoidFungusBonusHealingRate` лечит орков. `GreenTide` — рост/регенерация.
- Города растут быстрее; `Housing` (T2) даёт +6 населения и производит Boyz; `Colonizers` (T2) — Mek/KillaKan/MekGun/Deffkopta.
- Экономика E/F/O/I; у каждого юнита есть влияние-содержание, поэтому простаивающая армия «ест» влияние. Это ключевой риск.
- `Heroes` на T4 — поздний доступ к Warboss/FlashGitz/Meganobz/Dakkajet/Squighog/Gargantuan; `AdvancedVehicles` T5 — Deff Dread/Battlewagon/KillBursta/BigMek/Gorkanaut/Wazbom.

### 11.3. Технологические окна

| Тир | Ключевые открытия | Значение |
|---:|---|---|
| 0 | Boyz, Warbuggy, Mek, Infantry/Vehicles buildings | Дешёвая масса и техника |
| 1 | Painboy | Герой-лекарь |
| 2 | Burna Boyz, Warbikers, Weirdboy, Housing, Colonizers | Огонь, байки, псайкер, экономика |
| 3 | Killa Kans, Megatrakk Scrapjet, Tankbustas | Анти-танк и шагоходы |
| 4 | Heroes building, Kommandos, Tankbusta Bomb, Vehicle Offensive Upgrade | **Пик:** Warboss/Flash Gitz сразу |
| 5 | AdvancedVehicles, Battlewagon, Deffkopta, Meganobz, Vehicle Defensive Upgrade | Deff Dread/Meganobz сразу |
| 6 | Big Mek, Dakkajet, Kill Bursta, Ammo Runt, Expanded Ranks 1 | Тяжёлая техника и авиация |
| 7 | Burna-Bommer, Squighog Boyz, Might Makes Right 2 | Авиация и анти-монстр |
| 8 | Gorkanaut, Bosspole, Boys Grab da Shootas, City Tier 3 | Тяжёлый шагоход |
| 9 | Wazbom Blastajet, Advanced upgrades, Permanent Fungus, Scavenger 2 | Авиация и экономика |
| 10 | Gargantuan Squiggoth, Hammer of Wrath | Супертяжёлый транспорт-монстр |

### 11.4. Ростер и роли

| Юнит | Тир | Роль | Цена (P + ресурсы) | Содержание | Статы | Ключевое оружие/способности | Оценка |
|---|---:|---|---|---|---|---|---|
| Boyz | 0 | Масса/мили | P24 + 10O + 10F | 1F + 1I | 6×HP3, A2, M6, MV3 | Melee; Ere We Go; MobRule; Bosspole; Fungus | Очень дешёвая масса; слабая броня |
| Warbuggy | 0 | Быстрая техника | P30 + 30O | 1.5O + 1.5I | 1×HP18, A6, M6, MV4 | 3×2 pen1, r2; OpenTopped; RedPaintJob | Дешёвый стрелок; странные 6 melee-атак |
| Mek | 0 | Колонизатор/инженер | P30 + 15E + 15F | 1.5E + 1.5I | 5×HP3, A3, M6, MV3 | foundCity, ClearTile, MeksTools, Ere We Go | Обязателен для экспансии |
| Painboy | 1 | Герой-лекарь | P36 + 20O + 20F + 80I | 2O + 2I | 1×HP24, A5, M6, MV3 | DoksTools, Pick Ya Poizon, Cybork Implants, Experimental Procedure | Сильный саппорт; 50% Hero DR |
| Burna Boyz | 2 | Анти-пехота | P30 + 15O + 15F | 1.5F + 1.5I | 4×HP3, A4, M6, MV3 | 1×1.5 pen1, r1; flame | Хорош против пехоты в укрытии |
| Warbikers | 2 | Быстрый скримишер | P36 + 40O | 2O + 2I | 3×HP6, A5, M6, MV4 | 2×2 pen1, r1; turboBoost; Hammer of Wrath | Быстрый и дешёвый |
| Weirdboy | 2 | Герой-псайкер | P36 + 20E + 20F + 80I | 2E + 2I | 1×HP24, A2, M6, MV3 | Frazzle, Da Big Zzap, Krumpify, Da Jump | Телепорт/урон/дебафф; сильный |
| Killa Kan | 3 | Лёгкий шагоход | P36 + 20E + 20O | 1E + 1O + 2I | 2×HP12, A5, M6, MV3 | 1×2 pen2 + melee pen6; Hammer of Wrath | Дешёвый мили-шагоход |
| Megatrakk Scrapjet | 3 | Анти-танк | P36 + 40O | 2O + 2I | 1×HP20, A6, M8, MV4 | 1×6 pen4×2 + 3×2 + melee; RedPaintJob | Хорош против техники |
| Tankbustas | 3 | Анти-танк | P36 + 20O + 20F | 2F + 2I | 5×HP3, A4, M6, MV3 | 1×6 pen4, r2; Tankbusta Bomb; TankHunters | Дешёвый анти-танк |
| Warboss | 4 | Герой-баффер | P48 + 40O + 40F + 80I | 4O + 4I | 1×HP32, A5, M10, MV3 | 8×2 pen1 + melee pen6×2; DaMegaKrumpa, DakkaDiscipline, BustHeads, ProphetOfTheWaaagh | Сильнейший баффер армии; 50% Hero DR |
| Flash Gitz | 4 | Элитная стрельба | P42 + 30O + 30F | 2.5F + 2.5I | 4×HP7, A6, M6, MV3 | 4×2 pen3, r2; AmmoRunt; Gitfinda | Хороший стрелковый отряд |
| Kommandos | 4 | Инфильтрация/альфа | P39 + 25O + 25F | 3F + 3I | 5×HP5, A2, M6, MV4 | 4×1.5 pen1, r1; Infiltrate; Forest/Ruin Stalker; Da Big Alpha Krump | Хорош в лесу/руинах |
| Deff Dread | 5 | Тяжёлый мили-шагоход | P42 + 60O | 3O + 3I | 1×HP32, A9, M8, MV3 | 1×6 pen4 + melee pen6×2; Hammer of Wrath; GrotRiggers | Очень хорош в ближнем бою |
| Battlewagon | 5 | Транспорт | P42 + 60O | 3O + 3I | 1×HP40, A6, M8, MV4 | 3×2 + 1×8 pen6 + 1×6 pen4×3 + 3×2; Transport; GrabbinKlaw | Транспорт с большим залпом |
| Deffkopta | 5 | Быстрый скримишер | P42 + 30E + 30O | 1.5E + 1.5O + 3I | 3×HP9, A6, M6, MV4 | 3×2 pen1, r2; turboBoost, scout, bombs | Мобильный; хорош для захвата |
| Meganobz | 5 | Тяжёлая пехота | P42 + 30O + 30F | 3O + 3I | 3×HP8, A10, M6, MV3 | 2×1.5 r1 + melee pen6×2; SlowAndPurposeful; Bosspole | **Очень эффективны по цене** |
| Big Mek | 6 | Тяжёлая поддержка | P48 + 40E + 40F | 2E + 2F + 4I | 3×HP8, A6, M10, MV3 | 2×5 pen6, r2; Kustom Force Field, Ere We Go, MeksTools, AmmoRunt | Бафф/ремонт; хорош с техникой |
| Dakkajet | 6 | Авиация | P48 + 40E + 40O | 2E + 2O + 4I | 1×HP24, A6, M6, MV6 | 3×3 pen2, r2; Flyer; Flyboss | Дешёвый самолёт |
| Kill Bursta | 6 | Тяжёлый транспорт | P48 + 80O | 4O + 4I | 1×HP48, A7, M10, MV4 | 1×12 pen6 + 3×2 + 1×6 pen4×2 + 3×2; Transport | Очень сильный залп при десанте |
| Burna-Bommer | 7 | Бомбардировщик | P54 + 50E + 50O | 2.5E + 2.5O + 5I | 1×HP40, A6, M6, MV5 | 3×3 pen2 + 1×6 pen6; burnaBomb; Flyer | Хорош против пехоты |
| Squighog Boyz | 7 | Анти-монстр | P48 + 40O + 40F | 2O + 2F + 4I | 3×HP12, A6, M6, MV4 | 2×4 pen4 + melee pen3; BeastSnagga; Hammer of Wrath | Хорош против монстров/техники |
| Gorkanaut | 8 | Тяжёлый шагоход | P54 + 60E + 60O | 3E + 3O + 6I | 1×HP60, A9, M8, MV3 | 7×3 pen2 + 3×2 + 1×6 pen4 + 1×2 + melee pen8; Transport | Очень сильный; дорогой |
| Wazbom Blastajet | 9 | Авиация | P60 + 60E + 60O | 3E + 3O + 6I | 1×HP40, A6, M6, MV6 | 3×3 pen2 + 1×12 pen4 + 1×8 pen6; Flyer | Сильный анти-танк |
| Gargantuan Squiggoth | 10 | Супертяжёлый транспорт-монстр | P60 + 100O + 100F | 10O + 10I | 1×HP120, A6, M8, MV3 | Melee + 3×2 + 1×6 pen4; Transport; Fearless; Stomp | Очень крепкий; перевозит армию |

### 11.5. Waaagh!, грибы и комбинации

- **Waaagh!/Animosity**: при высоком влиянии — бонус к атакам; при низком — штраф. Точные значения зависят от движка; `Animosity` в ваниле даёт до −20% атак и лояльности. `MightMakesRight` даёт влияние за бой; `Scavenger` — руду за убийства.
- **Fungus**: юниты при смерти создают грибы; грибы дают food и лечат орков. `CreatePermanentOrkoidFungusOnDeath` (T9) делает грибы постоянными.
- **MobRule/Bosspole**: снижают потери морали в зависимости от числа союзников рядом. Это критично для Boyz/Meganobz.
- **Ere We Go**: рывок/движение; у пехоты.
- **Warboss**: `DaMegaKrumpa` (+melee attacks nearby), `DakkaDiscipline` (+ranged accuracy nearby), `BustHeads` (−morale loss/+DR nearby), `ProphetOfTheWaaagh` (+movement/armor/influence gain nearby). Один Warboss может баффать всю армию.
- **Painboy**: лечение, Pick Ya Poizon (DoT/бафф), Cybork/Experimental.
- **Weirdboy**: Da Jump (телепорт себя и соседей), Krumpify (дебафф), Da Big Zzap (урон).
- **Big Mek**: Kustom Force Field (ranged DR), ремонт, AmmoRunt.
- Комбинации:
  - **Boyz + Warboss + Painboy + MobRule** — дешёвая, живучая масса; Warboss баффает, Painboy лечит.
  - **Meganobz + Warboss + Painboy** — очень живучий мили-кулак; Meganobz A10, Warboss баффы.
  - **Battlewagon/Kill Bursta/Gorkanaut + Boyz/Meganobz** — транспорт с оружием, работающим при десанте.
  - **Tankbustas/Megatrakk + Weirdboy Krumpify** — анти-танк.
  - **Squighog Boyz + BeastSnagga** — анти-монстр.
  - **Deff Dread + Meganobz** — мили-давление.

### 11.6. План игры

- **Ранняя игра (T0–T3):** Boyz + Mek + Warbuggy; строить Food/Ore/Energy/Research, Housing T2, Colonizers T2. Взять Painboy T1, Burna/Warbiker/Weirdboy T2, Tankbustas T3. Начать драки, чтобы генерировать влияние/руду.
- **Средняя игра (T4–T6):** Heroes T4 — Warboss/Flash Gitz сразу; AdvancedVehicles T5 — Deff Dread/Battlewagon/Meganobz. BigMek/Dakkajet/KillBursta T6. Играть агрессивно, не давать армии простаивать.
- **Поздняя игра (T7–T10):** Burna-Bommer/Squighog/Gorkanaut/Wazbom/Gargantuan. Держать Warboss/Painboy/Mek в центре; использовать транспорт и грибы.

### 11.7. Слабые места и флаги баланса

- **[XML] Meganobz выглядят очень эффективными.** 3×HP8 A10 за 30O+30F, melee pen6×2 + 2×1.5 r1. Для T5 это, возможно, лучший юнит фракции; сравнить с Terminators/Paragon.
- **[XML] Boyz — очень дешёвая масса.** 6×HP3 за 24P+10O+10F, с MobRule/Bosspole и грибами. С `ExpandedRanks`/`EavyArmour` может стать слишком массовой.
- **[XML] Waaagh! — снежный ком.** Если фракция постоянно атакует, влияние растёт и армия усиливается; если застряла — падает. Это интересный дизайн, но риск смерти от экономики. Тест на реальный баланс влияния.
- **[XML] Ork vehicles OpenTopped** — экипаж получает урон; но транспорт даёт оружие. Battlewagon/KillBursta/Gorkanaut могут быть очень сильны с десантом.
- **[XML] Gargantuan Squiggoth** — 120HP A6, транспорт, 200 ресурсов. Очень крепкий; может быть слишком сильным как мобильный блок.
- **[XML] `Warbuggy` имеет 6 melee-атак** при отсутствии melee-оружия (в XML). Скорее всего, ошибка/наследие; проверить, наносит ли он урон в ближнем бою.
- **[XML] `AdvancedInfantry`, `Beasts`, `Aircraft` не строятся**; `Stompa` не производится. Мёртвый контент.
- **[ТЕСТ] Waaagh/Animosity**: точные пороги, как считается влияние, складывается ли с MightMakesRight2/Scavenger2.
- **[ТЕСТ] Fungus**: сколько food/лечения даёт, складывается ли, работает ли на технику.

**Итоговая оценка [ИНТЕРПРЕТАЦИЯ].** Orks — агрессивная фракция, которая наказывает пассивность и вознаграждает постоянные драки. Главные риски — Meganobz/Boyz-масса и снежный ком Waaagh. На тестах проверить, не является ли «спам Boyz + Warboss + Painboy» оптимальнее элитной армии, и не слишком ли сильны Meganobz.

---


## 12. Sisters of Battle (AIO)

### 12.1. Идентичность и заявленный дизайн

Adepta Sororitas — «вера и мораль»: один крупный город, дополнительные энклейвы, дешёвая реквизиция, сильные глобальные чудеса (Miracles), Acts of Faith у юнитов, Shield of Faith. Армия должна держаться на высокой морали; при Broken она теряет защиту и точность.

### 12.2. Экономика и экспансия

- Старт: 25 энергии, 25 влияния, 75 реквизиций; 1 Hospitaller + 2 Battle Sisters. Еды и руды нет.
- Штаб: +12 реквизиций, +6 энергии, +6 влияния, +6 исследования, +17 лояльности, +6 населения.
- `Requisitions` building +6; `Energy` +6; `Influence` +6; `Research` +6. Экономика простая, как у Space Marines, но without one-city restriction.
- Один крупный город (`Headquarters`), дополнительные города — `Enclave` (Commandery): ограничены радиусом 1, но дают ресурсы. `Hospitaller`/`Techpriest` могут основывать города.
- `HolySite` (T4): Holy Sites можно исследовать любым Sororitas-юнитом, получая одноразовый research; Crown Basilica даёт дополнительные ресурсы на Holy Site.
- Экономика R/E/I; влияние — чудеса, герои, Acts of Faith.

### 12.3. Технологические окна

| Тир | Ключевые открытия | Значение |
|---:|---|---|
| 0 | Battle Sister, Arco-Flagellant, Seraphim, Infantry/Vehicles buildings | Дешёвая пехота |
| 1 | Heroes building, Miracle of Reignited Spirit, Vehicles | Геройский слот и первое чудо |
| 2 | Imagifier, Dialogus, Celestian Insidiants, Immolator, Sister Superior 1/2 | Герои-саппорты, анти-псайкер, транспорт |
| 3 | Canoness, Retributors, Mortifier, Hospitaller, Techpriest, Miracle of Righteous Momentum | Герой, анти-танк, инженеры |
| 4 | Dominions, Sister Repentia, Holy Site, Construction, Miracle of Purifying Agony | Огонь и мили |
| 5 | AdvancedInfantry, AdvancedVehicles, Zephyrim, Castigator, Expanded Ranks, Miracle of Divine Shielding | **Пик:** Zephyrim/Castigator сразу |
| 6 | Exorcist, Lightning Fighter, Strongpoint of Faith, City Growth, Uplifted Miracle of Righteous Momentum | Артиллерия и авиация |
| 7 | Celestian Sacresants, Saint Celestine, Simulacrum Imperialis, Sister Superior 2/2, Medicus Ministorum | Элита и великий герой |
| 8 | Paragon Warsuits, Avenger Strike Fighter, Litany of Healing Grace, Vengeful Spirit | Тяжёлая пехота и авиация |
| 9 | Vow of the Militant Order, Chaff Launcher, Advanced upgrades | Финальные баффы |
| 10 | Cerastus Knight-Lancer, Ministorum Mobilisation | Супертяжёлый рыцарь |

### 12.4. Ростер и роли

| Юнит | Тир | Роль | Цена (P + ресурсы) | Содержание | Статы | Ключевое оружие/способности | Оценка |
|---|---:|---|---|---|---|---|---|
| Battle Sister | 0 | Базовая пехота | P36 + 40R | 2R | 5×HP2.5, A8, M8, MV3 | 2×1.5 pen1, r2; Shield of Faith; Light of the Emperor | Ядро; живучая при морали |
| Ordo Hereticus Inquisitor | 1 | Герой | P42 + 60R + 120I | 1R + 1E | 1×HP18, A8, M12, MV3 | Inquisitorial Resolve, Summon Celestian Insidiants, Purging Maul, Crusade | Гибкий герой; 50% Hero DR |
| Arco-Flagellant | 1 | Дешёвый мили | P30 + 30R | 1.5R | 10×HP1.8, A0, M8, MV4 | Melee; FeelNoPain; Fearless; Sacrifice for the Ecclesiarchy | Очень дешёвый скрин; refund энергии при смерти |
| Seraphim | 1 | Джамп-пехота | P36 + 40R | 2R | 5×HP3, A8, M8, MV3 | 2×1 r1; jumpPack; Light of the Emperor | Быстрый скрин/фланг |
| Imagifier | 2 | Герой-баффер | P36 + 20E + 20R | 1E + 1R | 3×HP2.5, A8, M8, MV3 | Tale of the Warrior/Stoic/Faithful; Litany of Healing Grace | Сильный баффер пехоты |
| Dialogus | 2 | Герой-саппорт | P36 + 20E + 20R + 80I | 1E + 1R | 1×HP14, A8, M10 | Sacred Healing, Laud Hailer, Verse of Holy Piety, Catechism, War Hymn | Лечение/мораль/баффы |
| Celestian Insidiant | 2 | Анти-псайкер | P36 + 40R | 2R | 5×HP2.7, A8, M10, MV3 | Melee; Virtue of Intolerance (Quarry); Denuncia Oratory | Хорош против псайкеров/героев |
| Immolator | 2 | Транспорт/анти-пехота | P42 + 60R | 3R | 1×HP24, A7, M8, MV4 | 2×2 pen2 + 3×2; Transport; Laud Hailer | Хороший транспорт |
| Canoness | 3 | Герой | P36 + 20E + 20R + 80I | 1E + 1R | 1×HP14, A9, M12, MV3 | The Passion, Lead the Righteous, Bring the Condemned, Divine Deliverance, Righteous Judgement | Сильный баффер/мили |
| Retributor | 3 | Анти-танк | P42 + 60R | 3R | 4×HP2.5, A8, M8, MV3 | 1×6 pen8, r2; Divine Burden | Отличный анти-танк |
| Retributor Heavy Bolter | 3 | Анти-пехота | P42 + 60R | 3R | 4×HP2.5, A8, M8, MV3 | 3×2 pen2, r2; Divine Burden | Хорош против пехоты |
| Mortifier | 3 | Меlee-шагоход | P42 + 60R | 3R | 1×HP24, A6, M8, MV3 | Melee pen8; Zealot; Berserk Killing Machine | Сильный мили; хрупкий |
| Hospitaller | 3 | Поддержка/город | P36 + 25E + 25R | 1E + 1R | 3×HP2.5, A8, M8, MV3 | Sacred Healing, foundCity, ClearTile, Endless Crusade | Ключевой саппорт/колонизатор |
| Techpriest Enginseer | 3 | Инженер/город | P36 + 20E + 20R | 1E + 1R | 3×HP3, A8, M10, MV3 | foundCity, ClearTile, blessings, Awaken the Machine, Strongpoint | Фортификации/город |
| Dominion | 4 | Анти-пехота | P42 + 60R | 3R | 4×HP3.75, A8, M8, MV3 | 1×1.8 pen1, r1; scout; Dominion Range | Хорош против пехоты в укрытии |
| Sister Repentia | 4 | Стеклянный мили | P42 + 30E + 30R | 1.5E + 1.5R | 4×HP4, A0, M8, MV3 | Melee pen6; Fleet; Fearless; Solace in Anguish | Очень высокий урон; очень хрупкая |
| Zephyrim | 5 | Джамп-мили | P42 + 60R | 3R | 5×HP3.5, A8, M8, MV3 | Melee pen7; jumpPack; HitAndRun | Хороший мили-фланг |
| Castigator | 5 | Танк | P48 + 80R | 4R | 1×HP36, A8, M8, MV4 | 1×10 pen6 + 3×2 + 3×2; cycleWeapon; Benediction | Сильный танк; доступен сразу T5 |
| Exorcist | 6 | Артиллерия | P54 + 120R | 6R | 1×HP30, A8, M8, MV4 | 3×8 pen6, r3; Laud Hailer; Benediction | Дальний анти-танк |
| Lightning Fighter | 6 | Авиация | P42 + 30E + 30R | 3E | 1×HP16, A7, M8, MV6 | 1×8 pen6 + 1×4 pen4; Flyer | Дешёвый истребитель |
| Celestian Sacresant | 7 | Тяжёлый мили | P48 + 80R | 4R | 3×HP7, A10, M10, MV3 | Melee pen6; Bodyguard; Keepers of the Faith; Sacresant Shield | Очень живучий; защита героев |
| Saint Celestine | 7 | Великий герой | P54 + 60E + 60R + 240I | 3E + 3R | 1×HP20, A10, M12, MV3 | Melee pen10; Miraculous Intervention, Beacon of Faith, Healing Tears, The Emperor's Vengeance | Уникальная; воскресает |
| Paragon Warsuit | 8 | Тяжёлая пехота | P54 + 120R | 6R | 2×HP16, A10, M10, MV3 | 1×6 pen8 + 2×3 pen2 + melee pen6; Paragon Warsuit; Endless Crusade | Очень эффективна; ядро поздней армии |
| Avenger Strike Fighter | 8 | Авиация | P54 + 60E + 60R | 4E | 1×HP24, A7, M8, MV5 | 10×3 pen4 + 1×8 pen6; Flyer; Strafing Run | Сильный против пехоты/техники |
| Cerastus Knight-Lancer | 10 | Супертяжёлый рыцарь | P66 + 240R | 12R | 1×HP72, A8, M12, MV3 | 6×4 pen6 + melee; Ion Gauntlet Shield; Lance of the Emperor | Очень сильный; дорогой |

### 12.5. Вера, чудеса и комбинации

- **Shield of Faith**: 17% invulnerable + witchfire reduction, пока юнит не Broken. `Vow of the Militant Order` (T9) сохраняет щит даже при Broken.
- **Oath of Faith**: −17% accuracy при Broken. Мораль критична.
- **MartyrSpirit/Martyrdom**: при смерти юнита соседние/все союзники получают снижение потерь морали (Avenging Zeal/Bloody Resolution).
- **Miracles** (влияние, глобально/радиус):
  - `Conviction of Faith` (20I): +2 armour и сброс кулдауна Acts of Faith.
  - `Miracle of Reignited Spirit` (20I): восстановить 99 морали (+10 HP с апгрейдом) цели и соседям.
  - `Warmachines Wrath` (10I): +production всем зданиям, производящим юнитов, на 1 ход.
  - `Chase the Profane` (30I): +2 movement, с апгрейдом HitAndRun.
  - `Miracle of Purifying Agony` (40I): +75% attacks, но self-damage каждый ход.
  - `Miracle of Divine Shielding` (40I): экстремальный invulnerable reduction, но −движение и −точность на 1 ход.
  - `Raging Fervour` (60I): +damage на 5 ходов.
  - `Sacral Vigor` (80I): Regeneration на 5 ходов.
  - `Purifying Recitations` (80I): +damage.
  - `NonMilitantMobilisation` (100I): +requisitions output.
  - `Vengeful Spirit` (20I): отражает часть урона.
- **Acts of Faith**: юнитовые способности, требуют высокой морали; Canoness/Dialogus/Imagifier/Simulacrum их поддерживают.
- Комбинации:
  - **Battle Sisters + Canoness/Imagifier/Dialogus** — баффы и мораль; Shield of Faith.
  - **Retributors + Divine Burden** — анти-танк.
  - **Dominions/Seraphim + flamers** — анти-пехота.
  - **Sister Repentia + Purifying Agony** — стеклянный, но огромный урон.
  - **Celestian Sacresants + Saint Celestine** — защита героя.
  - **Paragon Warsuits + Canoness** — поздний кулак.
  - **Exorcist/Castigator + Laud Hailer** — огневая поддержка.

### 12.6. План игры

- **Ранняя игра (T0–T3):** Battle Sisters + Arco/Seraphim; Heroes T1 — Imagifier/Dialogus; T2 Immolator/Celestian; T3 Canoness/Retributors/Mortifier/Hospitaller. Строить Requisitions/Energy/Research, Housing. Holy Sites T4.
- **Средняя игра (T4–T6):** Dominions/Sister Repentia; AdvancedInfantry/Vehicles T5 — Zephyrim/Castigator сразу; Exorcist/Lightning T6. Использовать Miracles для морали/защиты.
- **Поздняя игра (T7–T10):** Sacresants/Saint Celestine/Paragons/Avenger/Cerastus. Держать Shield of Faith (не Broken), использовать Divine Shielding в критический ход, Purifying Agony для burst.

### 12.7. Слабые места и флаги баланса

- **[XML] Miracle of Reignited Spirit** — 20 влияния, восстанавливает 99 морали (фактически полный сброс) цели и соседям. Это очень сильный анти-моральный инструмент; может обесценить моральные атаки.
- **[XML] Miracle of Divine Shielding** — 40 влияния, `invulnerableDamageReduction min=10.0` (вероятно, кап/100%), но запрещает движение и сильно снижает точность. Если reduction реально near-100%, это «кнопка бессмертия» на ход; тест.
- **[XML] Miracle of Purifying Agony** — +75% attacks за 40 влияния, но self-damage. С Sister Repentia/Paragons может быть слишком сильным burst.
- **[XML] Paragon Warsuit** — 2×HP16 A10 за 120R, с оружием pen8/pen2 и мили; очень эффективен на T8.
- **[XML] Celestian Sacresant** — 3×HP7 A10, Bodyguard/Keepers; защита героев может быть слишком сильной.
- **[XML] Shield of Faith** — 17% invuln, пока не Broken; с высокой моралью армия очень живуча. Oath of Faith наказывает Broken, но Miracle of Reignited Spirit легко возвращает мораль.
- **[XML] Один крупный город + энклейвы** — экспансия ограничена; на больших картах может отставать.
- **[XML] Нет дальнего анти-танка кроме Exorcist r3**; melta r1, flamers r1. Против артиллерии нужна агрессия/авиация.
- **[ТЕСТ] Divine Shielding**: реальный кап reduction, работает ли против способностей, можно ли комбинировать с другими reduction.
- **[ТЕСТ] Acts of Faith**: порог морали, кулдаун, складываются ли с Miracles.

**Итоговая оценка [ИНТЕРПРЕТАЦИЯ].** Sisters of Battle — «моральная» фракция с очень сильными чудесами и живучей пехотой при высокой морали. Главные риски — Miracle of Reignited Spirit/Divine Shielding могут быть слишком сильными, а Paragon Warsuits — слишком эффективными. На тестах проверить, не превращается ли армия в «Battle Sisters + чудеса» и не обесценивает ли Reignited Spirit моральные атаки.

---


## 13. Tau (AIO)

### 13.1. Идентичность и заявленный дизайн

Tau — «стрельба, дроны и поддержка». Заявленная механика: почти каждый юнит может разворачивать временных дронов; машины и битсьюты ставят support systems; Markerlight подсвечивает цели; влияние можно обменивать на ресурсы; уникальные здания повышают лояльность, дубликаты — снижают.

### 13.2. Экономика и экспансия

- Старт: 25 E/F/I, 50 руды; 1 Builder Drone + 2 Fire Warriors.
- Штаб: +6 E/F/O/I, +6 исследования, +17 лояльности, +6 населения.
- `A Shield For All`/`Many Mouths`/`Equal Under The Sky`: 60 влияния → 30 руды/еды/энергии. `Wisdom Shared` (T2): 60 → 30 research. `Proselytise` (T6): 80 → +1 population в городе.
- Уникальные здания в городе повышают лояльность, дубликаты — снижают (`UtopiaBonus`/`UtopiaBonus1`). Это поощряет «один экземпляр каждого здания» и наказывает спам.
- Экономика E/F/O/I; влияние — покупки, support systems, Markerlight, For the Greater Good, герои.
- `BuilderDrone` — колонизатор/ремонт/фортификации (Tidewall Gunrig). `Auxiliary` юниты — Kroot/Vespid.

### 13.3. Технологические окна

| Тир | Ключевые открытия | Значение |
|---:|---|---|
| 0 | Fire Warrior, Builder Drone, Infantry/Vehicles buildings | Базовая стрельба и экономика |
| 1 | Fire Warrior Breacher | Короткая дистанция/анти-укрытие |
| 2 | Cadre Fireblade, Ethereal, For the Greater Good, Gun Drone, Restorative Nanites, Seeker Missile | Герои и поддержка |
| 3 | Pathfinder, Krootox Rider, Devilfish, Camouflage/Velocity Tracker | Маркерлайты, транспорт, support |
| 4 | AdvancedInfantry, Crisis Battlesuit, Stealth Battlesuit, Krootox Rampager, Vectored Retro-Thrusters | **Пик:** Crisis сразу |
| 5 | AdvancedVehicles, Ghostkeel, Sky Ray, Mech Drones, Infantry/Auxiliary upgrades | Скиммеры и дроны |
| 6 | Broadside, Hammerhead, Razorshark, Automated Repair, Purchase Population | Анти-танк и авиация |
| 7 | Riptide, Sun Shark, Tidewall Gunrig, Tracer Rounds, For the Greater Good Bonus | Битсьюты и авиация |
| 8 | R'Varna, Blacksun Filter, Nova Reactor, City Tier 3, Stimulant Injector | Тяжёлый битсьют |
| 9 | Stormsurge, Advanced Targeting, Advanced upgrades, Utopia Bonus | Супертяжёлый битсьют |
| 10 | Tiger Shark, Hammer of Wrath | Супертяжёлая авиация |

### 13.4. Ростер и роли

| Юнит | Тир | Роль | Цена (P + ресурсы) | Содержание | Статы | Ключевое оружие/способности | Оценка |
|---|---:|---|---|---|---|---|---|
| Fire Warrior | 0 | Базовая стрелковая пехота | P30 + 15O + 15F | 1.5F | 5×HP2, A6, M6, MV3 | 2×2 pen1, r2; Markerlight; Bonding Knife; drones | Дешёвая стрельба; хрупкая |
| Builder Drone | 0 (старт)/3 | Колонизатор/инженер | P36 + 20E + 20O | 2O | 3×HP2, A6, M6, MV3 | foundCity, ClearTile, repair, Tidewall Gunrig | Обязателен для экспансии; производится с T3 |
| Fire Warrior Breacher | 1 | Короткая стрельба | P30 + 15O + 15F | 1.5F | 5×HP2.5, A6, M6, MV3 | 2×2 pen3, r1; Field Amplifier Relay | Хорош против укрытий |
| Cadre Fireblade | 2 | Герой-баффер | P36 + 20O + 20F + 80I | 1O + 1F | 1×HP14, A6, M10, MV3 | Markerlight, Volley Fire, Break Composure, Precise Shot, Drone Flood | Сильный баффер стрельбы |
| Kroot Hounds / Vespid Stingwings | 1 | Auxiliary | P30 + 15O + 15F / P36 + 20E + 20F | 0.75O + 0.75F / 1E + 1F | 6×HP3, A2, MV5 / 4×HP4, A5, MV4 | Melee / ranged; Infiltrate; Forest/Ruin Stalker | Дешёвые auxiliaries; хороши в укрытиях |
| Ethereal | 2 | Герой-саппорт | P36 + 20E + 20F + 80I | 1E + 1F | 1×HP16, A0, M12, MV3 | Ethereal Command, Summon My Guard, Calm of Tides, The Greater Good | Лечение/мораль/доп. действие |
| Pathfinder | 3 | Разведка/Markerlight | P42 + 30O + 30F | 3F | 4×HP3, A4, M6, MV3 | 2×5 pen3, r2; Markerlight; scout; drones | Ключевой маркерлайт |
| Krootox Rider | 3 | Меlee-монстр | P42 + 30O + 30F | 3F | 3×HP10, A4, M6, MV4 | 4×2 pen2 + melee pen3; Summon the Hounds | Хорош в лесу/руинах |
| Piranha | 1 | Быстрый скиммер | P36 + 20E + 20O | 1.5O | 1×HP16, A6, M10, MV5 | 1×6 pen8 + 2×2; jink; Seeker Missile | Дешёвый анти-танк/разведка |
| Tidewall Gunrig | 1 | Мобильная фортификация | P48 + 40E + 40O | 4O | 1×HP32, A6 | 1×12 pen8, r3; Transport; Mobile Defence Platform | Строится Builder Drone; situational |
| Devilfish | 3 | Транспорт | P42 + 30E + 30O | 3O | 1×HP30, A7, M10, MV4 | 4×3 pen3 + 2×2; Transport; Seeker Missile | Хороший транспорт |
| Commander | 4 | Герой-битсьют | P42 + 30E + 30O + 120I | 1.5E + 1.5O | 1×HP24, A8, M12, MV3 | 4×3 pen3 + 2×4 pen2; Montka/Kauyon/Rinyon/Ripyka; drones | Сильный баффер; 50% Hero DR |
| Crisis Battlesuit | 4 | Универсальный битсьют | P42 + 30O + 30F | 3F | 3×HP8, A8, M8, MV3 | 2×4 pen2 + 1×1.5; SupportSystems; drones | **Очень эффективен**; доступен сразу T4 |
| Stealth Battlesuit | 4 | Инфильтрация/анти-танк | P42 + 30O + 30F | 3F | 3×HP3, A8, M8, MV3 | 1×6 pen8, r2; Infiltrate; Stealth; Markerlight | Хорош против техники |
| Krootox Rampager | 4 | Меlee-берсерк | P42 + 30O + 30F | 3F | 3×HP10, A4, M6, MV4 | 2×1.5 + melee pen3; Rampager Charge; scout | Агрессивный мили |
| Ghostkeel | 5 | Битсьют-скиммер | P48 + 40E + 40O | 2E + 2O | 1×HP20, A8, M10, MV4 | 8×4 pen0 + 1×6 pen8; Holophoton; Ghostkeel Suite | Очень живучий против стрельбы |
| Sky Ray | 5 | Ракетный скиммер | P48 + 40E + 40O | 4O | 1×HP36, A7, M10, MV4 | 10×2 pen3, r3; Seeker Missile | Хорош против скоплений |
| Broadside | 6 | Анти-танк | P48 + 40O + 40F | 4F | 3×HP8, A10, M8, MV3 | 1×6 pen8 + 4×2 pen1, r3; SupportSystems | Очень эффективен; ядро |
| Hammerhead | 6 | Анти-танк | P48 + 40E + 40O | 4O | 1×HP36, A7, M10, MV4 | 1×10 pen8 + 4×3 pen3; Skimmer | Отличный анти-танк |
| Razorshark | 6 | Авиация | P42 + 30E + 30O | 3E | 1×HP24, A6, M6, MV6 | 4×4 pen2 + 4×3 pen3; Flyer | Хорош против пехоты/техники |
| Riptide | 7 | Тяжёлый битсьют | P54 + 60E + 60O | 3E + 3O | 1×HP30, A10, M10, MV3 | 5×4 pen3 + 1×8 pen6; Nova Reactor; SupportSystems | Очень крепкий; гибкий |
| Sun Shark | 7 | Бомбардировщик | P48 + 40E + 40O | 4E | 1×HP32, A8, M6, MV5 | 2×4 pen2 + bombs; Networked Markerlight | Поддержка/бомбы |
| R'Varna | 8 | Тяжёлый битсьют | P60 + 80E + 80O | 4E + 4O | 1×HP48, A10, M10, MV3 | 4×4 pen4, r3; Nova Reactor; Armour Hunter | Очень сильный анти-танк |
| Stormsurge | 9 | Супертяжёлый битсьют | P66 + 120E + 120O | 6E + 6O | 1×HP48, A8, M10, MV3 | 1×12 pen6 + 4×2 + 14×2 + 1×1.5; Stabilising Anchors | Огромный залп; стоячий |
| Tiger Shark | 10 | Супертяжёлая авиация | P72 + 160E + 160O | 16E | 1×HP72, A8, M10, MV5 | 3×4 + 2×4 + 4×3; Flyer; Networked Markerlight | Очень сильный; дорогой |
| Tidewall Gunrig | — | Фортификация | P48 + 40E + 40O | 4O | 1×HP32, A6 | 1×12 pen8, r3; Transport; Mobile Defence Platform | Мобильная пушка; situational |

### 13.5. Дроны, support systems и комбинации

- **DeployDrone**: временные дроны (Gun/Shield/Marker/Mech) с общим кулдауном; почти каждый юнит может их разворачивать. Это бесплатная (по ресурсам) поддержка, но ограничена кулдауном.
- **Support Systems** (устанавливаются на битсьюты/технику; 8 из 10 consume slots):
  - Restorative Nanites (лечение соседней пехоты), Camouflage (Infiltrate), Velocity Tracker (ПВО), Counterfire (overwatch accuracy), Vectored Retro-Thrusters (+move/ZoC), Tracer Rounds (Luminagen), Automated Repair (2HP/turn), Stimulant Injector (FNP), Advanced Targeting (+2 acc), Shield Generator (invuln).
- **Markerlight**: +accuracy и −ranged DR цели; заканчивается после атаки. Ключ к фокусировке.
- **For the Greater Good**: мораль цели → 0, кулдаун 3, стоимость зависит от силы. Сильный контроль.
- **Bonding Knife**: восстановление морали.
- **Nova Reactor** (Riptide/R'Varna): Nova Shield/Boost/Fire — выборочный бафф; проверить кулдаун/цену.
- Комбинации:
  - **Pathfinder/Cadre + Broadside/Hammerhead** — Markerlight + анти-танк.
  - **Crisis + Support Systems + Drones** — универсальный кулак.
  - **Ghostkeel + Holophoton** — танк против стрельбы.
  - **Riptide/R'Varna + Nova Shield** — живучий битсьют.
  - **Stormsurge + Stabilising Anchors + Markerlight** — стоячий залп.
  - **Ethereal + Fire Warriors** — мораль/доп. действие.

### 13.6. План игры

- **Ранняя игра (T0–T3):** Fire Warriors/Builder Drone; строить Food/Ore/Energy/Research. Взять Cadre/Ethereal T2, Pathfinder/Devilfish T3. Использовать Markerlight и дронов.
- **Средняя игра (T4–T6):** Crisis T4 (сразу), Stealth; AdvancedVehicles T5 — Ghostkeel/SkyRay; Broadside/Hammerhead T6. Ставить support systems; играть от стрельбы и маркерлайтов.
- **Поздняя игра (T7–T10):** Riptide/R'Varna/Stormsurge/Tiger Shark. Держать Markerlight/For the Greater Good, прикрывать битсьюты дронами.

### 13.7. Слабые места и флаги баланса

- **[XML] Crisis Battlesuit на T4** — 3×HP8 A8, 2×4 pen2 + 1×1.5, support systems, drones. Очень эффективен; возможно, лучший юнит фракции на своём тире.
- **[XML] Broadside на T6** — 3×HP8 A10, 1×6 pen8 + 4×2, support systems. Очень сильный анти-танк.
- **[XML] R'Varna на T8** — 48HP A10, 4×4 pen4, Nova Reactor, Armour Hunter (+75% vs vehicles/monsters). Очень эффективен; проверить, не слишком ли.
- **[XML] Stormsurge** — 48HP A8, 14×2 + 4×2 + 1×12; с Stabilising Anchors. Огромный залп; может быть слишком сильным против пехоты.
- **[XML] Support Systems** — 8 из 10 consume slots, 2 (Camouflage/Tracer) не consume; база 1–3 слота. Проверить, можно ли поставить 2 «бесплатных» + все платные.
- **[XML] Markerlight + For the Greater Good** — очень сильный контроль/фокус; For the Greater Good обнуляет мораль цели за влияние. Проверить стоимость/кап.
- **[XML] Tau в ближнем бою слабы** — только Kroot/Stomp; армия уязвима к мили-рашу (Orks/CSM/Daemons). Это здоровый контр-пик.
- **[XML] `MonstrousCreatures` и `Aircraft` здания отключены**; юниты доступны через AdvancedInfantry/Vehicles. UX-мусор.
- **[ТЕСТ] Дроны**: сколько живут, складываются ли с support systems, можно ли спамить.
- **[ТЕСТ] Nova Reactor**: цена/кулдаун, складывается ли с support systems.

**Итоговая оценка [ИНТЕРПРЕТАЦИЯ].** Tau — сильная стрелковая фракция с очень эффективными Crisis/Broadside/R'Varna и гибкими support systems. Главные риски — Crisis на T4 и R'Varna/Stormsurge могут быть слишком сильными, а Markerlight/For the Greater Good — слишком сильным контролем. На тестах проверить, не превращается ли армия в «Crisis + поддержка» и не слишком ли легко Tau убивают тяжёлые цели.

---


## 14. Tyranids (AIO)

### 14.1. Идентичность и заявленный дизайн

Tyranids — «рой и синапс»: дешёвая масса, монстры, биоадаптации, туннели и пожирание тайлов. Заявленная механика: Synapse-существа дают иммунитет к морали/инстинкту; вне синапса юниты теряют эффективность; биоадаптации настраивают юнитов; экономика только на биомассе; города маленькие, но их может быть много.

### 14.2. Экономика и экспансия

- Старт: 25 влияния; 1 Malanthrope + 3 Termagants. Нет энергии/еды/руды.
- Штаб: +9 биомассы, +9 влияния, +6 исследования, +17 лояльности, +6 населения. Нет E/F/O.
- `Biomass` building: 30 биомассы + P24 → +6 биомассы, содержание 1 влияния. `Research` — 30B → +6 research; `Influence` — 30B → +6 influence; `Housing` — 40B → +6 населения; `Loyalty` — 40B → +6 лояльности.
- `Malanthrope`: `ConsumeTile` — пожирает тайл, даёт биомассу, очищает; `foundCity`; `PreyAdaptation` — research за опыт. Это ключевой экономический юнит.
- `DeployBroodHive` (20B + 10I) — туннель; Trygon также строит Broodhive. `SubterraneanAssault` — телепорт между туннелями.
- Города маленькие (радиус 1), но их можно строить больше; `CityPopulationLimit1` (T6) и `CityPopulationLimit` (T3) увеличивают лимит.
- Экономика очень тесная: биомасса — единственный ресурс, и она же нужна на юнитов, здания, содержание и способности. Ошибка в строительстве может заморозить армию.

### 14.3. Технологические окна

| Тир | Ключевые открытия | Значение |
|---:|---|---|
| 0 | Termagant, Hormagaunt, Vehicles/Biomass/Research buildings | Дешёвая масса |
| 1 | Heroes building, Tyranid Prime, Gargoyle, Deploy BroodHive | Синапс-герой и туннели |
| 2 | Warrior, Tyrannocyte, Thropes building, Venomthrope | Синапс-пехота и транспорт |
| 3 | Genestealer, Hive Guard, Ravener, Venomthrope, Regeneration | Анти-танк и мили |
| 4 | AdvancedInfantry, Biovore, Lictor, Tervigon, Zoanthrope, Construction | Артиллерия, герой-мать, псайкеры |
| 5 | AdvancedVehicles, Carnifex, Corrosive Strikes, Toxin Sacs | **Пик:** Carnifex сразу |
| 6 | Haruspex, Adrenal Glands, Endless Swarm, Subterranean Assault 1 | Тяжёлый мили и туннели |
| 7 | Exocrine, Hive Crone, Hive Tyrant, Maleceptor, Greater Regeneration | Монстры и синапс |
| 8 | Harpy, Trygon, Tyrannofex, BioAdaptation Limit, Vampiric Symbiote | Тяжёлые монстры |
| 9 | LateGameUnits, Norn Emissary, Subterranean Assault 2 | Элитные монстры |
| 10 | Scythed Hierodule, Hammer of Wrath | Супертяжёлый монстр |

### 14.4. Ростер и роли

| Юнит | Тир | Роль | Цена (P + биомасса) | Содержание | Статы | Ключевое оружие/способности | Оценка |
|---|---:|---|---|---|---|---|---|
| Termagant | 0 | Масса/стрельба | P24 + 20B | 1B | 10×HP2, A2, M4, MV3 | 1×1.5 r2; InstinctiveBehaviour; BioAdaptations | Очень дешёвая масса; слабая броня |
| Hormagaunt | 0 | Масса/мили | P24 + 20B | 1B | 10×HP2, A2, M4, MV3 | Melee; Fleet; BoundingLeap; InstinctiveBehaviour | Дешёвый мили-рой |
| Tyranid Prime | 1 | Герой-синапс | P36 + 40B + 80I | 2B | 1×HP24, A8, M12, MV3 | 6×2 pen2 + melee; Synapse; Alpha Warrior; Exploit Weaknesses | Сильный баффер воинов |
| Gargoyle | 1 | Летающая масса | P30 + 20B | 1B | 8×HP2, A2, M4, MV4 | 1×1.5 r2 + melee 1.25; Skimmer; InstinctiveBehaviour | Дешёвый летающий скрин |
| Warrior | 2 | Синапс-пехота | P39 + 50B | 2.5B | 3×HP8, A6, M12, MV3 | 3×1.5 r2 + melee; Synapse; ShadowInTheWarp | Ядро синапса; хорош с Prime |
| Tyrannocyte | 2 | Транспорт-монстр | P36 + 40B | 2B | 1×HP24, A6, M6, MV3 | 1×1.5 r2; Transport; InstinctiveFire | Доставка пехоты |
| Genestealer | 3 | Меlee-элита | P36 + 40B | 2B | 6×HP3, A4, M10, MV3 | Melee pen4; Infiltrate; Fleet; FuriousCharge | Отличный мили; не affected Instinctive |
| Hive Guard | 3 | Анти-танк | P42 + 60B | 3B | 2×HP12, A6, M4, MV3 | 2×6 pen4, r2; InstinctiveBehaviour | Хороший анти-танк |
| Ravener | 3 | Быстрый мили | P42 + 60B | 3B | 3×HP9, A4, M4, MV4 | 3×2 pen3 + melee pen4; InstinctiveBehaviour | Быстрый; хорош для флангов |
| Venomthrope | 3 | Анти-пехота/аура | P42 + 60B | 3B | 3×HP8, A4, M4, MV3 | Melee/poison; SporeCloud; InstinctiveBehaviour | Защитная аура; хорош с роем |
| Biovore | 4 | Артиллерия | P42 + 60B | 3B | 3×HP7, A6, M4, MV3 | 1×1.5 pen3 r3; SporeMine; InstinctiveBehaviour | Барраж/мины; хрупкий |
| Lictor | 4 | Стелс-мили | P42 + 60B | 3B | 2×HP12, A4, M12, MV3 | Melee pen4; Infiltrate; Stealth; HuntersFromHyperspace | Хорош для убийства героев |
| Tervigon | 4 | Герой-мать | P48 + 80B + 160I | 4B | 1×HP40, A8, M12, MV3 | Synapse; LivingIncubator (Termagants); Broodmother's Guard; Brood Progenitor; Mass Incubation | Сильный саппорт роя |
| Zoanthrope | 4 | Псайкер-синапс | P48 + 80B | 4B | 2×HP9, A4, M12, MV3 | Synapse; Paroxysm; WarpField; psychic attacks | Контроль/анти-танк; хрупкий |
| Carnifex | 5 | Тяжёлый монстр | P48 + 80B | 4B | 1×HP40, A6, M6, MV3 | Melee + 1.5×3 r2; Living Battering Ram; InstinctiveBehaviour | Очень эффективен; ядро |
| Haruspex | 6 | Меlee-монстр | P48 + 80B | 4B | 1×HP28, A8, M6, MV3 | Melee pen; Rapacious Hunger; lifesteal | Живучий мили; хорош с Vampiric |
| Exocrine | 7 | Дальний монстр | P54 + 120B | 5B | 1×HP35, A6, M6, MV3 | 6×4 pen6, r2; Symbiotic Targeting | Отличный анти-танк; стоячий |
| Hive Crone | 7 | Авиация | P54 + 120B | 6B | 1×HP36, A8, M12, MV6 | Raking Strike; Flyer; anti-air | Хорош против авиации |
| Hive Tyrant | 7 | Герой-синапс | P54 + 120B + 240I | 3B | 1×HP30, A8, M12, MV4 | Synapse; ShadowInTheWarp; Overlord's Fury; Psychic Scream; Onslaught; Hive Commander | Очень сильный герой; летающий |
| Maleceptor | 7 | Псайкер-синапс | P54 + 120B | 6B | 1×HP36, A6, M12, MV3 | Synapse; DiffusionField; psychic; Fearless | Защитная аура; контроль |
| Harpy | 8 | Авиация | P48 + 80B | 4B | 1×HP36, A8, M10, MV5 | 1×8 pen2 + spore mines; Flyer | Бомбардировщик |
| Trygon | 8 | Меlee-монстр/туннели | P60 + 160B | 8B | 1×HP42, A8, M8, MV3 | Melee; ConstructTunnel; SubterraneanAssault | Туннельная угроза |
| Tyrannofex | 8 | Анти-танк | P60 + 160B | 8B | 1×HP42, A10, M8, MV3 | 4×10 pen6, r2; Fearless | Очень сильный анти-танк |
| Norn Emissary | 9 | Элитный монстр | P66 + 200B | 10B | 1×HP56, A8, M12, MV3 | Melee; Synapse; Singular Purpose; Unnatural Resilience | Очень живучий; убийца героев |
| Scythed Hierodule | 10 | Супертяжёлый монстр | P66 + 240B | 12B | 1×HP100, A8, M12, MV3 | Melee; Stomp; Agile; Gargantuan | Очень сильный; дорогой |
| Malanthrope | 0 | Синапс/экономика | P36 + 40B | 2B | 1×HP16, A4, M12, MV3 | Synapse; ConsumeTile; SporeCloud; foundCity; PreyAdaptation | Ключевой экономический юнит |

### 14.5. Synapse, биоадаптации и комбинации

- **Synapse**: Malanthrope, Warrior, Tyranid Prime, Tervigon, Hive Tyrant, Maleceptor, Zoanthrope, Norn Emissary. Дают иммунитет к морали/страху/инстинкту в радиусе. Вне синапса большинство юнитов имеют `InstinctiveBehaviour` — могут действовать неоптимально/терять мораль.
- **ShadowInTheWarp**: снижает мораль врагов каждый ход; у синапс-юнитов.
- **Bioadaptations** (бесплатные действия, но расходуют support slots; база 1–3, апгрейды +1, некоторые стоят 2):
  - Flesh Hooks (+melee attacks, move after attack), Enhanced Senses (+sight/ranged acc), Broodleech Hive (DoT/pinning, −HP), Regeneration (2HP/turn), Acidic Carapace (melee DR), Sporeburst Carapace (ranged DR aura), Toxin Sacs (melee damage vs infantry/monsters), Hunter-Worm Hive (+ranged acc), Corrosive Strikes (armor shred), Adrenal Glands (+1 move), Greater Regeneration (5HP/turn + max HP), Vampiric Symbiote (lifesteal/melee acc), Swollen Bio-Chambers (+1 range).
- **Tunnels**: DeployBroodHive/Trygon; SubterraneanAssault — быстрый переход.
- **ConsumeTile**: Malanthrope пожирает тайл, даёт биомассу; может лишить врага ресурсов/укрытий.
- Комбинации:
  - **Malanthrope + Tervigon + Termagants/Hormagaunts** — синапс-рой; Tervigon плодит Termagants, Malanthrope лечит/даёт биомассу.
  - **Hive Tyrant + Carnifex/Haruspex/Tyrannofex** — синапс-кулак монстров.
  - **Venomthrope/Malenthrope + SporeCloud** — защита роя от стрельбы.
  - **Genestealer/Lictor + Infiltrate** — убийство героев/тылов.
  - **Exocrine/Tyrannofex + Synapse** — анти-танк.
  - **Trygon + Tunnels + melee** — неожиданные удары.
  - **Bioadaptations**: Carnifex с Adrenal Glands/Corrosive Strikes/Toxin Sacs; Tyrannofex с Swollen Bio-Chambers/Enhanced Senses; Haruspex с Vampiric Symbiote.

### 14.6. План игры

- **Ранняя игра (T0–T3):** Termagants/Hormagaunts + Malanthrope; Tyranid Prime/Warrior T2; Genestealer/Hive Guard/Ravener T3. Строить Biomass/Research/Influence, Housing. Использовать ConsumeTile для биомассы; ставить туннели.
- **Средняя игра (T4–T6):** AdvancedInfantry T4 — Biovore/Lictor/Tervigon/Zoanthrope; AdvancedVehicles T5 — Carnifex сразу. Haruspex T6. Настроить биоадаптации; держать синапс.
- **Поздняя игра (T7–T10):** Exocrine/Hive Crone/Hive Tyrant/Maleceptor; Trygon/Tyrannofex/Harpy; Norn/Scythed Hierodule. Держать синапс-сеть, использовать туннели для давления.

### 14.7. Слабые места и флаги баланса

- **[XML] Экономика на биомассе очень тесная.** Termagant 20B, Warrior 50B, Carnifex 80B, Tyrannofex 160B, Scythed 240B. При +6 биомассы с здания и +9 с Штаба армия может застрять. Malanthrope/ConsumeTile — обязательны.
- **[XML] Termagant/Hormagaunt — 10 моделей за 20B.** Очень дешёвая масса; с Tervigon/Endless Swarm/адаптациями может быть слишком массовой.
- **[XML] Carnifex на T5** — 40HP A6 за 80B, мили + ranged; очень эффективен. С адаптациями (Adrenal/Corrosive/Toxin) может быть слишком сильным.
- **[XML] Tyrannofex** — 42HP A10, 4×10 pen6 за 160B; один из лучших анти-танков. Проверить, не слишком ли он эффективен по сравнению с Broadside/Doomsday Ark.
- **[XML] Norn Emissary** — 56HP A8, Synapse, Unnatural Resilience; T9. Очень живучий; может быть слишком сильным.
- **[XML] Scythed Hierodule** — 100HP A8 за 240B; супертяжёлый монстр. Сильный, но дорогой; проверить, окупается ли.
- **[XML] InstinctiveBehaviour** — если синапс выбит, армия теряет эффективность. Это здоровый контр-пик, но ИИ может плохо управлять.
- **[XML] `Aircraft` building отключён**; Harpy/HiveCrone доступны через AdvancedVehicles. `Doom`, `Neurolictor` не производятся. Мёртвый контент.
- **[ТЕСТ] Bioadaptations**: сколько слотов, складываются ли, можно ли менять, работают ли на монстров/технику.
- **[ТЕСТ] Synapse/InstinctiveBehaviour**: радиус, что именно происходит вне синапса, как это влияет на ИИ.
- **[ТЕСТ] ConsumeTile**: сколько биомассы даёт, можно ли пожирать тайлы с ресурсами/городами.

**Итоговая оценка [ИНТЕРПРЕТАЦИЯ].** Tyranids — фракция массы и монстров с самой тесной экономикой. Главные риски — Termagant/Hormagaunt-спам и Carnifex/Tyrannofex/Norn могут быть слишком эффективными, а экономика — слишком хрупкой. На тестах проверить, не является ли оптимальной стратегией «Malanthrope + ConsumeTile + спам Termagants + Tervigon» и не слишком ли сильны Carnifex/Tyrannofex.

---


## 15. Chaos Daemons (CDR)

### 15.1. Идентичность и заявленный дизайн

Chaos Daemons — гибридная фракция: культисты и Chaos Space Marines, четыре бога, Be'lakor и варп-территория. Заявленная механика: территории богов дают баффы союзникам и дебаффы врагам; марки и Loci усиливают выбранного бога; варп-путешествия; ривалри богов; экономика четырёх ресурсов.

### 15.2. Экономика и экспансия

- Старт: 25 E/F/I, 50 руды; 1 Chaos Cultist + 1 Chaos Space Marine + Be'lakor.
- Штаб: +6 E/F/O/I, +6 исследования, +17 лояльности, +6 населения.
- `Cult` (T0): Cultist/CSM/Havoc/DarkDisciple; `Heroes` (T1): Be'lakor/Chaos Lord/Warpsmith/Master of Possession; `Vehicles` (T1): Rhino/Maulerfiend/WarDog/Scullcannons; `Construction` (T4); `Loyalty` (T3; дорогое: P48+90O, +10 лояльности); `AdvancedVehicles` (T7): Heldrake/LandRaider/LordOfSkulls/SoulGrinders.
- Бог-здания (T2): `Khorne` (+3 руды, +1 влияния), `Nurgle` (+3 еды, +1 влияния), `Slaanesh` (+3 влияния, +1 лояльности), `Tzeentch` (+3 энергии, +1 исследования). Каждое производит своих демонов и даёт ресурс. Это ключ к экономике: специализация на богах даёт разные ресурсы.
- `EnergyConversion` (T1): 25 руды/еды → 20 энергии.
- Культисты: `foundCity`, `CultistSacrifice` (рост города), `Noctilith Crown`. `OurLivesForTheGods` (T9) — жертва даёт случайную мутацию CSM.
- Экономика сложная: 4 ресурса + влияние; юниты богов стоят свой ресурс (Khorne — руда, Nurgle — еда, Slaanesh — влияние, Tzeentch — энергия), плюс энергия/руда для CSM-юнитов.

### 15.3. Технологические окна

| Тир | Ключевые открытия | Значение |
|---:|---|---|
| 0 | Cult, Cultist, CSM, Rhino | Дешёвая масса/транспорт |
| 1 | Heroes, Vehicles, Be'lakor, Chaos Lord, Warpsmith, Rhino, EnergyConversion | Герои и транспорт |
| 2 | God buildings, Bloodletter/BlueHorror/Daemonette/Plaguebearer, FleshHound, PinkHorror, DarkDisciple, ExaltedPoxwalker, Warpsmith | **Пик:** доступ к богам |
| 3 | Heralds (Bloodmaster/Changecaster/Enrapturess/Bilepiper), Seeker, Havoc, Master of Possession, Loyalty | Герои богов и элита |
| 4 | Bloodcrusher, Skullcannons, Construction, Noctilith Crown, CityTier2 | Артиллерия/кавалерия |
| 5 | Flamer, Screamer, PlagueDrone, Maulerfiend, WarDog, WarpNexuses, DaemonicTerror, loci | Демон-движки и территория |
| 6 | BeastOfNurgle, BurningChariot, Mutant, CorruptRealspace, Extra armour, loci | Тяжёлые демоны |
| 7 | AdvancedVehicles, Greater Daemons (Bloodthirster/GUO/Keeper/LoC), WarpRift | **Главный пик:** великие демоны |
| 8 | LandRaider, SoulGrinders, LocusOfUnstoppableFury, WarpDominion, RiteOfUnholyPleasure | Тяжёлая техника |
| 9 | Ascensions (Khorne/Nurgle/Slaanesh/Tzeentch), OurLivesForTheGods, WarpSurge, LocusOfConjuration, SmokeLauncher | Усиление великих демонов |
| 10 | BelakorAscension, LocusOfDamnation, LordOfSkulls, LasDamage | Финальный пик |

### 15.4. Варп-территория: текущие правила

**Создание:**
- Любой юнит с меткой бога (и Undivided) может создать территорию своего бога: радиус 1, стоимость 2 ресурса бога, кулдаун 1, не тратит действие/движение, длительность 3 хода.
- Штаб: действие «mark» создаёт `City<god>` + `CityInfluence` в радиусе 1 (радиус 2 с `WarpNexuses`), длительность 3; повторное применение обновляет; очищает чужую территорию.
- Noctilith Crown: аналогичный пульс, но пропускает тайлы городской территории.
- `WarpRift` (60 влияния, кулдаун 5): создаёт временный портал + `Summon` на 3 хода; путешествие между Штабом/рифами/коронами.
- `WarpNexuses`/`WarpDominion` расширяют радиус территории городов/корон; `WarpSurge` (T9) убирает трату действия/движения на варп-путешествие.

**Эффекты территории (текущий XML):**

| Бог | Союзники на территории | Враги на территории | Соперник |
|---|---|---|---|
| Khorne | +10% attacks, +25% morale regeneration | +17% morale loss, −10% attacks | Slaanesh: +33% morale loss, −2 morale/turn |
| Nurgle | +1 armour, +0.1 healing | −1 armour, −0.1 healing | Tzeentch: +33% morale loss, −2 morale/turn |
| Tzeentch | +17% ranged DR, +10% ranged accuracy | −17% accuracy, −17% ranged DR | Nurgle: +33% morale loss, −2 morale/turn |
| Slaanesh | +17% melee DR, +10% damage | −1 movement, −10% damage | Khorne: +33% morale loss, −2 morale/turn |

Дополнительно:
- `CorruptRealspace` (T6): −25% всего содержания союзников на территории.
- `DaemonicTerror` (T5): враги на территории получают урон оружием каждый ход.

**Критически важная деталь [XML].** В условиях баффов территории есть альтернативы `<faction name="ChaosDaemons_MT"/>` и `<faction name="ChaosSpaceMarines"/>`. Это значит, что **любой юнит фракции Chaos Daemons (и союзные CSM) получает бафф любой территории, независимо от бога**. Сопернические дебаффы при этом привязаны к конкретному богу. Если это не задумано, территории фактически универсальны, и выбор бога влияет только на дебаффы соперников и доступ к юнитам.

**Ривалри.** Пары соперников в текущем XML: **Khorne ↔ Slaanesh** и **Nurgle ↔ Tzeentch** (не Khorne↔Tzeentch, как в старых заметках). Сопернические дебаффы — +33% потерь морали и −2 морали в ход.

### 15.5. Марки, Loci и Be'lakor

**Marks** (бесплатно, кулдаун 0, только Undivided, одна на юнит):
- Khorne: −3 armour, +25% attacks, +25% melee DR.
- Nurgle: +25% HP, −1 movement, +Regeneration.
- Slaanesh: −25% HP, +1 movement, +Harbringer of Lust.
- Tzeentch: +17% FNP, +SoulBlaze, +50% melee damage taken.

**Loci** (8 доктрин, 6 влияния, кулдаун 3 → 1 с `LocusOfDamnation`, 1 ход):
- Khorne: `UnstoppableFury` (+50% melee attacks vs targets >50% HP), `DiabolicalPurpose` (20% melee lifesteal).
- Nurgle: `FoetidRegeneration` (heal 6 HP), `PoxesUncounted` (+1 movement).
- Tzeentch: `Conjuration` (+2 accuracy if stationary), `Transmogrification` (20% lifesteal radius1).
- Slaanesh: `UnnaturalSwiftness` (+17% accuracy if moved), `DelicateEvisceration` (+2 armour pen if moved).
- `LocusOfDamnation` (T10) распространяет Loci на Undivided и снижает кулдаун до 1.

**Be'lakor** (стартовый, уникальный):
- Base: 24 HP, A8, M12, MV3, 33% Daemon DR, 25% Mantle of Shadows invuln.
- Растёт от первой технологии каждого тира 3/4/6/7/9/10: суммарно +12 HP, +1 armour, +1 melee pen, +1.5 melee damage (по текущим trait-файлам). Это **гораздо скромнее**, чем в старых заметках.
- Способности: `ShadowPact` (лечение союзника), `ShadowLegion` (движение/игнор overwatch), `DaemonicReinforcements` (случайные lesser daemons), `AntiFlyer`, `HammerOfWrath`, `WarpRiftTeleport`.
- Бесплатный старт + рост + уникальность — сильный, но не «бог войны».

### 15.6. Ростер: Undivided / CSM

| Юнит | Тир | Роль | Цена (P + ресурсы) | Содержание | Статы | Ключевое | Оценка |
|---|---:|---|---|---|---|---|---|
| Be'lakor | 0 (старт) | Уникальный герой | P60 (старт бесплатно) | 4E | 1×HP24, A8, M12, MV3 | ShadowPact, ShadowLegion, DaemonicReinforcements, AntiFlyer; 25% Mantle + 33% Daemon DR | Бесплатный стартовый герой; растёт от технологий |
| Chaos Cultist | 0 | Масса/колонизатор | P24 + 10E + 10F | 1F | 10×HP2, A2, M4, MV3 | foundCity, ClearTile, CultistSacrifice, Noctilith Crown | Дешёвая масса/экономика |
| Chaos Space Marine | 0 | Универсальная пехота | P36 + 20O + 20F | 2F | 5×HP3, A8, M8, MV3 | Marks, Icons, ChampionOfChaos | Ядро; марки меняют роль |
| Chaos Rhino | 0 | Транспорт | P30 + 40O | 2O | 1×HP20, A6, M10, MV4 | Transport, SelfRepair, DirgeCaster | Дешёвый транспорт |
| Chaos Lord | 2 | Герой | P42 + 30O + 30F + 120I | 1.5O + 1.5F | 1×HP18, A8, M12, MV3 | Ichor Blood, Worthy Offering, Dark Glory, Exalted Strike | Сильный герой |
| Warpsmith | 2 | Герой-техник | P42 + 30E + 30O + 120I | 1.5E + 1.5O | 1×HP18, A10, M12, MV3 | Master of Mechanisms, Shatter Defences, Infernal Industry | Ремонт/бафф техники |
| Master of Possession | 3 | Герой-псайкер | P42 + 30E + 30F + 120I | 1.5E + 1.5F | 1×HP18, A8, M12, MV3 | Sacrifice, Infernal Power, Possession, Incursion, Bind Horror | Призывы/поддержка |
| Havoc | 3 | Дальний огонь | P42 + 30O + 30F | 3F | 3×HP4, A8, M8, MV3 | 2×4 pen2, r3 | Хорош на дистанции |
| Dark Disciple | 2 | Поддержка | P36 + 20E + 20F | 0.75E + 0.75F | 7×HP2, A4, M6, MV3 | Deferred Absolution, Martyrdom; Tzeentch mark | Лечение/защита |
| Exalted Poxwalker | 2 | Живучая пехота | P30 + 15E + 15F | 0.75E + 0.75F | 7×HP3.5, A0, M6, MV4 | Skullsquirm Blight; Nurgle mark; Regeneration | Дешёвый и живучий |
| Mutant (Marked Spawn) | 6 | Меlee-спавн | P54 + 60E + 40F | 3E + 2F | 4×HP9, A7 | DeathWail; Tzeentch mark | Ситуативный |
| Maulerfiend | 5 | Меlee-движок | P48 + 80O | 4O | 1×HP36, A5, M10, MV4 | Melee pen6×2; Lasher Tendrils; Daemonforge | Дешёвый анти-танк |
| War Dog Stalker | 5 | Меlee-шагоход | P48 + 80O | 4O | 1×HP48, A8, M10, MV3 | Melee pen6 + 1×6 pen8 + 3×1.5; Hammer of Wrath | Очень живучий |
| Land Raider | 8 | Транспорт | P60 + 160O | 8O | 1×HP64, A10, M12, MV4 | 1×8 pen6 + 3×2 + 2×1.5; Transport | Очень крепкий |
| Heldrake | 7 | Авиация | P54 + 60E + 60O | 3E + 3O | 1×HP36, A8, M10, MV6 | 3×3 pen4 + melee; Flyer | Хорош против авиации |
| Lord of Skulls | 10 | Супертяжёлый | P66 + 120E + 120O | 6E + 6O | 1×HP120, A9, M10, MV3 | 12×2 pen4 + melee pen14; ItWillNotDie | Очень сильный; дорогой |

### 15.7. Ростер: Khorne

| Юнит | Тир | Роль | Цена (P + ресурсы) | Содержание | Статы | Ключевое | Оценка |
|---|---:|---|---|---|---|---|---|
| Bloodletter | 2 | Масса/мили | P36 + 20E + 20O | 1E + 1O | 8×HP2, A6, M8, MV3 | Melee pen2; HammerOfWrath; Khorne | Дешёвая мили-масса |
| Flesh Hound | 2 | Быстрый мили | P30 + 15E + 15O | 0.75E + 0.75O | 6×HP2.67, A4, M4, MV5 | Melee; Infiltrate; MoveThroughCover | Дешёвый быстрый скрин |
| Bloodmaster | 3 | Герой | P42 + 30E + 30O + 120I | 1.5E + 1.5O | 1×HP18, A7, M8, MV3 | BloodDuel, AltarOfSlaughter, SkullsBegetBlood, TheBloodMustFlow | Сильный мили-герой |
| Bloodcrusher | 4 | Кавалерия | P42 + 30E + 30O | 1.5E + 1.5O | 3×HP10, A8, M8, MV3 | Melee pen2/pen6; Fleet; FuriousCharge | Очень хорош в мили |
| Skullcannon of Khorne | 4 | Артиллерия | P42 + 60O | 3O | 1×HP24, A6, M8, MV3 | 1.6×8 pen4, r4; HammerOfWrath | Дальний урон; хорош |
| Bloodthirster | 7 | Великий демон | P54 + 60E + 60O + 240I | 3E + 3O | 1×HP30, A7, M12, MV3 | Melee pen4 (−33% strength); RageUnchained, GloryOfBattle, BloodTide, BloodLegion | Сильный, но axe снижает strength damage |
| Spawn of Khorne | 6 | Спавн | P54 + 60E + 40O | 3E + 2O | 4×HP9, A8 | DeathWail; Khorne | Ситуативный |

### 15.8. Ростер: Nurgle

| Юнит | Тир | Роль | Цена (P + ресурсы) | Содержание | Статы | Ключевое | Оценка |
|---|---:|---|---|---|---|---|---|
| Plaguebearer | 2 | Живучая масса | P36 + 20E + 20F | 1E + 1F | 8×HP3.5, A1, M8, MV3 | Melee pen2; Poisoned; Regeneration | Дешёвая живучая масса |
| Exalted Poxwalker | 2 | Живучая пехота | P30 + 15E + 15F | 0.75E + 0.75F | 7×HP3.5, A0 | Skullsquirm Blight; Nurgle mark | Очень дешёвый |
| Sloppity Bilepiper | 3 | Герой-саппорт | P42 + 30E + 30F + 120I | 1.5E + 1.5F | 1×HP16, A3, M8, MV3 | RancidVisitations, RustFever, FleshyAbundance, GiftOfDisease | Лечение/дебафф |
| Beast of Nurgle | 6 | Живучий монстр | P48 + 40E + 40F | 2E + 2F | 1×HP36, A2, M8, MV3 | Melee; GrotesqueRegeneration; Nurgle | Очень живучий; медленный |
| Plague Drone | 5 | Летающая кавалерия | P48 + 40E + 40F | 2E + 2F | 3×HP12, A2, M8, MV3 | Melee pen2; Skimmer; Regeneration | Мобильный; слабая броня |
| Skullcannon of Nurgle | 4 | Артиллерия | P42 + 40O + 20F | 2O + 1F | 1×HP24, A5, M8, MV3 | 2×2 pen4, r4; poison | Слабый урон; дешёвый |
| Great Unclean One | 7 | Великий демон | P54 + 60E + 60F + 240I | 3E + 3F | 1×HP59, A2, M12, MV3 | Nurgle's Rot, Shrivelling Pox, Fleshy Abundance, Creeping Blight, Plague Legion | Очень живучий; мили слабый (Bilesword −0.8 силы, ≈−20%) |
| Spawn of Nurgle | 6 | Спавн | P54 + 60E + 40F | 3E + 2F | 4×HP9, A7 | DeathWail; Nurgle | Ситуативный |

### 15.9. Ростер: Slaanesh

| Юнит | Тир | Роль | Цена (P + ресурсы) | Содержание | Статы | Ключевое | Оценка |
|---|---:|---|---|---|---|---|---|
| Daemonette | 2 | Быстрая мили-масса | P36 + 20E + 20I | 1E + 1I | 8×HP2, A4, M8, MV3 | Melee pen2; Fleet; HarbringerOfLust | Дешёвая быстрая мили |
| Seeker | 3 | Кавалерия | P42 + 30E + 30I | 1.5E + 1.5I | 5×HP6.67, A5, M8, MV4 | Melee pen2; Fleet; HarbringerOfLust | Быстрый фланг |
| Infernal Enrapturess | 3 | Герой-саппорт | P42 + 30E + 150I | 1.5E + 1.5I | 1×HP12, A5, M8, MV3 | SpellShreddingSymphony, MaestrosOfDiscordance, PainChorus, CentreOfAttention, DiscordantResilience | Сильный саппорт; очень хрупкий |
| Skullcannon of Slaanesh | 4 | Артиллерия | P42 + 40O + 20I | 2O + 1I | 1×HP24, A6, M8, MV3 | 6×2 pen4, r2; Fleet | Слабый урон для цены |
| Keeper of Secrets | 7 | Великий демон | P54 + 60E + 300I | 3E + 3I | 1×HP40, A3, M12, MV4 | DelightfulAgonies, CacophonicVoice, SoulGlutton, Phantasmagoria, LegionOfExcess | Сильный, но дорогой |
| Spawn of Slaanesh | 6 | Спавн | P54 + 60E + 40I | 3E + 2I | 4×HP9, A7 | DeathWail; Slaanesh | Ситуативный |

### 15.10. Ростер: Tzeentch

| Юнит | Тир | Роль | Цена (P + ресурсы) | Содержание | Статы | Ключевое | Оценка |
|---|---:|---|---|---|---|---|---|
| Blue Horror | 2 | Дешёвая стрельба | P24 + 20E | 1E | 8×HP2, A1, M6, MV3 | flameBreath; ScintillatingLegionShield; Brimstone on death | Очень дешёвый; хрупкий |
| Pink Horror | 2 | Стрельба/сплит | P36 + 40E | 2E | 4×HP2, A3, M8, MV3 | 1.5×3.4 pen5, r2; SplitHorrors; SoulBlaze | Хорош против техники; сплит |
| Changecaster | 3 | Герой-псайкер | P42 + 60E + 120I | 3E | 1×HP16, A5, M8, MV3 | MoltenBeam, WeaponCurse, SummonPinkHorrors, InfernalGateway; Scintillating | Сильный саппорт |
| Flamer | 5 | Огнемёт | P48 + 80E | 4E | 3×HP3, A6, M8, MV3 | 2×2 pen2, r1; SoulBlaze | Анти-пехота; хрупкий |
| Screamer | 5 | Летающий анти-танк | P48 + 80E | 4E | 5×HP2, A6, M8, MV4 | Melee pen4 +1; Flyer; Fleet | Хорош против техники |
| Burning Chariot | 6 | Скиммер | P54 + 100E | 5E | 2×HP14, A8, M8, MV4 | 1×8 pen8 + melee; cycleWeapon; Scintillating | Хороший анти-танк |
| Skullcannon of Tzeentch | 4 | Артиллерия/ПВО | P42 + 20E + 40O | 1E + 2O | 1×HP24, A6, M8, MV3 | 2×8 pen4, r3; Scintillating; SoulBlaze | Лучший вариант Skullcannon |
| Lord of Change | 7 | Великий демон | P54 + 120E + 240I | 6E | 1×HP20, A3, M12, MV4 | ArchitectOfDeception, BoonOfChange, TreasonOfTzeentch, WarpDetonation, ScintillatingLegion | Аура Scintillating Legion; очень хрупкий |
| Mutant (Marked Spawn) | 6 | Спавн | P54 + 60E + 40F | 3E + 2F | 4×HP9, A7 | DeathWail; Tzeentch | Ситуативный |

### 15.11. Великие демоны, Be'lakor и ривалри

- **Bloodthirster**: 30HP A7, 50% Greater Daemon invuln, 33% Daemon invuln, melee pen4 с −33% strength damage. Способности: Rage Unchained, Glory of Battle, Blood Tide, Blood Legion. Очень живучий, но урон ниже ожидаемого из-за axe.
- **Great Unclean One**: 59HP A2, 50% + 33% invuln, Regeneration, Nurgle's Rot/Shrivelling Pox/Fleshy Abundance/Creeping Blight. Очень живучий; мили слабый (Bilesword −0.8 силы, ≈−20%), но ауры/дебаффы сильные.
- **Keeper of Secrets**: 40HP A3, 50% + 33% invuln, WitstealerSword (+50% attacks, −50% strength), Delightful Agonies/Cacophonic Voice/Soul Glutton/Phantasmagoria. Быстрый; дорогой (300I).
- **Lord of Change**: 20HP A3, 50% + 33% invuln, Psyker, ScintillatingLegion aura radius5. Аура даёт всем союзникам в радиусе `ScintillatingLegion`: +17% ranged DR (для Tzeentch) и возможность получить +50% melee DR после первого полученного урона (через `ScintillatingLegionShield`). Это, вероятно, самая сильная поддержка в фракции.
- **Be'lakor**: 24HP A8, 25% Mantle invuln + 33% Daemon; растёт от технологий; бесплатный. Способности ShadowPact/ShadowLegion/DaemonicReinforcements.
- **Ривалри**: `DaemonicRivalry` и `DaemonHeroRivalry` в текущем XML **пустые** (нет модификаторов), хотя локализация обещает ×5/×10/×15 содержание при нескольких героях/великих демонах. Это значит, что анти-дезбол-механика, скорее всего, **не работает**. Если так, несколько великих демонов и героев можно собрать без штрафа — серьёзный балансный риск.

### 15.12. Комбинации и план игры

- **Моно-Кхорн**: Bloodletters/Bloodcrushers/Bloodthirster + Loci UnstoppableFury/DiabolicalPurpose + Khorne territory (+10% attacks). Очень агрессивно; слабо против стрельбы.
- **Моно-Нургл**: Plaguebearers/Beasts/PlagueDrones/GUO + Loci FoetidRegeneration/Poxes + Nurgle territory (+1 armour/healing). Очень живуче; медленно.
- **Моно-Слаанеш**: Daemonettes/Seekers/Keeper + Loci UnnaturalSwiftness/DelicateEvisceration + Slaanesh territory (+17% melee DR/+10% damage). Быстро; хрупко.
- **Моно-Тзинч**: Horrors/Flamers/Screamers/Chariot/LoC + Loci Conjuration/Transmogrification + Tzeentch territory (+17% ranged DR/+10% acc). Стрельба/контроль; хрупко.
- **Undivided/CSM**: Cultists/CSM/Havoc/Warpsmith/MoP/LandRaider/WarDog + marks; универсально.
- **Смешанные пары**: Khorne+Nurgle (урон+живучесть), Slaanesh+Tzeentch (скорость+стрельба) не имеют взаимных штрафов; Khorne+Slaanesh и Nurgle+Tzeentch — соперники (штрафы морали). Но из-за универсальных баффов территории смешанная армия всё равно получает баффы любой территории.
- **Warp Rift/Warp Surge**: мобильность; `WarpRift` 60I, `WarpSurge` T9 убирает трату действий. Позволяет перебрасывать армию между фронтами.
- **Noctilith Crown**: культисты строят короны; пульс территории; с `WarpNexuses` — узел варп-путешествий.
- **Be'lakor + Greater Daemons**: бесплатный Be'lakor + четыре великих демона (по одному каждого бога) + герои. Если ривалри не работает, это огромный deathball.

**План игры:**
- **Ранняя игра (T0–T3):** Cultists/CSM + Be'lakor; построить Cult/Heroes/Vehicles, затем бог-здание на T2. Выбрать 1–2 бога под ресурсы/юнитов. Использовать культистов для городов/жертв. Взять Heralds на T3.
- **Средняя игра (T4–T6):** Bloodcrusher/Skullcannons/Beasts/PlagueDrones/Maulerfiend/WarDog; строить территорию, Loci, Noctilith Crown. Начать давить территорией и дебаффами.
- **Поздняя игра (T7–T10):** Greater Daemons, LandRaider, SoulGrinders, LordOfSkulls; Ascensions, WarpSurge, LocusOfDamnation, BelakorAscension. Держать территорию, использовать ривалри (если работает) и Loci.

### 15.13. Слабые места и флаги баланса

- **[XML] Универсальные баффы территории.** Союзные баффы любой территории применяются ко всем юнитам ChaosDaemons/CSM, а не только к богу территории. Это либо баг, либо очень сильный дизайн; противоречит описанию «эффекты зависят от бога и принадлежности». Высокий приоритет проверки.
- **[XML] Ривалри не реализованы.** `DaemonicRivalry`/`DaemonHeroRivalry` — пустые traits, хотя тултип обещает штраф к содержанию. Если штраф не работает, deathball из великих демонов/героев безнаказан.
- **[XML] Lord of Change аура.** `ScintillatingLegion` radius5 даёт всем союзникам +17% ranged DR (Tzeentch) и постоянный +50% melee DR после первого урона через `ScintillatingLegionShield`. Это может быть самой сильной аурой в моде; проверить, сохраняется ли trait после смерти LoC.
- **[XML] Greater Daemon + Daemon invuln.** 50% + 33% invulnerable reduction (если складываются) делают великих демонов чрезвычайно живучими; если берётся максимум — 50%. Тест на стек.
- **[XML] Skullcannon варианты неравны.** Tzeentch: 2×8 pen4 r3 (16 урона) + anti-air; Khorne: 1.6×8 pen4 r4 (12.8); Slaanesh: 6×2 pen4 r2 (12); Nurgle: 2×2 pen4 r4 (4) + poison. Nurgle явно слабее по урону; Tzeentch — лучший.
- **[XML] Soul Grinder варианты неравны.** Tzeentch: 1×12 pen8 r3 (лучший анти-танк); Khorne: melee/4×6; Nurgle: 1×4 pen6 r3 (слабый); Slaanesh: много мелкого оружия. Slaanesh/Nurgle выглядят слабее.
- **[XML] Be'lakor рост скромный** ( +12 HP, +1 armour, +1 pen, +1.5 melee damage), но он бесплатный и уникальный. Не «имба» по числам, но очень эффективен по стоимости.
- **[XML] CSM-юниты в демоническом ростере имеют пустые имена/локализацию** (`ChaosDaemons_MT/ChaosSpaceMarine`, `ChaosLord`, `Warpsmith`, `LandRaider`, `Heldrake` и т.д.). Это UX-баг: в интерфейсе могут отображаться ключи/пустые строки.
- **[XML] `Loyalty` building дорогой** (P48+90O, 2 слота, +10), при HQ +17 — вероятно, переоценён.
- **[ТЕСТ] Территории**: можно ли заменять чужую территорию (в action есть `noFeature` на все территории и одновременно `removeFeature` — противоречие); сколько длится, обновляется ли HQ/короной, складываются ли баффы.
- **[ТЕСТ] Loci**: складываются ли две Loci одного бога, работают ли на Undivided до `LocusOfDamnation`, как считается кулдаун.
- **[ТЕСТ] Marks**: можно ли ставить марку на CSM/культистов, снимается ли Undivided, складывается ли с иконой.
- **[ТЕСТ] Warp Rift/WarpSurge**: сколько порталов можно иметь, как работает `Summon`, можно ли перебрасывать армию каждый ход.

**Итоговая оценка [ИНТЕРПРЕТАЦИЯ].** Chaos Daemons — самая сложная и потенциально самая сильная фракция: универсальные баффы территории, мощные великие демоны, аура Lord of Change и гибридный ростер. Но в текущем XML есть явные признаки недоделанности (пустые ривалри, универсальные баффы, пустая локализация CSM-юнитов). На тестах это надо проверить в первую очередь: если ривалри не работает, а баффы универсальны, фракция может доминировать в поздней игре.

---


## 16. Сквозной баланс: что выглядит сильным, что слабым, что сломано

Этот раздел — синтез по всем фракциям. Здесь нет «истины в последней инстанции»: это список гипотез, подкреплённых XML, которые нужно проверять в тестовых играх.

### 16.1. Глобальные экономические перекосы

1. **[XML] Лояльность +17 у Штаба.** Широкая экспансия почти безнаказанна. Фракции, которые могут быстро строить города/аутпосты (Orks, Tyranids, Necrons, Tau, CSM с культистами), выигрывают непропорционально. Это, вероятно, самое сильное глобальное изменение AIO.
2. **[XML] Продвинутые здания дают элиту без дополнительного апгрейда.** Tau (T4 Crisis), Tyranids (T4 Biovore/T5 Carnifex), CSM (T5 Rubric/Daemon Prince), Necrons (T5 Immortal/Wraith), SoB (T5 Zephyrim/Castigator), Eldar (T5 Wraithlord/Wave Serpent), Drukhari (T5 Hellion/Archon), Orks (T4 Warboss). Это делает «раш здания» доминирующей стратегией.
3. **[XML] Исследование сосредоточено в Штабе/Research.** Фракции, которые строят много производства и мало Research, могут отставать по тирам. AIO частично компенсирует это Штабом (+6), но не полностью.
4. **[XML] Ресурсная специализация.** Space Marines/SoB (реквизиции), Tyranids (биомасса), Necrons (руда/энергия), Daemons (4 ресурса) имеют разные экономические профили. Это хорошо для разнообразия, но затрудняет прямые сравнения «стоимость юнита».

### 16.2. Юниты, которые выглядят слишком сильными

| Юнит | Фракция | Почему | Уверенность |
|---|---|---|---|
| Terminators | Space Marines | 5×HP4 A10, power fist, 40R+40E, доступны сразу T7; дешевле/эффективнее Assault Terminators | Высокая [XML] |
| Meganobz | Orks | 3×HP8 A10, melee pen6×2 + 2×1.5 r1, 30O+30F, T5 | Высокая [XML] |
| Crisis Battlesuit | Tau | 3×HP8 A8, 2×4 pen2, support systems/drones, T4 | Высокая [XML] |
| Broadside Battlesuit | Tau | 3×HP8 A10, 1×6 pen8 + 4×2, support systems, T6 | Высокая [XML] |
| R'Varna | Tau | 48HP A10, 4×4 pen4, Nova, Armour Hunter (+75% vs vehicles/monsters), T8 | Средняя [XML] |
| Carnifex | Tyranids | 40HP A6, melee + ranged, 80B, T5 | Высокая [XML] |
| Tyrannofex | Tyranids | 42HP A10, 4×10 pen6, 160B, T8 | Высокая [XML] |
| Immortal | Necrons | 4×HP6 A8, 60E, T5, Reanimation | Высокая [XML] |
| Skorpekh Destroyer | Necrons | 5×HP8 A8, melee pen6, 80E, T7 | Высокая [XML] |
| Paragon Warsuit | Sisters | 2×HP16 A10, pen8/pen2/melee, 120R, T8 | Высокая [XML] |
| Keeper of Secrets / Bloodthirster / GUO | Daemons | 50%+33% invuln, strong abilities, 240–300I | Средняя [XML] |
| Lord of Change aura | Daemons | Radius5 +17% ranged DR + permanent +50% melee DR after damage | Высокая [XML] |

**Оговорка.** «Слишком сильный» здесь означает «выбивается из кривой по цене/статам», а не «непобедим». У каждого есть контр-пик: артиллерия, пробитие, мораль, мили-раш, авиация. Окончательный вывод — только после тестов.

### 16.3. Юниты/опции, которые выглядят слабыми или переоценёнными

| Юнит/опция | Фракция | Проблема | Уверенность |
|---|---|---|---|
| Thunderhawk Gunship | Space Marines | 40 HP при 160R+160E и содержании 8+8; ваниль 108 HP | Высокая [XML] |
| War Walker | Eldar | 3×HP16 A6 за 160 руды; хрупкий для цены | Средняя [XML] |
| Skullcannon of Nurgle | Daemons | 2×2 pen4 r4 (4 урона) за 40O+20F; слабее других вариантов | Высокая [XML] |
| Soul Grinder of Nurgle/Slaanesh | Daemons | Слабый урон/дорого по сравнению с Tzeentch/Khorne | Средняя [XML] |
| Loyalty building (CSM/Daemons) | CSM/Daemons | P48+90O, 2 слота, +10 лояльности; при HQ +17 почти не нужен | Средняя [XML] |
| Transcendent C'tan | Necrons | 20 HP за 100I; способности сильные, но выживаемость низкая | Средняя [XML] |
| Swooping Hawk | Eldar | Не производится | Высокая [XML] |
| Stompa | Orks | Не производится | Высокая [XML] |
| Death Cult Assassin | Sisters | Не производится | Высокая [XML] |
| Ophydian Destroyer | Necrons | Не производится | Высокая [XML] |
| Chaos Biker | CSM | Не производится | Высокая [XML] |

### 16.4. «Мёртвый» и недостижимый контент

**A. Здания, которые нельзя построить (requiredUpgrade без исследовательской позиции):**
- AstraMilitarum: `AdvancedInfantry`, `Psykers`, `Aircraft`, `Upgrades`.
- ChaosSpaceMarines: `Aircraft`.
- Drukhari: `Aircraft`.
- Eldar: `Aircraft`.
- SistersOfBattle: `Auxiliaries`.
- Tau: `MonstrousCreatures`, `Aircraft`.
- Tyranids: `Aircraft`.
- Orks: `AdvancedInfantry`, `Beasts` (не включены в Construction).
- SpaceMarines: `GeneseedBunker` — только квест, неresearch.

Во многих случаях юниты из этих зданий доступны через другие здания (например, Heldrake у CSM — через AdvancedVehicles; Lightning/Avenger у SoB — через AdvancedVehicles/AdvancedInfantry; Crisis у Tau — через AdvancedInfantry). Но `constructBuilding`-опции остаются и могут вводить игрока в заблуждение.

**B. Юниты без производства/призыва (статически):**
- SpaceMarines: `TacticalSpaceMarine1` (дешёвый дубликат), `AquilaMacroCannon`/`FortressOfRedemption` (deploy, не производство).
- AstraMilitarum: `Guardsman1`, `TempestusAquilon`.
- AdeptusMechanicus: `KnightDestrier`, `Headquarters1`.
- ChaosSpaceMarines: `ChaosBiker`, `SpawnOfKhorne/Nurgle/Slaanesh/Tzeentch` (призыв/мутация?), `NoctilithCrown` (строится культистом).
- Drukhari: `Wrack1` (не производится); `Wyche1` — производится, но является более дешёвым дублем Wyche.
- Eldar: `SwoopingHawk`.
- Necrons: `Warrior1`, `CanoptekScarab1`, `CanoptekSpyder1`, `OphydianDestroyer`, `Doom`, `GaussPylon`/`SmallGaussPylon` (строятся), `Headquarters1`.
- Orks: `Stompa`.
- Sisters: `DeathCultAssassin`.
- Tau: `FireWarrior1`, `FireWarriorBreacher1`, временные дроны, `KrootHound1`/`VespidStingwing1` (Heroes), `TidewallGunrig` (строится).
- Tyranids: `Doom`, `Neurolictor`, `SporeMine` (призыв).
- Daemons: `SpawnOfTzeentch` отсутствует (вместо него Mutant), `SummonedBlueHorror`/`WarpRift` (призыв), `NoctilithCrown` (строится).

**C. Проблемы локализации:**
- В CDR многие CSM-юниты (`ChaosDaemons_MT/ChaosSpaceMarine`, `ChaosLord`, `Warpsmith`, `LandRaider`, `Heldrake` и т.д.) не имеют английских имён/описаний; в интерфейсе могут отображаться пустые строки или ключи. Это не баланс, но важно для тестов.

### 16.5. Механики, которые могут ломать баланс

1. **Универсальные баффы территории демонов.** Любой юнит ChaosDaemons/CSM получает бафф любой территории. Если задумано «только своего бога», это баг; если задумано — территории слишком универсальны.
2. **Пустые ривалри демонов.** Тултип обещает штраф к содержанию, XML — пустые traits. Если штраф не работает, deathball великих демонов/героев безнаказан.
3. **Аура Lord of Change.** Radius5 +17% ranged DR + постоянный +50% melee DR после первого урона. Может быть самой сильной аурой в моде. В XML способность `ScintillatingLegion` добавляет trait в область **без условия «только союзники»** — есть риск, что trait получат и враги, а вместе с ним и доступ к `ScintillatingLegionShield` (+50% melee DR). Это P0-тест.
4. **Сложение invulnerable reduction.** Daemon 33% + Greater Daemon 50% + Mantle 25% + другие. Если складываются — великие демоны почти неубиваемы; если берётся максимум — 50%. Нужен тест.
5. **Tau support systems.** 8 из 10 consume slots, 2 — нет. Проверить, можно ли поставить «бесплатные» + все платные.
6. **SoB Divine Shielding.** `invulnerableDamageReduction min=10.0` (вероятно, 100%) на 1 ход за 40 влияния, но с запретом движения/атаки. Если реально 100% — это «кнопка бессмертия».
7. **SoB Reignited Spirit.** 99 морали за 20 влияния — полный сброс морали цели и соседям.
8. **CSM Marks/Icons.** Бесплатные постоянные марки + иконы; Khorne Berzerker + Icon of Wrath может быть слишком сильным.
9. **AdMech Power Surge/Canticles.** +66% ресурсов на тайле и скалирование гимнов до 10 юнитов; потенциально сильнейшая экономика/баффы.
10. **Ork Waaagh.** Снежный ком от боя; если влияние легко набирается, армия постоянно усилена; если нет — штраф. Тест на реальный баланс.
11. **Necron repair.** 25% HP за 10 влияния, с апгрейдами бесплатно по действию; может сделать армию почти неубиваемой.
12. **SM orbital deployment.** Все юниты могут десантироваться за влияние; с TeleportHomer/LocatorBeacon — бесплатно по действиям. Потенциально сильный альфа-страйк.

### 16.6. Таймлайн силовых пиков

| Тир | Кто получает главный пик | Что именно |
|---:|---|---|
| 2 | Chaos Daemons | Бог-здания и lesser daemons; Be'lakor |
| 3 | Astra Militarum, CSM, Necrons | Heroes/артиллерия/анти-танк |
| 4 | Tau, Tyranids, Astra Militarum, Orks | Crisis (Tau), Biovore (Tyranids), Basilisk (AM), Warboss (Orks) |
| 5 | CSM, Necrons, SoB, Eldar, Drukhari, AdMech, SM, Orks, Tyranids | Advanced-здания и элита без апгрейда |
| 6 | Tau, Eldar, Necrons, Tyranids | Broadside/Hammerhead, FirePrism/Warlock, Doomsday Ark, Haruspex |
| 7 | SM, Daemons, Eldar, SoB, CSM, Necrons | Terminators, Greater Daemons, Avatar, Saint Celestine, Chaos Terminators, Doom Scythe |
| 8 | Necrons, Tau, SoB, Eldar, CSM, Daemons | Monolith/Obelisk, R'Varna, Paragons, Wraithknight, LandRaider/Obliterators, SoulGrinders |
| 9 | Orks, Tau, Tyranids, Daemons | Wazbom, Stormsurge, Norn, Ascensions/WarpSurge |
| 10 | SM, Orks, Eldar, SoB, CSM, Necrons, Daemons | Thunderhawk, Gargantuan, Scorpion, Cerastus, BrassScorpion, Seraptek/Tesseract, LordOfSkulls |

**Вывод [ИНТЕРПРЕТАЦИЯ].** Наиболее опасные окна — T4–T5 (Tau/Tyranids/Orks/CSM/Necrons/SoB/Eldar) и T7 (SM/Daemons). Фракции, которые «взрываются» позже (Necrons T8, Tau T8–T9, Orks T9–T10), могут не дожить до своего пика против ранних aggro-фракций.

### 16.7. Командные синергии (для тестов в командах)

Это гипотезы [ИНТЕРПРЕТАЦИЯ], требующие проверки:
- **Space Marines + Sisters of Battle**: доктрины/чудеса + живучая пехота; SoB закрывает мораль, SM — элиту.
- **Tau + Astra Militarum**: Markerlight + артиллерия/танки; Tau даёт точность/контроль, AM — массу и барраж.
- **Necrons + любой техника-фракция**: ремонт/телепорт/экраны; Necron-ремонт может поддерживать союзные машины? (проверить, работает ли на союзников).
- **Chaos Daemons + Chaos Space Marines**: общие марки/территория/CSM-юниты; если территории баффают CSM, это очень сильный союз.
- **Orks + Tyranids**: двойной мили-рой; но обе фракции голодны по ресурсам/морали.
- **Eldar + Drukhari**: скорость/ворота/альфа-страйк; но обе хрупкие.

### 16.8. Что важно для ИИ

- **Активные способности.** Eldar, Tau, SoB, AdMech, Daemons имеют много активных кнопок; ИИ может их не использовать, что даёт человеку преимущество.
- **Территории демонов.** ИИ должен ставить/обновлять территорию, использовать Loci, не собирать всех героев в один стек (если ривалри заработает).
- **Марки/иконы CSM.** ИИ должен выбирать правильные марки под юнит; иначе он будет слабее.
- **Поддержка Tau.** ИИ должен ставить support systems и использовать дронов; иначе битсьюты теряют половину силы.
- **Биоадаптации Tyranids.** ИИ должен выбирать адаптации под роль; иначе рой слабее.
- **Waaagh Orks.** ИИ должен постоянно атаковать, иначе теряет влияние и получает Animosity.

---

## 17. Неподтверждённое и требующее тестов

Ниже — список того, что нельзя доказать только XML. Приоритеты: **P0** — может радикально менять баланс; **P1** — важно для понимания фракции; **P2** — полировка/UX.

### 17.1. P0 — механики, которые могут ломать баланс

| ID | Что проверить | Как проверить | Почему важно |
|---|---|---|---|
| T1 | Универсальность баффов территории демонов | Поставить Khorne-территорию, поставить на неё Nurgle-юнита и CSM-юнита; проверить, получают ли они +10% attacks | Если да — территории универсальны, выбор бога почти не ограничивает баффы |
| T2 | Работа ривалри демонов | Собрать 2/3/4 героев или великих демонов; проверить содержание | Тултип обещает ×5/×10/×15; XML пустой |
| T3 | Сложение invulnerable reduction | Daemon + Greater Daemon + Mantle; ударить оружием без пробития и с пробитием | Определяет, насколько демоны сильны |
| T4 | Аура Lord of Change | Поставить LoC рядом с армией и с врагом, получить урон, проверить +50% melee DR; убить LoC, проверить, сохраняется ли; проверить, получают ли trait враги | Потенциально сильнейшая аура; в XML нет условия «только союзники» |
| T5 | Tau support systems | Поставить все 10 систем на один битсьют с 3 слотами | 2 системы не consume slots; проверить, можно ли stack |
| T6 | SoB Divine Shielding | Применить на юнит, атаковать; проверить реальный % reduction | `min=10.0` может быть near-100% |
| T7 | SoB Reignited Spirit | Проверить, восстанавливает ли 99 морали и +10 HP; складывается ли с другими | Может обесценить моральные атаки |
| T8 | CSM Marks/Icons | Проверить, складываются ли mark + icon + другие баффы; можно ли менять mark | Определяет силу Berzerkers/Noise Marines |
| T9 | AdMech Power Surge/Canticles | Проверить +66% ресурсов, скалирование гимнов до 10 юнитов | Потенциально сильнейшая экономика/баффы |
| T10 | Ork Waaagh/Animosity | Проверить пороги влияния, скорость набора, штраф | Определяет, насколько Orks снежный ком |
| T11 | Necron repair/reanimation | Проверить складывание LivingMetal/Reanimation/NecrodermisRepair | Может сделать армию неубиваемой |
| T12 | SM orbital deployment | Проверить TeleportHomer/LocatorBeacon, несколько десантов за ход | Потенциально сильный альфа-страйк |

### 17.2. P1 — важные взаимодействия

| ID | Что проверить | Почему |
|---|---|---|
| T13 | Территории: замена чужой территории | В action есть `noFeature` на все территории и `removeFeature` — противоречие |
| T14 | Территории: длительность/обновление | Duration3; HQ/корона/юниты обновляют; сколько реально держится |
| T15 | Loci: стакинг, Undivided, кулдаун | 8 доктрин; `LocusOfDamnation` меняет правила |
| T16 | Be'lakor: рост, способности, смерть | Бесплатный герой; проверить реальные бонусы |
| T17 | Greater Daemons: abilities, axe/sword damage | Axe −33% strength, Bilesword −0.8 (≈−20%), Witstealer −50%; проверить фактический урон |
| T18 | Skullcannon/SoulGrinder варианты | Сравнить урон/цену в бою |
| T19 | CSM Boons of Chaos | Частота, типы, стакинг, превращения |
| T20 | Astra commands | Стакинг 5 приказов, радиус, работает ли Take Aim на артиллерию |
| T21 | Astra city edicts | Стакинг, влияние на аутпосты, округление |
| T22 | SoB Acts of Faith | Порог морали, кулдаун, стакинг с Miracles |
| T23 | Eldar BattleFocus/LinkedFire | Движение после атаки, стакинг Fire Prism |
| T24 | Drukhari combat drugs/WeaponRacks | Стакинг Enhanced Drugs, twin-linked десанта |
| T25 | Tyranid bioadaptations/Synapse | Слоты, стакинг, радиус синапса, InstinctiveBehaviour |
| T26 | Tau Markerlight/ForTheGreaterGood | Стоимость, кап, длительность |
| T27 | AdMech MonolithicBuildings | Как считается бонус/штраф, влияние на аутпосты |
| T28 | Ork Fungus | Food/heal, стакинг, постоянные грибы |
| T29 | Space Marine Fortress of Redemption | Сколько ресурсов собирает, можно ли ставить на outposts |
| T30 | Hero duplicate cost | Удваивается ли стоимость, округление |

### 17.3. P2 — полировка и UX

- Проверить, отображаются ли имена CSM-юнитов в CDR (пустая локализация).
- Проверить, видны ли отключённые здания (Astra/Psykers/Aircraft и т.д.) в интерфейсе.
- Проверить, не появляются ли `*1`-дубликаты в случайных событиях/квестах.
- Проверить, не ломается ли ИИ при выборе марок/икон/адаптаций.
- Проверить, не переполняется ли интерфейс способностями (у демонов по 5–8 действий на юнит).

---

## 18. Приложение: метод, формулы и ограничения

### 18.1. Как собирались данные

- Все XML AIO/CDR разбирались как слои: `ORIGINAL VANILLA FILES/World` → `AIO/Data/World` → `CDR/Data/World` (для демонов). Файл с более высокого слоя заменяет файл с более низкого; `.xml.ext` — расширения, а не замена.
- Для каждого юнита собирались: `group size`, HP, armour, morale, movement, стоимости, содержание, оружие (с разрешением через слои), действия, traits.
- Для каждого здания: стоимости, содержание, выходы, производственные действия, requiredUpgrade.
- Для каждого апгрейда: `position` (тир). Если `position` отсутствует, апгрейд считается скрытым/неresearch; если он при этом требуется для здания — здание помечалось как потенциально недостижимое.
- Локализация использовалась для имён/описаний; при конфликте приоритет у XML.

### 18.2. Формулы для грубых оценок

- **eHP (без учёта пробития/способностей):**
  `eHP ≈ HP × group_size / (1 − 0.083 × min(armour, 10))`
- **Урон по броне:**
  `damage × (1 − 0.083 × max(0, min(armour_target, 10) − penetration))`
- **Индекс силы (очень грубый):**
  `eHP × damage_vs_armour4 / resource_cost² × 100`
  Не учитывает способности, мораль, скорость, радиус, AOE, статусы. Использовался только как вспомогательный сигнал, не как окончательный вывод.

### 18.3. Ограничения

- Не учитывались: точность (кроме относительных сравнений), укрытия, overwatch, мораль в бою, уровень героев, предметы, случайные Boons, территории, ауры, статусы (яд/горение/подавление), AOE, транспорт, способности, ИИ.
- Стоимости в разных ресурсах не приводятся к одному эквиваленту; сравнение «цена/эффект» между фракциями с разными ресурсами приблизительное.
- Некоторые юниты могут быть недостижимы не потому, что их нет в XML, а потому что их выдаёт квест/событие/призыв; это помечено как «не производится статически», а не «абсолютно недоступно».
- Локализация может отставать от XML; описания способностей могут не совпадать с фактическими числами.
- Поведение ИИ не проверялось.

### 18.4. Ключевые файлы для дальнейшей проверки

| Тема | Файлы |
|---|---|
| Фракции, старт, действия | `Data/World/Factions/*.xml` |
| Юниты | `Data/World/Units/<Faction>/*.xml` |
| Здания и строительство | `Data/World/Buildings/<Faction>/*.xml`, `Construction.xml` |
| Апгрейды/тиры | `Data/World/Upgrades/<Faction>/*.xml` |
| Черты/способности | `Data/World/Traits/**` |
| Оружие | `Data/World/Weapons/**`, `ORIGINAL VANILLA FILES/World/Weapons/*.xml` |
| Локализация | `Data/Core/Languages/English/*.xml` |
| Демонические территории | `CDR/Data/World/Traits/ChaosDaemons_MT/WarpTerritory/*.xml`, `Features/ChaosDaemons_MT/WarpTerritory/*.xml` |
| Демонические ривалри | `CDR/Data/World/Traits/ChaosDaemons_MT/DaemonicRivalry.xml`, `DaemonHeroRivalry.xml` |
| Tau support systems | `Data/World/Factions/Tau.xml`, `Data/World/Traits/Tau/*.xml`, vanilla `Traits/Tau/SupportSystems.xml` |
| Sisters miracles | `Data/World/Factions/SistersOfBattle.xml`, `Data/World/Traits/SistersOfBattle/*.xml` |

### 18.5. Глоссарий

- **AIO** — `Faction Reworks All-In-One Fixed + Eradication Integrated`.
- **CDR** — `Chaos Demons Faction Rework [FRAIO Integration]`.
- **P** — `productionCost`, очередь производства, не ресурс.
- **R/E/O/F/I/B** — requisitions/energy/ore/food/influence/biomass.
- **eHP** — эффективное HP с учётом брони (грубо).
- **DR** — damage reduction.
- **FNP** — feel no pain (снижение урона).
- **Locus** — доктрина бога у демонов.
- **Territory** — варп-территория демонов.

---

## 19. Итоговое резюме для тестовой группы

1. **Сначала проверить P0-механики демонов** (T1–T4): универсальность территорий, ривалри, сложение invuln, аура Lord of Change. Это может радикально изменить вывод о силе фракции.
2. **Затем — самые эффективные юниты** (Terminators, Meganobz, Crisis/Broadside/R'Varna, Carnifex/Tyrannofex, Immortal/Skorpekh, Paragons). Сравнить их с аналогами других фракций на тех же тирах.
3. **Проверить экономические перекосы**: +17 лояльности, Power Surge, Canticles, Astra edicts, Necron repair, Tyranid biomass, Ork Waaagh.
4. **Проверить «кнопки»**: SoB Divine Shielding/Reignited Spirit, CSM marks/icons, Tau support systems, AdMech Canticles, Eldar BattleFocus, Drukhari drugs.
5. **Проверить мёртвый контент и UX**: отключённые здания, `*1`-дубликаты, пустая локализация CSM-юнитов в CDR.
6. **Проверить ИИ**: использует ли он территории, Loci, марки, support systems, биоадаптации, приказы. Если нет — баланс «человек против ИИ» будет сильно перекошен.

**Главный вывод.** AIO — не «косметический» ребаланс: это глубокая переделка экономики (лояльность, исследования, продвинутые здания), героев (HP/DR), ресурсных моделей и множества юнитов. CDR — самая сложная и потенциально самая сильная фракция, но с явными признаками недоделанности. Основные риски — не отдельные «имба-юниты», а системные механики: универсальные территории, пустые ривалри, сложение invulnerable reduction и массовые бесплатные баффы (марки/иконы, support systems, биоадаптации). Именно их нужно проверить в первую очередь.

---

*Документ подготовлен по текущим XML AIO/CDR и локализации. Файлы модов не изменялись. Все спорные места помечены [ТЕСТ] или [ИНТЕРПРЕТАЦИЯ].*

