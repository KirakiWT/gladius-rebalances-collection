# Gladius 1.19 — как играть за 12 фракций и что проверять в балансе

Статический разбор на 12 декабря 2026 года. [Срез исходных данных ab16de8](https://github.com/KirakiWT/gladius-rebalances-collection/tree/ab16de8f62ef5a6e2a63a51bc6f60de1139ca3cf). Включены **Faction Reworks All-In-One Fixed + Eradication Integrated** (AIO) и **Chaos Demons Faction Rework [FRAIO Integration]** (мод Chaos Demons, выше AIO). Основа — **ORIGINAL VANILLA FILES**. Остальные пакеты исключены. Игровые партии для этого обзора не проводились.

## 1. Карта решений

Выберите фракцию. В начале главы указано, с кем вы начинаете партию, кого стоит нанять и что проверить в первом бою. Ниже найдите отряд по названию из русской версии игры. Для подготовки матча откройте [сценарии противостояний](#противостояния).

| Фракция | Кого сочетать в начале партии | Что проверить |
|---|---|---|
| [Космодесант](#космодесант) | Тактическое отделение и скауты | Сколько выстрелов успели сделать опустошители до того, как пришлось отойти? |
| [Астра Милитарум](#астра-милитарум) | Гвардейцы и отделение тяжёлого оружия | Успевает ли противник обойти гвардейцев и добраться до артиллерии? |
| [Адептус Механикус](#адептус-механикус) | Авангард скитариев и железоходы | Сколько дополнительных залпов даёт железоходам преимущество в дальности? |
| [Космодесант Хаоса](#космодесант-хаоса) | Культисты и космодесантники Хаоса | Когда шумодесантники выгоднее разорителей, несмотря на меньшую дальность? |
| [Друкхари](#друкхари) | Кабалиты и ведьмы | Сколько отрядов успевает вернуться после налёта до подхода подкреплений? |
| [Эльдары](#эльдары) | Стражники и странники | Окупается ли доставка драконов по сравнению с огнём жнецов издалека? |
| [Некроны](#некроны) | Воины некронов и каноптековые пауки | Сколько бойцов успевает восстановиться между атаками противника? |
| [Орки](#орки) | Парни и айболила | На каком ходу армия начинает тратить накопленное влияние? |
| [Сёстры битвы](#сёстры-битвы) | Сёстры битвы и госпитальерки | Как меняются потери противника, если стрелкам приходится двигаться перед залпом? |
| [Тау](#тау) | Воины Огня и следопыты | Кто успевает первым вступить в бой с учётом времени строительства? |
| [Тираниды](#тираниды) | Термаганты и малантроп | Сколько действий теряет рой после гибели ближайшего носителя синапса? |
| [Демоны Хаоса](#демоны-хаоса) | Бе’лакор и космодесантники Хаоса | Как меняется расход энергии после найма второго героя и после его гибели? |

**Как читать список войск.** Уровень показывает, когда открывается обычный наём. Ноль означает, что прямого требования исследования нет. Полученный на старте отряд иногда доступен гораздо раньше. Цена указана за весь отряд, без содержания. «Рекв.» означает реквизиции, «эн.» — энергию, «биом.» — биомассу. Если название постройки отсутствует в доступном переводе, указано её назначение.

**Что записать в партии.** Отметьте ход заказа, первый ход атаки и потери после ответного огня. Если ожидание ресурсов заняло больше времени, чем обучение, запишите, чего именно не хватило. Отделяйте наблюдения в партии от рекомендаций в таблицах.

[Расчёты и экономика](#2-как-читать-таблицы) · [Поздняя игра](#когда-отложить-последний-заказ) · [Журнал испытаний](#что-нельзя-установить-по-файлам)

## Космодесант

**На старте** — 2 × Тактическое отделение.

Оставьте одно отделение в проходе, а второе отправьте вслед за разведчиками. Если скауты обнаружили технику, поставьте за пехотой опустошителей. Против многочисленной пехоты на четвёртом уровне берите заступников, против тяжёлой брони на пятом — изничтожителей.

**Вопрос для теста.** Сколько выстрелов успели сделать опустошители до того, как пришлось отойти?

| Уровень | Отряд | Как использовать | Где нанять | Цена |
|---|---|---|---|---|
| 0 | **Тактическое отделение** | Поставьте отделение между врагом и скаутами. Удерживайте проход, пока скауты открывают обзор | Апотекарион | 40 рекв. |
| 1 | **Капитан** | Перехватите пехоту, прорвавшуюся к стрелкам. Отведите раненого капитана к апотекарию | Реклюзиам | 30 рекв., 30 эн., 120 влияния |
| 1 | **Скауты** | Найдите цели для артиллерии и заминируйте путь к её позиции | Апотекарион | 40 рекв. |
| 1 | **Скауты-мотоциклисты** | Занимайте фланг раньше пешей линии | Арсенал | 40 рекв. |
| 2 | **Апотекарий** | Отведите раненую пехоту за передовую и вылечите её перед следующим боем | Реклюзиам | 20 рекв., 20 эн. |
| 2 | **Капеллан** | Перед штурмом соберите пехоту рядом с капелланом, чтобы поддержать её боевой дух | Реклюзиам | 30 рекв., 30 эн., 120 влияния |
| 2 | **Лэндспидеры** | Обойдите передовую и добейте повреждённую машину | Штурмовые площадки | 20 рекв., 20 эн. |
| 2 | **Секач** | Подвезите пехоту под прикрытием собственной стрельбы | Арсенал | 40 рекв. |
| 3 | **Штурмовики Космодесанта** | Перепрыгните через первую линию и атакуйте артиллерию | Штурмовые площадки | 30 рекв., 30 эн. |
| 3 | **Опустошители Космодесанта** | Поставьте за тактическим отделением. Стреляйте по технике с трёх клеток, по возможности без движения | Апотекарион | 60 рекв. |
| 3 | **Охотник** | Оставьте рядом с артиллерией для перехвата самолётов | Арсенал | 60 рекв. |
| 3 | **Библиарий** | Сопровождайте штурмовиков и применяйте психосилы на участке прорыва | Реклюзиам | 30 рекв., 30 эн., 120 влияния |
| 3 | **МВХ «Захватчик» примарисов** | Догоняйте отступающих вместе с байками | Арсенал | 60 рекв. |
| 3 | **Пушка Громобой** | Обстреливайте пехоту, которая скучилась за передовыми отрядами | Реклюзиам | 30 рекв., 30 эн. |
| 4 | **Дредноут** | Принимайте контратаку вместо стрелков | Штурмовые площадки | 30 рекв., 30 эн. |
| 4 | **Примарисы-агрессоры** | Удерживайте тесный проход при сближении | Апотекарион | 60 рекв. |
| 4 | **Примарисы-заступники** | Замените ими обычную пехоту там, где нужно выдержать несколько залпов подряд | Апотекарион | 60 рекв. |
| 4 | **Вихрь** | Держите машину за пехотой и стреляйте с трёх клеток по целям, которые видят скауты | Арсенал | 60 рекв. |
| 5 | **Примарисы-изничтожители** | Оставьте за пехотой и стреляйте по тяжёлой броне с двух клеток | Апотекарион | 80 рекв. |
| 5 | **Шторм-челнок «Громобой»** | Найдите угол обстрела тяжёлой цели | Штурмовые площадки | 30 рекв., 30 эн. |
| 5 | **Поборник** | Подведите к укреплению после того, как пехота отвлечёт огонь | Святилище кузни | 60 рекв. |
| 6 | **Хищник** | Перекройте огнём дорогу, по которой наступают танки | Святилище кузни<br>Арсенал | 80 рекв. |
| 6 | **Примарисы-ударники** | Перепрыгните препятствие и атакуйте ту же цель с фланга | Штурмовые площадки | 40 рекв., 40 эн. |
| 7 | **Дредноут «Редемптор» примарисов** | Прикрывайте продвижение тяжёлой пехоты | Святилище кузни | 120 рекв. |
| 7 | **Канонерка «Грозовой коготь»** | Быстро усиливайте удалённый фланг | Реликварий | 30 рекв., 30 эн. |
| 7 | **Терминаторы** | Займите захваченный проход. Противнику с низким бронепробитием будет трудно вас выбить | Реликварий | 40 рекв., 40 эн. |
| 8 | **Центурионы Опустошители** | Сосредоточьте огонь на одной машине | Реликварий | 60 рекв., 60 эн. |
| 8 | **Лэндрейдер** | После высадки штурмовиков стреляйте по вражеским танкам | Святилище кузни | 160 рекв. |
| 9 | **Штурмовые терминаторы** | Доставьте к тяжёлой цели и атакуйте в ближнем бою при первой возможности | Реликварий | 60 рекв., 60 эн. |
| 9 | **«Репульсор Палач» примарисов** | Сочетайте перевозку с огнём по тяжёлым целям | Святилище кузни | 160 рекв. |
| 9 | **Канонерка «Грозовой ворон»** | Перебрасывайте резерв через препятствия | Реликварий | 60 рекв., 60 эн. |
| 10 | **Канонерка «Громовой ястреб»** | Перебрасывайте подкрепления между удалёнными участками фронта | Реликварий | 160 рекв., 160 эн. |

[К списку фракций](#1-карта-решений) · [Противостояния](#противостояния)

<details>
<summary>Тактика, экономика и расчёты по файлам игры</summary>

**План.** На старте два Tactical. Поставьте Infantry за 50R и проверьте, как быстро восстановятся 40R для следующего отряда. После постройки из начальных 75R останется 25R, если других расходов нет. AndTheyShallKnowNoFear снижает коэффициент потерь морали на 0,33. На открытой карте разведка скаут повышает ценность Thunderfire и «Вихрь». На тесной карте раньше окупается Apothecary, если фронт возвращает повреждённые группы живыми.

**Одна столица.** У deployCity один заряд. Расширяйте хозяйство через соседство Fortress of Redemption с ресурсами. Действие deployFortress требует свободную сушу и прямо исключает категорию Resource, WireWeed, GravityWaves и вражеский город. База 20I, перезарядка 10 с поправкой на темп. AquilaMacroCannon — отдельное развёртывание T10 за базовые 240I. Сравните с шестью базовыми ценами orbitalBombardment по 40I, учитывая разницу в перезарядках.

**Доктрины.** У двух групп раздельные списки общей перезарядки. Эффекты на пять ходов, базовая перезарядка пять, включено масштабирование I. Сначала проверяйте маркер на получателе.

- Tactical за 6I даёт +10% атак и +0,10 обхода дистанционной защиты. Подходит терминатор и Hellblaster. Assault за 6I даёт +0,10 защиты от стрельбы и +1 точности вблизи. Devastator за 8I даёт +15% точности стрельбы.
- BolterDrill уровень 6 за 6I даёт +1 движения отрядам из списка черты. MachineEmpathy уровень 7 за 8I распределяет лечение по 3 HP для техника и укрепление и по 1 остальным. TheFleshIsWeak уровень 8 за 8I даёт 0,17 Feel No Pain носителям маркеров доктрин.
- LastStandDoctrine использует событие onUnitDisappeared и радиус 999. Для союзных Space Marines записаны +1 точности стрельбы, +0,05 неуязвимости и +10% атак ближнего боя. Тестировать отдельно доступ к доктрине, исчезновение при гибели и при иных способах удаления, повторное применение.

**Пик и ответ.** На уровень 5 Hellblaster стреляет с пробитием 8 из первой очереди. На уровень 7 AdvancedInfantry открывает сразу терминатор и Stormtalon. Само здание и первый терминатор требуют P48 строительства, P48 обучения, 120R и 40E суммарно до содержания. Десант Tactical стоит базовые 40I, терминатор 80I, Land Raider 160I. Сравнивайте занятие точки под Tactical с обычным подходом под BolterDrill. Готовность атаковать после высадки проверяйте отдельно с TeleportHomer и без него.

FortressOfRedemption имеет 32 HP и KrakstormMissileSilo дальности 4. У AquilaMacroCannon 96 HP и основное орудие дальности 5 с пробитием 8. Ставьте так, чтобы противник вынужден был пройти через сектор огня. Для сравнения маяков добавьте ScoutBiker с LocatorBeacon.

### Город и производство

**Старт** — 2 × тактическое отделение. Ресурсы — 75R 25E 25I. Базовые бонусы штаба — 12R 6E 6I 6 исслед. 17 лояльн. 6 лимита.

| Здание | T | Цена | Содержание | Работники / слоты | Базовый выход |
|---|---|---|---|---|---|
| реквизиции | 0 | P24 30R | 1E | 1 / 1 | 6R |
| энергия | 0 | P24 30R | 1R | 1 / 1 | 6E |
| исследование | 0 | P24 30R | 1E | 1 / 1 | 6 исслед. |
| влияние | 0 | P24 30R | 1E | 1 / 1 | 6I |
| лояльность | 0 | P30 40R | 2E | 1 / 1 | 6 лояльн. |
| Housing | 0 | P30 40R | 2E | 0 / 1 | 6 лимита |
| Infantry | 0 | P36 50R | 2E | 1 / 1 | P6 1R 1I 1 лимита |
| Heroes | 1 | P36 50R | 2E | 1 / 1 | P6 2I 2 исслед. |
| Vehicles | 1 | P36 50R | 2E | 1 / 1 | P6 1R 1I 1 лимита |
| Aircraft | 2 | P36 50R | 2R | 1 / 1 | P6 1E 1I 1 лимита |
| строительство | 4 | P48 80R | 3E | 1 / 1 | P6 3R 3I |
| AdvancedVehicles | 5 | P48 80R | 4E | 2 / 2 | P12 4R 4I |
| AdvancedInfantry | 7 | P48 80R | 4R | 2 / 2 | P12 4E 4I |

Без обычной позиции исследования в этой цепочке — GeneseedBunker.

### Два варианта развития

| Порог | Очереди и такты | Стройка · работники/слоты | Войска / за ход | Остаток за ход | Такты группы |
|---|---|---|---|---|---|
| уровень 2 | Infantry → тактическое отделение (6), скаут (6)<br>Heroes → Apothecary (6) | P72 100R · 2/2 | P108 100R 20E / 4.75R 0.75E | +7.25R -1.75E +12I | 12 |
| уровень 7 | Infantry → PrimarisIntercessor (7), PrimarisHellblaster (8)<br>AdvancedInfantry → терминатор (4) | P84 130R · 3/3 | P138 180R 40E / 9R 2E | -1R +3E +14I | 15 |

**Порядок вложений.** На короткой карте начните с Infantry, при затишье поставьте энергия до Heroes. У первого состава после энергия останется +6,25R и +4,25E. Во втором добавьте реквизиции, иначе каждый ход ожидания отдаляет замену. При готовой Infantry ещё один Tactical требует 6 тактов. Если AdvancedInfantry приходится возводить с нуля, терминатор требует 8 + 4. При прорыве через пять тактов обе очереди опоздают.

#### Выбор цели

| Профиль · дальность | П2 | П6 | П8 | П10 | Т6 | М10 | У10, % | П8/P42 |
|---|---|---|---|---|---|---|---|---|
| тактическое отделение · 2 | 9,2 | 5,8 | 4,2 | 2,5 | 5,8 | 2,5 | 2,6 | 4,9 |
| AssaultSpaceMarine · Б | 8,0 | 5,3 | 4,0 | 2,7 | 5,3 | 2,7 | 2,8 | 4,7 |
| PrimarisIntercessor · 2 | 15,0 | 10,0 | 7,5 | 5,0 | 10,0 | 5,0 | 5,2 | 7,5 |
| PrimarisHellblaster · 2 | 8,0 | 12,0 | 16,0 | 13,3 | 16,0 | 13,3 | 13,9 | 14,0 |
| терминатор · 2 | 9,2 | 5,8 | 4,2 | 2,5 | 5,8 | 2,5 | 2,6 | 3,6 |

**Конкуренция и баланс.** На уровень 4 Intercessor даёт 28 HP против 15 у Tactical, прибавляя один такт и 20R. Два Tactical за 80R предпочтительнее на двух разнесённых точках. На одном проходе против П8 их суммарные 8,3 уступают 16 у Hellblaster той же цены. У терминатор стрелковый профиль равен Tactical. За него платят ради удержания и PowerFist. Первый кандидат на проверку — вытеснение Tactical после уровень 4. Сравните число удержанных точек до первой замены при дефиците R.

[Расчёт и ограничения](#семь-контрольных-целей) · [Карта решений](#1-карта-решений)

</details>

<details>
<summary>Справочник для сверки с XML — названия, исследования, сроки и содержание</summary>

| Уровень | Название в игре | Код отряда | Здание → исследование | Цена / содержание | Такты · расходы за пять ходов |
|---|---|---|---|---|---|
| 0 | Тактическое отделение | `тактическое отделение` | Infantry | P36 40R / 2R | 6 · 50R |
| 1 | Капитан | `Captain` | Heroes | P42 30R 30E 120I / 1.5R 1.5E | 7 · 37.5R 37.5E 120I |
| 1 | Скауты | `скаут` | Infantry → скаут | P36 40R / 2R | 6 · 50R |
| 1 | Скауты-мотоциклисты | `ScoutBiker` | Vehicles | P36 40R / 2R | 6 · 50R |
| 2 | Апотекарий | `Apothecary` | Heroes → Apothecary | P36 20R 20E / 0.75R 0.75E | 6 · 23.75R 23.75E |
| 2 | Капеллан | `Chaplain` | Heroes → Chaplain | P42 30R 30E 120I / 1.5R 1.5E | 7 · 37.5R 37.5E 120I |
| 2 | Лэндспидеры | `LandSpeeder` | Aircraft | P36 20R 20E / 1R 1E | 6 · 25R 25E |
| 2 | Секач | `Razorback` | Vehicles → Razorback | P36 40R / 2R | 6 · 50R |
| 3 | Штурмовики Космодесанта | `AssaultSpaceMarine` | Aircraft → AssaultSpaceMarine | P36 30R 30E / 1.5R 1.5E | 6 · 37.5R 37.5E |
| 3 | Опустошители Космодесанта | `DevastatorSpaceMarine` | Infantry → DevastatorSpaceMarine | P42 60R / 3R | 7 · 75R |
| 3 | Охотник | `Hunter` | Vehicles → Hunter | P42 60R / 3R | 7 · 75R |
| 3 | Библиарий | `Librarian` | Heroes → Librarian | P42 30R 30E 120I / 1.5R 1.5E | 7 · 37.5R 37.5E 120I |
| 3 | МВХ «Захватчик» примарисов | `PrimarisInvaderATV` | Vehicles → PrimarisInvaderATV | P42 60R / 3R | 7 · 75R |
| 3 | Пушка Громобой | `ThunderfireCannon` | Heroes → ThunderfireCannon | P42 30R 30E / 1.5R 1.5E | 7 · 37.5R 37.5E |
| 4 | Дредноут | `Dreadnought` | Aircraft → Dreadnought | P42 30R 30E / 1.5R 1.5E | 7 · 37.5R 37.5E |
| 4 | Примарисы-агрессоры | `PrimarisAggressor` | Infantry → PrimarisAggressor | P42 60R / 3R | 7 · 75R |
| 4 | Примарисы-заступники | `PrimarisIntercessor` | Infantry → PrimarisIntercessor | P42 60R / 3R | 7 · 75R |
| 4 | Вихрь | `«Вихрь»` | Vehicles → «Вихрь» | P42 60R / 3R | 7 · 75R |
| 5 | Примарисы-изничтожители | `PrimarisHellblaster` | Infantry → PrimarisHellblaster | P48 80R / 4R | 8 · 100R |
| 5 | Шторм-челнок «Громобой» | `StormSpeederThunderstrike` | Aircraft → StormSpeederThunderstrike | P42 30R 30E / 1.5R 1.5E | 7 · 37.5R 37.5E |
| 5 | Поборник | `Vindicator` | AdvancedVehicles | P42 60R / 3R | 4 · 75R |
| 6 | Хищник | `Predator` | AdvancedVehicles → Predator, Vehicles → Predator | P48 80R / 4R | 4/8 · 100R |
| 6 | Примарисы-ударники | `PrimarisInceptor` | Aircraft → PrimarisInceptor | P48 40R 40E / 2R 2E | 8 · 50R 50E |
| 7 | Дредноут «Редемптор» примарисов | `RedemptorDreadnought` | AdvancedVehicles → RedemptorDreadnought | P54 120R / 6R | 5 · 150R |
| 7 | Канонерка «Грозовой коготь» | `StormtalonGunship` | AdvancedInfantry | P42 30R 30E / 1.5R 1.5E | 4 · 37.5R 37.5E |
| 7 | Терминаторы | `терминатор` | AdvancedInfantry | P48 40R 40E / 2R 2E | 4 · 50R 50E |
| 8 | Центурионы Опустошители | `DevastatorCenturion` | AdvancedInfantry → DevastatorCenturion | P54 60R 60E / 3R 3E | 5 · 75R 75E |
| 8 | Лэндрейдер | `«Лэндрейдер»` | AdvancedVehicles → «Лэндрейдер» | P60 160R / 8R | 5 · 200R |
| 9 | Штурмовые терминаторы | `AssaultTerminator` | AdvancedInfantry → AssaultTerminator | P54 60R 60E / 3R 3E | 5 · 75R 75E |
| 9 | «Репульсор Палач» примарисов | `PrimarisRepulsorExecutioner` | AdvancedVehicles → PrimarisRepulsorExecutioner | P60 160R / 8R | 5 · 200R |
| 9 | Канонерка «Грозовой ворон» | `StormravenGunship` | AdvancedInfantry → StormravenGunship | P54 60R 60E / 3R 3E | 5 · 75R 75E |
| 10 | Канонерка «Громовой ястреб» | `ThunderhawkGunship` | AdvancedInfantry → ThunderhawkGunship | P84 160R 160E / 8R 8E | 7 · 200R 200E |

</details>

<details>
<summary>Технические профили — характеристики, оружие и способности</summary>

| Юнит | Число × HP · броня · мораль · ход | Точность Б/Д · атаки Б · сила | Оружие · дальность (атаки × урон / пробитие) | Действия · T / перезарядка |
|---|---|---|---|---|
| тактическое отделение | 5×3 · 8 · 8 · 3 | 8/8 · 1.5 · 1.5 | Boltgun·2 (2×1.5/1) | FragGrenade·уровень 2/10, KrakGrenade·уровень 2/10, orbitalDeployment |
| Captain | 1×18 · 8 · 12 · 3 | 12/10 · 5 · 1.5 | PowerSwordCaptain, BoltPistol·1 (1×1.5/1) | powerStrike/3, healingSurge/3, HumanitysFinest, orbitalStrike/5, orbitalDeployment |
| скаут | 5×2.6 · 6 · 8 · 3 | 8/8 · 1.5 · 1.5 | SniperRifle·3 (2×1/0) | scout/3, FragGrenade·уровень 2/10, KrakGrenade·уровень 2/10, clusterMines·уровень 1/5, orbitalDeployment |
| ScoutBiker | 3×5 · 4 · 8 · 4 | 8/8 · 2.5 · – | SpaceMarineShotgun·1 (2×1.5/0), TwinLinkedBoltgun·1 (2×1.5/1) | turboBoost/3, jink/3, scout/3, FragGrenade·уровень 2/10, KrakGrenade·уровень 2/10, clusterMines·уровень 1/5, orbitalDeployment |
| Apothecary | 3×3 · 8 · 10 · 3 | 8/8 · 2 · 1.5 | BoltPistol·1 (1×1.5/1) | FragGrenade·уровень 2/10, KrakGrenade·уровень 2/10, narthecium/1, orbitalDeployment |
| Chaplain | 1×22 · 10 · 12 · 3 | 10/8 · 4 · 1 | Flamer·1 (1×1.5/1), CroziusArcanum | ritesOfWar, canticlesOfWrath/3, FortressOfWill/5–3, orationOfRestoration/5, orbitalDeployment |
| LandSpeeder | 1×16 · 6 · 8 · 4 | 6/7 · 0 · – | HeavyBolter·2 (3×2/2), AssaultCannon·3 (3×3/2) | jink/3, orbitalDeployment |
| Razorback | 1×24 · 7 · 10 · 4 | 6/8 · 0 · – | TwinLinkedHeavyBolter·2 (3×2/2), StormBolter·2 (2×1.5/1) | createSmokeScreen·уровень 8/10, HunterKillerMissile?/10, orbitalDeployment |
| AssaultSpaceMarine | 4×5 · 8 · 8 · 3 | 8/8 · 2 · 1.5 | BoltPistol·1 (1×1.5/1), Chainsword | jumpPack/3, MeltaBomb·уровень 3/10, orbitalDeployment |
| DevastatorSpaceMarine | 3×4 · 8 · 8 · 3 | 8/8 · 1.5 · 1.5 | Lascannon·3 (1×8/6) | FragGrenade·уровень 2/10, KrakGrenade·уровень 2/10, signum/5, orbitalDeployment |
| Hunter | 1×24 · 8 · 10 · 4 | 6/12 · 0 · – | SkyspearMissileLauncher·2 (1×10/4) | createSmokeScreen·уровень 8/10, HunterKillerMissile?/10, orbitalDeployment |
| Librarian | 1×18 · 8 · 12 · 3 | 10/8 · 2 · 1.5 | BoltPistol·1 (1×1.5/1), ForceStave·1 (1×1.5/1) | objurationMechanicum/3, shockwave/2, levitate/3–1, telekineDome/5, orbitalDeployment |
| PrimarisInvaderATV | 2×12 · 8 · 8 · 4 | 8/8 · 1 · – | OnslaughtGatlingCannon·2 (6×2/0), TwinBoltRifle·2 (1×1.5/2) | turboBoost/3, jink/3, orbitalDeployment |
| ThunderfireCannon | 1×12 · 8 · 10 · 3 | 8/8 · 2 · 1.5 | ThunderfireCannon·3 (6×3/1) | clusterMines·уровень 1/5, ClearTile/1, blessingsOfTheOmnissiah/1, bolsterDefences/5, orbitalDeployment |
| Dreadnought | 1×30 · 8 · 10 · 3 | 8/8 · 3 · 3 | MultiMelta·2 (1×6/8), PowerFist, StormBolter·2 (2×1.5/1) | createSmokeScreen·уровень 8/10, orbitalDeployment |
| PrimarisAggressor | 2×8 · 8 · 8 · 3 | 8/8 · 2 · 1.5 | FlamestormGauntlets·1 (1×1.5/0), FragstormGrenadeLauncher·1 (1×1.5/0), TwinPowerFists | orbitalDeployment |
| PrimarisIntercessor | 4×7 · 8 · 8 · 3 | 8/10 · 2 · 1.5 | BoltRifle·2 (3×1.5/2) | MeltaBomb·уровень 3/10, orbitalDeployment |
| «Вихрь» | 1×24 · 8 · 10 · 4 | 6/8 · 0 · – | WhirlwindMultipleMissileLauncherVengeance·3 (1×8/3) | cycleWeapon, createSmokeScreen·уровень 8/10, HunterKillerMissile?/10, orbitalDeployment |
| PrimarisHellblaster | 3×7 · 8 · 8 · 3 | 8/8 · 2.5 · 1.5 | PlasmaIncineratorStandard·2 (2×4/8) | orbitalDeployment |
| StormSpeederThunderstrike | 1×18 · 8 · 8 · 5 | 6/8 · 0 · – | ThunderstrikeLasTalon·2 (2×6/6), StormfuryMissiles·3 (1×12/6), TwinIcarusRocketPod·2 (1×4/2) | jink/3, orbitalDeployment |
| Vindicator | 1×36 · 8 · 10 · 4 | 6/10 · 0 · – | DemolisherCannon·2 (1×12/6) | createSmokeScreen·уровень 8/10, HunterKillerMissile?/10, orbitalDeployment |
| Predator | 1×36 · 8 · 10 · 4 | 6/8 · 0 · – | TwinLinkedLascannon·3 (1×8/6), 2×HeavyBolter·2 (3×2/2) | createSmokeScreen·уровень 8/10, HunterKillerMissile?/10, orbitalDeployment |
| PrimarisInceptor | 2×10 · 8 · 8 · 3 | 8/8 · 2.5 · 1.5 | 2×PlasmaExterminatorStandard·1 (2×4/4) | cycleWeapon, jumpPack/3, orbitalDeployment |
| RedemptorDreadnought | 1×48 · 8 · 10 · 3 | 8/8 · 3 · 3 | MacroPlasmaIncineratorStandard·2 (1×6/6), PowerFist, IcarusRocketPod·2 (1×4/2), OnslaughtGatlingCannon·2 (6×2/0), TwinLinkedStormBolter·2 (2×1.5/1), TwinLinkedStormBolter·2 (2×1.5/1) | cycleWeapon, hammerOfWrath·HammerOfWrath?/3, orbitalDeployment |
| StormtalonGunship | 1×16 · 7 · 10 · 6 | 6/8 · 0 · – | TwinLinkedAssaultCannon·2 (4×3/2), SkyhammerMissileLauncher·3 (1×6/6) | jink/3, vectoredAfterburners/10 |
| терминатор | 5×4 · 10 · 10 · 3 | 8/8 · 1 · 1.5 | StormBolter·2 (2×1.5/1), PowerFist | orbitalDeployment |
| DevastatorCenturion | 3×8 · 10 · 10 · 3 | 8/8 · 1 · 2 | TwinLinkedLascannon·3 (1×8/6), KrakMissileLauncher·3 (1×6/4) | Omniscope·уровень 9/5, orbitalDeployment, cycleWeapon |
| «Лэндрейдер» | 1×64 · 10 · 12 · 4 | 6/8 · 0 · – | 2×TwinLinkedLascannon·3 (1×8/6), TwinLinkedHeavyBolter·2 (3×2/2), MultiMelta·2 (1×6/8) | createSmokeScreen·уровень 8/10, HunterKillerMissile?/10, orbitalDeployment, powerOfTheMachineSpirit/5 |
| AssaultTerminator | 5×4 · 10 · 10 · 3 | 8/8 · 1.5 · 1 | ThunderHammer | orbitalDeployment |
| PrimarisRepulsorExecutioner | 1×48 · 8 · 12 · 4 | 6/8 · 0 · – | HeavyLaserDestroyer·3 (2×12/8), HeavyOnslaughtGatlingCannon·2 (12×2/0), IronhailHeavyStubber·2 (3×1.5/0), TwinIcarusIronhailHeavyStubber·2 (3×1.5/0), 2×FragstormGrenadeLauncher·1 (1×1.5/0) | createSmokeScreen·уровень 8/10, orbitalDeployment, RepulsorField, powerOfTheMachineSpirit/5 |
| StormravenGunship | 1×36 · 8 · 12 · 6 | 6/8 · 0 · – | TwinLinkedAssaultCannon·2 (4×3/2), TwinLinkedHeavyBolter·2 (3×2/2), 6×TwinLinkedBoltgunStormraven·1 (2×1/1), StormstrikeMissile·3 (1×6/6) | jink/3, powerOfTheMachineSpirit/5 |
| ThunderhawkGunship | 1×40 · 8 · 12 · 6 | 6/8 · 0 · – | ThunderhawkCannon·3 (1×8/6), TwinLinkedHeavyBolterThunderhawk·2 (3×1/2), TwinLinkedHeavyBolterThunderhawk·2 (3×1/2), TwinLinkedHeavyBolterThunderhawk·2 (3×1/2), TwinLinkedHeavyBolterThunderhawk·2 (3×1/2), 2×LascannonThunderhawk·3 (1×4/6) | auraOfFear, HellstrikeMissile/5, jink/3, powerOfTheMachineSpirit/5 |

</details>

<details>
<summary>Технический справочник — черты и маркеры</summary>

| Юнит | Черты без requiredUpgrade в списке traits |
|---|---|
| тактическое отделение | Tactical, AndTheyShallKnowNoFear |
| Captain | AndTheyShallKnowNoFear, Hero, IronHalo |
| скаут | Tactical, AndTheyShallKnowNoFear, Infiltrate, MoveThroughCover, ShootSharpAndScarper |
| ScoutBiker | Assault, AndTheyShallKnowNoFear, Bike, Stealth, MoveThroughCover, Infiltrate, неутомимость, VeryBulky |
| Apothecary | Assault, AndTheyShallKnowNoFear |
| Chaplain | Bulky, Hero, неутомимость, Rosarius, TerminatorArmour, Zealot |
| LandSpeeder | Tactical, Assault, AndTheyShallKnowNoFear, AntiGravUpwash, машина на антигравитационной подушке, техника |
| Razorback | Tactical, Assault, AndTheyShallKnowNoFear, Tank, Transport, техника, Razortwin, RecoveryGear |
| AssaultSpaceMarine | Assault, AndTheyShallKnowNoFear, Bulky |
| DevastatorSpaceMarine | AndTheyShallKnowNoFear |
| Hunter | Tactical, AndTheyShallKnowNoFear, SavantInterlocution, Tank, техника, HunterTargetingSystem |
| Librarian | AndTheyShallKnowNoFear, Hero, PsychicHood, Psyker |
| PrimarisInvaderATV | Assault, AndTheyShallKnowNoFear, Bike, MoveThroughCover, неутомимость, VeryBulky |
| ThunderfireCannon | Devastator, AndTheyShallKnowNoFear, Bulky, ConvergentTargeting |
| Dreadnought | Assault, Devastator, AndTheyShallKnowNoFear, техника, Walker |
| PrimarisAggressor | Assault, Devastator, AndTheyShallKnowNoFear, CloseQuartersFirepower, Bulky |
| PrimarisIntercessor | Tactical, AndTheyShallKnowNoFear |
| «Вихрь» | Devastator, AndTheyShallKnowNoFear, SuppressiveBombardment, Tank, техника |
| PrimarisHellblaster | Tactical, AndTheyShallKnowNoFear |
| StormSpeederThunderstrike | Assault, Devastator, AndTheyShallKnowNoFear, машина на антигравитационной подушке, Thunderstrike, техника |
| Vindicator | Devastator, AndTheyShallKnowNoFear, LinebreakerBombardment, Tank, техника |
| Predator | Tactical, AndTheyShallKnowNoFear, Killshot, Tank, техника |
| PrimarisInceptor | Assault, AndTheyShallKnowNoFear, Bulky |
| RedemptorDreadnought | Assault, AndTheyShallKnowNoFear, DutyEternal, техника, Walker |
| StormtalonGunship | Tactical, Assault, Devastator, AndTheyShallKnowNoFear, CeramitePlating, летательный аппарат, StrafingRun, техника |
| терминатор | Tactical, AndTheyShallKnowNoFear, Bulky, TerminatorArmour, неутомимость |
| DevastatorCenturion | AndTheyShallKnowNoFear, Devastator, медленное, но уверенное наступление, VeryBulky |
| «Лэндрейдер» | Tactical, Assault, Devastator, AndTheyShallKnowNoFear, AssaultVehicle, Tank, Transport, техника |
| AssaultTerminator | Assault, AndTheyShallKnowNoFear, Bulky, StormShield, TerminatorArmour, неутомимость |
| PrimarisRepulsorExecutioner | Tactical, AndTheyShallKnowNoFear, машина на антигравитационной подушке, Tank, Transport, машина на антигравитационной подушке, техника |
| StormravenGunship | AndTheyShallKnowNoFear, AssaultVehicle, CeramitePlating, Tactical, Devastator, Assault, летательный аппарат, Transport, техника |
| ThunderhawkGunship | CeramitePlating, Tactical, Devastator, Assault, AndTheyShallKnowNoFear, AssaultVehicle, летательный аппарат, SuperHeavy, Transport, техника |

</details>

## Астра Милитарум

**На старте** — 1 × Техножрец машиновидец, 3 × Гвардеец.

Окопайте гвардейцев на пути врага. Ракетчиков поставьте за ними до начала боя, иначе после движения они потеряют точность. На четвёртом уровне добавьте «Василиск», если разведчики могут показывать ему цели.

**Вопрос для теста.** Успевает ли противник обойти гвардейцев и добраться до артиллерии?

| Уровень | Отряд | Как использовать | Где нанять | Цена |
|---|---|---|---|---|
| 0 | **Гвардеец** | Перекройте подходы к артиллерии. Окопайтесь, если ждёте атаки | Имперские казармы | 10 пищи, 10 руды |
| 1 | **Ратлинги** | Открывайте цели для батареи с безопасной позиции | Имперские казармы | 15 пищи, 15 руды |
| 1 | **Разведчики-часовые** | Разведайте путь и обстреляйте цель с трёх клеток | Мануфакторум | 40 руды |
| 2 | **Тяжёлый часовой** | Прикрывайте лёгкие машины от прорыва | Мануфакторум | 60 руды |
| 2 | **Химера** | Доставляйте расчёты к новой линии | Мануфакторум | 40 руды |
| 2 | **Отделение тяжелого оружия** | Заранее займите позицию за гвардейцами. Перед ракетным залпом повысьте точность приказом | Имперские казармы | 15 пищи, 15 руды |
| 2 | **Примарис-псайкер-биомант** | Поддерживайте раннюю пехоту до появления комиссара | Имперские казармы | 20 эн., 20 пищи, 80 влияния |
| 3 | **Гидра** | Дежурьте рядом с артиллерией против авиации | Мануфакторум | 50 руды |
| 3 | **Лорд-комиссар** | Поддержите боевой дух гвардейцев там, где они несут потери | Казармы ветеранов | 20 эн., 20 пищи, 80 влияния |
| 3 | **Техножрец машиновидец** | Выбирайте между основанием города и укреплением линии | Имперские казармы | 15 эн., 15 пищи |
| 3 | **Отпрыски Темпестус** | Обойдите передовую и атакуйте оставленные без охраны орудия | Казармы ветеранов | 20 пищи, 20 руды |
| 3 | **Псайкеры-вюрдоплёты** | Ослабляйте приоритетную цель перед общим залпом | Казармы ветеранов | 20 эн., 20 пищи |
| 4 | **Василиск** | Стреляйте с четырёх клеток из-за заслона | Литейная тяжёлой поддержки | 60 руды |
| 4 | **Дьявольский пёс** | Под прикрытием пехоты подойдите к танку на две клетки | Мануфакторум | 60 руды |
| 4 | **Противотанковое орудие** | Заранее поставьте орудие у дороги, по которой ожидаете бронетехнику | Казармы ветеранов | 30 пищи, 30 руды |
| 5 | **Аттиланские объездчики** | Обойдите линию к дальнобойным расчётам | Казармы ветеранов | 30 пищи, 30 руды |
| 5 | **Быкрин** | Блокируйте проход к батарее | Казармы ветеранов | 40 пищи, 40 руды |
| 5 | **Боевой танк Леман Русс** | Обстреливайте противника с трёх клеток, пока гвардейцы удерживают проход | Комплекс тяжёлой бронетехники | 80 руды |
| 5 | **Танковый командир** | Сопровождайте танки на главном направлении | Комплекс тяжёлой бронетехники | 80 руды, 160 влияния |
| 6 | **Удар молнии** | Перехватывайте авиацию до выхода к орудиям | Литейная тяжёлой поддержки | 40 эн., 40 руды |
| 6 | **Валькирия** | Перенесите пехоту на удалённую цель | Литейная тяжёлой поддержки | 30 эн., 30 руды |
| 7 | **«Смертельный удар»** | Вынуждайте противника рассредоточиться | Литейная тяжёлой поддержки | 80 руды |
| 8 | **Боевой танк Рогал Дорн** | Заменяйте несколько лёгких машин в узком проходе | Комплекс тяжёлой бронетехники | 160 руды |
| 9 | **Бомбардировщик Мародер** | Бейте по скоплениям после подавления ПВО | Литейная тяжёлой поддержки | 80 эн., 80 руды |
| 10 | **Гибельный клинок** | Выведите танк вперёд и оставьте за ним техножреца для ремонта | Комплекс тяжёлой бронетехники | 240 руды |

[К списку фракций](#1-карта-решений) · [Противостояния](#противостояния)

<details>
<summary>Тактика, экономика и расчёты по файлам игры</summary>

**План.** Стартовый Techpriest — единственный в начальной группе основатель и ремонтник. До повторного найма на уровень 3 его потеря задерживает и расширение, и ремонт. Три Guardsman позволяют поставить заслон и оставить отряд на разведке. Два новых Guardsman стоят P48, 20F и 20O. Один ScoutSentinel требует P36 и 40O, зато занимает другую очередь и ведёт огонь с трёх клеток.

**Приказы.** База 20I, радиус 1, один ход, перезарядка 5. BetterCommands задаёт −40% к ней. Сначала выберите участок, где приказ получат несколько союзных отрядов Astra Militarum.

- Take Aim с уровень 1 даёт +2 точности при notMovedThisTurn. Подготовьте позиции HeavyWeaponsSquad и Basilisk заранее. Take Cover также требует неподвижности и даёт 0,20 защиты от стрельбы.
- Move Move Move меняет максимум движения на +1. Остаток после уже сделанного шага проверяйте в интерфейсе. Fix Bayonets даёт 0,20 защиты в ближнем бою. На уровень 6 Duty And Honour даёт 2 морали и −0,25 к коэффициенту потерь морали.

**Экономика эдиктов.** У городских действий отдельный цикл в восемь ходов. AstraBasic за 30I усиливает, среди прочего, производство и науку на 5%, влияние на 10%. AstraRes за 60I имеет множители +25% для E/O/F/I. В AstraProd за 60I перечислены Infantry, Vehicles и AdvancedInfantry (+25% производства), отдельно строительство (+10%). Сходное имя AdvancedVehicles2 не включает его в список. При экономии на эдикте остаётся бюджет трёх приказов.

**Выбор фронта.** уровень 4 AdvancedVehicles2 открывает Basilisk, FieldOrdnanceBattery идёт из Heroes. Обе очереди можно занять параллельно при достаточном сырье. уровень 5 AdvancedVehicles даёт Leman Russ и Tank Commander. Оба стоят P48 и 80O, командир дополнительно требует 160I и вдвое больше содержания рудой. Проверяйте, сколько дополнительных выстрелов союзников оправдывают разницу. Против артиллерии заходите к наблюдателю или вынуждайте батарею менять позицию. В обороне Techpriest разворачивает ImperialStrongpoint и VoidShieldGenerator.

ImperialStrongpoint и VoidShieldGenerator стоят по 20E и 20O за действие инженера. У первого 32 HP, HeavyBolter и Transport, у второго 16 HP и ProjectedVoidShield. На открытом фронте прикрывайте генератор от прямого фокуса.

### Город и производство

**Старт** — 1 × TechpriestEnginseer, 3 × Guardsman. Ресурсы — 25E 25F 50O 25I. Базовые бонусы штаба — 6E 6F 6O 6I 6 исслед. 17 лояльн. 6 лимита.

| Здание | T | Цена | Содержание | Работники / слоты | Базовый выход |
|---|---|---|---|---|---|
| пища | 0 | P24 30O | 1E | 1 / 1 | 6F |
| руда | 0 | P24 30O | 1E | 1 / 1 | 6O |
| энергия | 0 | P24 30O | 1O | 1 / 1 | 6E |
| исследование | 0 | P24 30O | 1E | 1 / 1 | 6 исслед. |
| влияние | 0 | P24 30O | 1E | 1 / 1 | 6I |
| лояльность | 0 | P30 40O | 2E | 1 / 1 | 6 лояльн. |
| Housing | 0 | P30 40O | 2E | 0 / 1 | 6 лимита |
| Infantry | 0 | P36 50O | 2E | 1 / 1 | P6 2F 2 лимита |
| Vehicles | 1 | P36 50O | 2E | 1 / 1 | P6 2O 2I |
| Heroes | 3 | P36 50O | 2E | 1 / 1 | P6 2F 2 лояльн. |
| AdvancedVehicles2 | 4 | P48 80O | 4E | 2 / 2 | P12 2F 2O 2I 2 лояльн. |
| строительство | 4 | P48 80O | 3E | 1 / 1 | P6 2F 2O 2I |
| AdvancedVehicles | 5 | P48 80O | 4E | 2 / 2 | P12 4O 4I |

Без обычной позиции исследования в этой цепочке — исследования, Psykers, Aircraft, AdvancedInfantry.

### Два варианта развития

| Порог | Очереди и такты | Стройка · работники/слоты | Войска / за ход | Остаток за ход | Такты группы |
|---|---|---|---|---|---|
| уровень 2 | Infantry → Guardsman (4), Guardsman (4), HeavyWeaponsSquad (5) | P36 50O · 1/1 | P78 35F 35O / 3.5F | +0.25E +2.75F +8O +8I | 13 |
| уровень 4 | Vehicles → Chimera (6)<br>AdvancedVehicles2 → Basilisk (4)<br>Heroes → FieldOrdnanceBattery (7) | P120 180O · 4/4 | P120 30F 130O / 2.5F 5O | -5.75E +5.75F +7O +12I | 7 |

**Порядок вложений.** С тремя стартовыми Guardsman против ранней брони ставьте Infantry и заказывайте HeavyWeaponsSquad первым. Это пятый такт вместо тринадцатого после открытия очереди. Если фронт далеко, начните с руда для техники и компенсируйте расход энергии. Даже без руда второй состав оставляет лишь +0,25E после одной энергия. С руда или исследование понадобится ещё источник.

#### Выбор цели

| Профиль · дальность | П2 | П6 | П8 | П10 | Т6 | М10 | У10, % | П8/P42 |
|---|---|---|---|---|---|---|---|---|
| Guardsman · 2 | 5,8 | 3,5 | 2,3 | 1,2 | 3,5 | 1,2 | 1,2 | 4,1 |
| HeavyWeaponsSquad · 2 | 4,0 | 6,0 | 8,0 | 6,0 | 10,0 | 6,0 | 6,2 | 11,2 |
| TempestusScion · 2 | 6,7 | 5,6 | 4,4 | 3,3 | 5,6 | 3,3 | 3,5 | 5,2 |

**Конкуренция и баланс.** На месте у ракет по П8 почти вдвое больше результата, чем у Scion. После движения 4 против 4,4. Scion освобождает Infantry для пополнений, но занимает Heroes перед батареей. На уровень 4 два артиллерийских заказа можно вести параллельно. Если противник навязывает смену позиции каждый ход, снимите одну батарею из плана в пользу подвижного заслона. Проверяйте, не решает ли дальность 4 у Basilisk бой до появления первого обхода.

[Расчёт и ограничения](#семь-контрольных-целей) · [Карта решений](#1-карта-решений)

</details>

<details>
<summary>Справочник для сверки с XML — названия, исследования, сроки и содержание</summary>

| Уровень | Название в игре | Код отряда | Здание → исследование | Цена / содержание | Такты · расходы за пять ходов |
|---|---|---|---|---|---|
| 0 | Гвардеец | `Guardsman` | Infantry | P24 10F 10O / 1F | 4 · 15F 10O |
| 1 | Ратлинги | `Ratling` | Infantry → Ratling | P30 15F 15O / 1.5F | 5 · 22.5F 15O |
| 1 | Разведчики-часовые | `ScoutSentinel` | Vehicles | P36 40O / 2O | 6 · 50O |
| 2 | Тяжёлый часовой | `ArmouredSentinel` | Vehicles → ArmouredSentinel | P42 60O / 3O | 7 · 75O |
| 2 | Химера | `Chimera` | Vehicles → Chimera | P36 40O / 2O | 6 · 50O |
| 2 | Отделение тяжелого оружия | `HeavyWeaponsSquad` | Infantry → HeavyWeaponsSquad | P30 15F 15O / 1.5F | 5 · 22.5F 15O |
| 2 | Примарис-псайкер-биомант | `PrimarisPsyker` | Infantry → PrimarisPsyker | P36 20E 20F 80I / 1E 1F | 6 · 25E 25F 80I |
| 3 | Гидра | `Hydra` | Vehicles → Hydra | P39 50O / 2O | 7 · 60O |
| 3 | Лорд-комиссар | `LordCommissar` | Heroes | P36 20E 20F 80I / 1E 1F | 6 · 25E 25F 80I |
| 3 | Техножрец машиновидец | `TechpriestEnginseer` | Infantry → TechpriestEnginseer | P30 15E 15F / 0.75E 0.75F | 5 · 18.75E 18.75F |
| 3 | Отпрыски Темпестус | `TempestusScion` | Heroes | P36 20F 20O / 2F | 6 · 30F 20O |
| 3 | Псайкеры-вюрдоплёты | `WyrdvanePsyker` | Heroes | P36 20E 20F / 1E 1F | 6 · 25E 25F |
| 4 | Василиск | `Basilisk` | AdvancedVehicles2 | P42 60O / 3O | 4 · 75O |
| 4 | Дьявольский пёс | `DevilDog` | Vehicles → DevilDog | P42 60O / 3O | 7 · 75O |
| 4 | Противотанковое орудие | `FieldOrdnanceBattery` | Heroes → FieldOrdnanceBattery | P42 30F 30O / 2.5F | 7 · 42.5F 30O |
| 5 | Аттиланские объездчики | `AttilanRoughRider` | Heroes → AttilanRoughRider | P42 30F 30O / 2.5F | 7 · 42.5F 30O |
| 5 | Быкрин | `Bullgryn` | Heroes → Bullgryn | P48 40F 40O / 3F | 8 · 55F 40O |
| 5 | Боевой танк Леман Русс | `LemanRussBattleTank` | AdvancedVehicles | P48 80O / 4O | 4 · 100O |
| 5 | Танковый командир | `TankCommander` | AdvancedVehicles | P48 80O 160I / 8O | 4 · 120O 160I |
| 6 | Удар молнии | `Thunderbolt` | AdvancedVehicles2 → Thunderbolt | P48 40E 40O / 4E | 4 · 60E 40O |
| 6 | Валькирия | `Valkyrie` | AdvancedVehicles2 → Valkyrie | P42 30E 30O / 3E | 4 · 45E 30O |
| 7 | «Смертельный удар» | `Deathstrike` | AdvancedVehicles2 → Deathstrike | P48 80O / 4O | 4 · 100O |
| 8 | Боевой танк Рогал Дорн | `RogalDornBattleTank` | AdvancedVehicles → RogalDornBattleTank | P60 160O / 8O | 5 · 200O |
| 9 | Бомбардировщик Мародер | `MarauderBomber` | AdvancedVehicles2 → MarauderBomber | P60 80E 80O / 8E | 5 · 120E 80O |
| 10 | Гибельный клинок | `Baneblade` | AdvancedVehicles → Baneblade | P66 240O / 12O | 6 · 300O |

</details>

<details>
<summary>Технические профили — характеристики, оружие и способности</summary>

| Юнит | Число × HP · броня · мораль · ход | Точность Б/Д · атаки Б · сила | Оружие · дальность (атаки × урон / пробитие) | Действия · T / перезарядка |
|---|---|---|---|---|
| Guardsman | 7×2 · 4 · 6 · 3 | 6/6 · 0.8 · 1 | LasgunGuardsman·2 (2×1/0) | FragstormGrenadeLauncher1·уровень 1/5, FragstormGrenadeLauncher2·уровень 9/5, mediPack·уровень 3/10, DigTrenches/5 |
| Ratling | 5×2 · 4 · 6 · 3 | 4/8 · 1 · 0.75 | SniperRifle·3 (2×1/0) | mediPack·уровень 3/10, scout/3, FragstormGrenadeLauncher1·уровень 1/5 |
| ScoutSentinel | 1×16 · 5 · 8 · 4 | 6/6 · 1 · – | 3×KrakMissileLauncher·3 (1×6/4) | scout/3, createSmokeScreen·уровень 8/10, hammerOfWrath·T10/3, cycleWeapon |
| ArmouredSentinel | 2×16 · 6 · 8 · 3 | 6/6 · 1 · – | PlasmaCannon·2 (1×4/6) | createSmokeScreen·уровень 8/10, hammerOfWrath·T10/3, HunterKillerMissile·уровень 5/10 |
| Chimera | 1×24 · 6 · 8 · 4 | 6/6 · 0 · – | MultiLaserChimera·2 (5×3/0), HeavyBolter·2 (3×2/2), LasgunArray·2 (8×1/0) | createSmokeScreen·уровень 8/10, HunterKillerMissile·уровень 5/6 |
| HeavyWeaponsSquad | 4×4 · 4 · 6 · 3 | 6/6 · 2 · 1 | KrakMissileLauncherHeavyWeaponsSquad·2 (1×6/4) | cycleWeapon, mediPack·уровень 3/10, hammerOfWrath·T10/3 |
| PrimarisPsyker | 1×12 · 4 · 10 · 3 | 8/12 · 2 · 1 | Laspistol·1 (1×1/0), ForceStave·1 (1×1.5/1) | FragGrenade?/10, sciersGaze/3, Sacrifice/2, lifeLeech/2, PsyonicGift, ironWill/10 |
| Hydra | 1×24 · 6 · 8 · 4 | 6/6 · 0 · – | 2×TwinLinkedHydraAutocannonGround·2 (2×4/4), HeavyBolter·2 (3×2/2) | cycleWeapon, createSmokeScreen·уровень 8/10, HunterKillerMissile·уровень 5/6 |
| LordCommissar | 1×14 · 6 · 12 · 3 | 10/10 · 5 · 1 | BoltPistol·1 (1×1.5/1), PowerSword | summaryExecution/3, mediPack·уровень 3/10, auraOfDiscipline, bringItDown/3, HearMyCommand/8–4, Bullgrynreinforcements/5 |
| TechpriestEnginseer | 3×3 · 8 · 10 · 3 | 6/6 · 1 · 1 | PowerAxe | foundCity, ClearTile/1, ServoArm/1, blessingsOfTheOmnissiah/1, awakenTheMachine·уровень 7/5, constructImperialStrongpoint·уровень 4/10, constructVoidShieldGenerator·уровень 7/10 |
| TempestusScion | 5×2 · 6 · 8 · 3 | 6/8 · 1 · 1 | HotShotLasgun·2 (2×1/4) | mediPack·уровень 3/10, FragstormGrenadeLauncher1·уровень 1/5, FragstormGrenadeLauncher2·уровень 9/5, DimensionalTranslocation/99, hammerOfWrath·T10/3 |
| WyrdvanePsyker | 5×2 · 4 · 8 · 3 | 4/6 · 1 · 0.75 | Laspistol·1 (1×1/0) | flameBreath/1, enfeeble/2, misfortune/3, mediPack·уровень 7/10 |
| Basilisk | 1×20 · 6 · 8 · 4 | 6/4 · 0 · – | EarthshakerCannon·4 (2×6/4) | createSmokeScreen·уровень 8/10, HunterKillerMissile?/10 |
| DevilDog | 1×30 · 7 · 8 · 4 | 6/6 · 0 · – | MeltaCannon·2 (1×6/8), HeavyFlamer·1 (1×2/2) | createSmokeScreen·уровень 8/10, HunterKillerMissile·уровень 5/6 |
| FieldOrdnanceBattery | 2×10 · 6 · 6 · 3 | 6/6 · 2 · 1 | BombastFieldGun·3 (1×9/6) | cycleWeapon, mediPack·уровень 7/10 |
| AttilanRoughRider | 5×5.5 · 6 · 8 · 3 | 8/6 · 1 · 1.5 | HuntingLanceFragTip | cycleWeapon, hammerOfWrath·T10/3, mediPack·уровень 7/10 |
| Bullgryn | 3×12 · 6 · 8 · 3 | 8/6 · 2 · 2 | PowerMaul | hammerOfWrath·T10/3, mediPack·уровень 7/10 |
| LemanRussBattleTank | 1×42 · 8 · 8 · 3 | 6/6 · 0 · – | BattleCannon·3 (1×6/4), LascannonLemanRuss·3 (1×8/6), 2×HeavyBolter·2 (3×2/2) | createSmokeScreen·уровень 8/10, HunterKillerMissile?/10 |
| TankCommander | 1×42 · 8 · 10 · 3 | 12/6 · 3 · 4 | BattleCannon·3 (1×6/4), LascannonLemanRuss·3 (1×8/6), 2×HeavyBolter·2 (3×2/2) | createSmokeScreen·уровень 8/10, HunterKillerMissile?/10, fullThrottle/4, gunnersKillOnSight/3, rollOverThem/3, strikeAndShroud/5–5 |
| Thunderbolt | 1×24 · 7 · 8 · 6 | 6/6 · 0 · – | TwinLinkedLascannon·3 (1×8/6), 2×TwinLinkedAutocannon·3 (2×4/2), 2×SkystrikeMissile·3 (1×4/4) | supersonic/3, jink/3, dispenseChaff·уровень 8/5 |
| Valkyrie | 1×32 · 8 · 8 · 5 | 6/6 · 0 · – | MultiLaser·2 (3×3/0), HellstrikeMissile·3 (1×8/6), 2×HeavyBolter·2 (3×2/2) | jink/3 |
| Deathstrike | 1×24 · 6 · 8 · 4 | 6/4 · 0 · – | HeavyBolter·2 (3×2/2) | createSmokeScreen·уровень 8/10, DeathstrikeMissile/3, HunterKillerMissile?/10 |
| RogalDornBattleTank | 1×64 · 9 · 10 · 3 | 6/6 · 0 · – | OppressorCannon·3 (1×12/6), Autocannon·3 (2×4/2), CastigatorGatlingCannon·2 (12×2/2), HeavyBolter·2 (3×2/2), HeavyBolter·2 (3×2/2) | createSmokeScreen·уровень 8/10, HunterKillerMissile?/10 |
| MarauderBomber | 1×54 · 7 · 10 · 5 | 6/6 · 0 · – | TwinLinkedLascannon·3 (1×8/6), TwinLinkedHeavyBolter·2 (3×2/2), TwinLinkedHeavyBolter·2 (3×2/2) | auraOfFear, dispenseChaff·уровень 8/5, heavyBombClusters/3 |
| Baneblade | 1×110 · 9 · 10 · 3 | 6/6 · 0 · – | Autocannon·3 (2×4/2), BanebladeCannon·3 (1×8/6), TwinLinkedHeavyBolter·2 (3×2/2), 2×TwinLinkedHeavyBolter·2 (3×2/2) | auraOfFear, DemolisherCannon/1, Lascannon·BanebladeLascannon?/1, createSmokeScreen·уровень 8/10, HunterKillerMissile?/10 |

</details>

<details>
<summary>Технический справочник — черты и маркеры</summary>

| Юнит | Черты без requiredUpgrade в списке traits |
|---|---|
| Guardsman | — |
| Ratling | Infiltrate, ShootSharpAndScarper, Stealth |
| ScoutSentinel | MoveThroughCover, OpenTopped, техника, Walker |
| ArmouredSentinel | техника, Walker |
| Chimera | Amphibious, MobileCommand, Tank, Transport, техника |
| HeavyWeaponsSquad | Bulky |
| PrimarisPsyker | Hero, Psyker, RefractorField |
| Hydra | OpenTopped, Tank, техника |
| LordCommissar | Hero, RefractorField, Stubborn |
| TechpriestEnginseer | — |
| TempestusScion | MoveThroughCover, ForestFighter, CityFighter |
| WyrdvanePsyker | Psyker |
| Basilisk | Aiming, OpenTopped, Tank, техника |
| DevilDog | Tank, техника |
| FieldOrdnanceBattery | VeryBulky, Ambush |
| AttilanRoughRider | Fleet, MoveThroughCover, VeryBulky |
| Bullgryn | Stubborn, VeryBulky |
| LemanRussBattleTank | Tank, техника |
| TankCommander | Hero, Tank, техника |
| Thunderbolt | летательный аппарат, техника |
| Valkyrie | летательный аппарат, Transport, техника |
| Deathstrike | Tank, Aiming, техника |
| RogalDornBattleTank | Tank, техника |
| MarauderBomber | летательный аппарат, SuperHeavy, техника |
| Baneblade | MoveThroughCover, SuperHeavy, Tank, техника |

</details>

## Адептус Механикус

**На старте** — 1 × Инфокузнец Кибернетика, 2 × Авангард скитариев.

Поставьте скитариев между противником и железоходами. Стреляйте с трёх клеток. Берегите инфокузнеца для ремонта и основания города. На пятом уровне заказывайте катафронов-прорывников против машин и укреплений.

**Вопрос для теста.** Сколько дополнительных залпов даёт железоходам преимущество в дальности?

| Уровень | Отряд | Как использовать | Где нанять | Цена |
|---|---|---|---|---|
| 0 | **Авангард скитариев** | Сдерживайте натиск до развёртывания машин | Генетор Каропрадиум | 15 пищи, 15 руды |
| 1 | **Железоходы-баллистарии** | Стреляйте с трёх клеток из-за спин скитариев. Отойдите, если враг приблизится | Мануфакторум Кибернетика | 40 руды |
| 1 | **Скитарий Маршал** | Наймите маршала в здании пехоты и ведите его вместе со стартовыми скитариями | Генетор Каропрадиум | 20 пищи, 20 руды, 80 влияния |
| 1 | **Сидонский драгун** | Перехватывайте одиночную цель на фланге | Мануфакторум Кибернетика | 40 руды |
| 2 | **Сернистые Гончие Церберуса** | Преследуйте рассеянную пехоту | Генетор Каропрадиум | 20 пищи, 20 руды |
| 2 | **Скорпиус Дюноходец** | Подвезите штурмовиков к противнику под защитой брони | Мануфакторум Кибернетика | 40 руды |
| 3 | **Птераксии-стерилизаторы** | Зайдите к лёгкой пехоте через препятствия | Генетор Каропрадиум | 20 пищи, 20 руды |
| 3 | **Скитарии-егеря** | Займите позицию с хорошим обзором и усиливайте точность в ход стрельбы | Генетор Каропрадиум | 30 пищи, 30 руды |
| 4 | **Синдерфанг** | Атакуйте скопления пехоты | Мануфакторум Кибернетика | 60 руды |
| 5 | **Инфокузнец Кибернетика** | Ремонтируйте роботов. Берегите инженера, если планируете основать город | Суб-монастырь | 20 эн., 20 пищи |
| 5 | **Робот Кастелян** | Поставьте робота впереди стрелков и держите инженера поблизости для ремонта | Суб-монастырь<br>Макро-мануфакторум (ур. 6) | 30 эн., 30 руды |
| 5 | **Катафроны-прорывники** | Цельтесь в технику и укрепления. Против монстров это оружие теряет бонус | Нексус Легио Кибернетика | 30 пищи, 30 руды |
| 5 | **Дюнные ползуны Онагр** | Держите за пехотой. Подберите оружие по цели и прикройте отряд от авиации | Мануфакторум Кибернетика | 60 руды |
| 5 | **Сикарийские разведчики** | Атакуйте вражеских стрелков, чтобы катафроны успели подойти | Генетор Каропрадиум | 30 пищи, 30 руды |
| 5 | **Техножрец-доминус** | Ремонтируйте машины и усиливайте группу роботов | Суб-монастырь | 30 эн., 30 пищи, 120 влияния |
| 5 | **Техножрец Манипулус** | Поддерживайте технику за передней линией | Суб-монастырь | 30 эн., 30 пищи, 120 влияния |
| 6 | **Археоптер Трансвектор** | Перебросьте десант через препятствия | Макро-мануфакторум | 30 эн., 30 руды |
| 6 | **Электрожрецы-фульгуриты** | Добивайте ослабленных в ближнем бою | Монастырь Молнии Омниссии | 20 эн., 20 пищи |
| 7 | **Оруженосец «Хельверин»** | Сопровождайте тяжёлые машины на открытой карте | Макро-мануфакторум | 60 эн., 60 руды |
| 7 | **Катафроны-уничтожители** | Сосредоточьте огонь обеих групп катафронов на одной тяжёлой цели | Нексус Легио Кибернетика | 40 пищи, 40 руды |
| 7 | **Сикарийские ловцы** | Прорвитесь к уязвимым стрелкам | Нексус Легио Кибернетика | 50 пищи, 50 руды |
| 8 | **Археоптер Стратохищник** | Бейте по оголённому флангу | Макро-мануфакторум | 60 эн., 60 руды |
| 8 | **Скорпиус Дезинтегратор** | Поддерживайте наступление с дистанции | Нексус Легио Кибернетика | 120 руды |
| 10 | **Рыцарь-крестоносец** | Продвигайтесь по узкому проходу вместе с ремонтной группой | Макро-мануфакторум | 120 эн., 120 руды |

[К списку фракций](#1-карта-решений) · [Противостояния](#противостояния)

<details>
<summary>Тактика, экономика и расчёты по файлам игры</summary>

**Экономика.** EnslavedToThePast задаёт +20% к researchCost, StygianEnlightenment добавляет модификатор −10% после исследования. Одинаковая позиция технологии с другими фракциями не гарантирует одинаковый ход выхода. В начале защищайте CyberneticaDatasmith. Он ставит VoidshieldBastion, а замена в Heroes появляется только на уровень 5. Ранний SkitariiMarshal доступен уже на уровень 1 вне этой очереди.

**Power Surge.** База 20I, перезарядка 6, действие на три хода на выбранной городской клетке. Для зданий без штаб — +33% производства и +66% E/F/O, исследований, влияния и лояльности. BlessedConduits уменьшает перезарядку вдвое. ThermoExchangeEfficiency добавляет ещё 5% и 10% соответственно. Одна работающая исследование с выходом 6 даёт расчётную прибавку 11,88 за три хода до остальных модификаторов. Две такие постройки на клетке удваивают прибавку. Отслеживайте, пересекает ли это порог завершения технологии.

**Два набора усилений.** На Onager есть DoctrinaImperatives. У KataphronBreacher и Neutral/KastelanRobot — CanticlesOfTheOmnissiah. У гимнов проверяйте отдельно источник ранга и получателя.

| Императив | Эффект на два хода | Риск без ControlEdict |
|---|---|---|
| Bulwark уровень 1 | +2 брони | −1 движения |
| Protector уровень 3 | +2 точности стрельбы | −2 брони |
| Aggressor уровень 6 | +1 движения | −2 точности |
| Conqueror уровень 7 | +2 точности вблизи | −1 обзора |

У императивов база 4I и перезарядка 3. У гимнов базовая перезарядка 5. Shroudpsalm уровень 2 снижает точность выбранного врага на 25–100% по рангу, BenedictionOfOmniscience уровень 3 за базовые 7I на один ход даёт выбранному союзному отряду AdMech Feel No Pain от 0,21 до 0,51 по рангу. Litany уровень 4 наносит урон, Incantation уровень 5 поддерживает мораль. Сравните защиту одной дорогой цели с подавлением опасного стрелка.

**Развилка уровень 5.** Heroes открывает повторный найм Datasmith. Для Dominus, Manipulus и робота проверьте и отдельные исследования, у которых Heroes встречается в requiredUpgrades. Через AdvancedVehicles на уровень 6 робот доступен без отдельного условия на действии. Monastery требует три слота и трёх работников, даёт 14E и P12 за 3O в ход. Сначала посчитайте, какие здания придётся выключить.

У VoidshieldBastion 40 HP, ProjectedVoidShield, Transport и два стрелковых профиля дальности 2. Сравните с выдвижением того же Datasmith за наступающими роботами.

### Город и производство

**Старт** — 1 × CyberneticaDatasmith, 2 × SkitariiVanguard. Ресурсы — 25E 25F 50O 25I. Базовые бонусы штаба — 6E 6F 6O 6I 6 исслед. 17 лояльн. 6 лимита.

| Здание | T | Цена | Содержание | Работники / слоты | Базовый выход |
|---|---|---|---|---|---|
| пища | 0 | P24 30O | 1E | 1 / 1 | 6F |
| руда | 0 | P24 30O | 1E | 1 / 1 | 6O |
| энергия | 0 | P24 30O | 1O | 1 / 1 | 6E |
| исследование | 0 | P24 30O | 1E | 1 / 1 | 6 исслед. |
| влияние | 0 | P24 30O | 1E | 1 / 1 | 6I |
| лояльность | 0 | P30 40O | 2E | 1 / 1 | 6 лояльн. |
| Housing | 0 | P30 40O | 2E | 0 / 1 | 6 лимита |
| Infantry | 0 | P36 50O | 2E | 1 / 1 | P6 2F 2 лимита |
| Vehicles | 1 | P36 50O | 2E | 1 / 1 | P6 2O 2 исслед. |
| строительство | 4 | P48 80O | 3E | 1 / 1 | P6 2F 2O 2I |
| Heroes | 5 | P36 50O | 2E | 1 / 1 | P6 2I 2 лояльн. |
| AdvancedInfantry | 5 | P36 50O | 2E | 2 / 2 | P12 4F 4I |
| AdvancedVehicles | 6 | P48 80O | 4E | 2 / 2 | P12 4O 4I |
| Monastery | 6 | P60 90O | 3O | 3 / 3 | P12 14E |

### Два варианта развития

| Порог | Очереди и такты | Стройка · работники/слоты | Войска / за ход | Остаток за ход | Такты группы |
|---|---|---|---|---|---|
| уровень 1 | Infantry → SkitariiVanguard (5)<br>Vehicles → IronstriderBallistarius (6), SydonianDragoon (6) | P72 100O · 2/2 | P102 15F 95O / 1.5F 3.5O | -2E +4.5F +6.5O +8I | 12 |
| уровень 5 | Heroes → KastelanRobot (7)<br>AdvancedInfantry → KataphronBreacher (4)<br>Vehicles → OnagerDunecrawler (7) | P108 150O · 4/4 | P126 30E 30F 120O / 1.5E 3F 4.5O | -5.5E +5F +5.5O +14I | 7 |

**Порядок вложений.** При открытом подходе стройте Vehicles к уровень 1, используйте двух стартовых Vanguard. При раннем контакте сначала Infantry. В обоих составах одна энергия выводит E в плюс, во втором останется всего 0,5E. Ранний исследование ради уровень 5 съест этот запас. Перенос KastelanRobot в AdvancedVehicles на уровень 6 освобождает Heroes для замены Datasmith.

#### Выбор цели

| Профиль · дальность | П2 | П6 | П8 | П10 | Т6 | М10 | У10, % | П8/P42 |
|---|---|---|---|---|---|---|---|---|
| SkitariiVanguard · 2 | 9,2 | 5,8 | 4,2 | 2,5 | 5,8 | 2,5 | 2,6 | 5,8 |
| IronstriderBallistarius · 3 | 6,7 | 4,4 | 3,3 | 2,2 | 4,4 | 2,2 | 2,3 | 3,9 |
| KataphronBreacher · 2 | 4,0 | 3,5 | 2,5 | 1,5 | 12,0 | 1,5 | 12,5 | 2,5 |

**Конкуренция и баланс.** Ironstrider уступает Vanguard по П8 за такт производства при одинаковой скорости, но две атаки с трёх клеток дают 6,7 до округления против 4,2 за один ответ. На уровень 5 HeavyArcRifle у Breacher даёт 12 по машине с бронёй 6 против 3,5 по одиночной цели той же брони без техника. Второго Breacher берите только после проверки черты цели. Для баланса измерьте, хватает ли поддержки из разных групп усилений, чтобы обойти это ограничение против монстров.

[Расчёт и ограничения](#семь-контрольных-целей) · [Карта решений](#1-карта-решений)

</details>

<details>
<summary>Справочник для сверки с XML — названия, исследования, сроки и содержание</summary>

| Уровень | Название в игре | Код отряда | Здание → исследование | Цена / содержание | Такты · расходы за пять ходов |
|---|---|---|---|---|---|
| 0 | Авангард скитариев | `SkitariiVanguard` | Infantry | P30 15F 15O / 1.5F | 5 · 22.5F 15O |
| 1 | Железоходы-баллистарии | `IronstriderBallistarius` | Vehicles | P36 40O / 1.5O | 6 · 47.5O |
| 1 | Скитарий Маршал | `SkitariiMarshal` | Infantry → SkitariiMarshal | P36 20F 20O 80I / 2F | 6 · 30F 20O 80I |
| 1 | Сидонский драгун | `SydonianDragoon` | Vehicles → SydonianDragoon | P36 40O / 2O | 6 · 50O |
| 2 | Сернистые Гончие Церберуса | `SerberysSulphurhound` | Infantry → SerberysSulphurhound | P36 20F 20O / 2.5F | 6 · 32.5F 20O |
| 2 | Скорпиус Дюноходец | `SkorpiusDunerider` | Vehicles → SkorpiusDunerider | P36 40O / 2O | 6 · 50O |
| 3 | Птераксии-стерилизаторы | `PteraxiiSterylizor` | Infantry → PteraxiiSterylizor | P36 20F 20O / 2.5F | 6 · 32.5F 20O |
| 3 | Скитарии-егеря | `SkitariiRanger` | Infantry → SkitariiRanger | P42 30F 30O / 3F | 7 · 45F 30O |
| 4 | Синдерфанг | `Cinderfang` | Vehicles → Cinderfang | P42 60O / 3O | 7 · 75O |
| 5 | Инфокузнец Кибернетика | `CyberneticaDatasmith` | Heroes | P36 20E 20F / 1E 1F | 6 · 25E 25F |
| 5 | Робот Кастелян | `KastelanRobot` | Heroes → KastelanRobot, AdvancedVehicles (уровень 6) | P42 30E 30O / 1.5E 1.5O | 7/4 · 37.5E 37.5O |
| 5 | Катафроны-прорывники | `KataphronBreacher` | AdvancedInfantry | P42 30F 30O / 3F | 4 · 45F 30O |
| 5 | Дюнные ползуны Онагр | `OnagerDunecrawler` | Vehicles → OnagerDunecrawler | P42 60O / 3O | 7 · 75O |
| 5 | Сикарийские разведчики | `SicarianInfiltrator` | Infantry → SicarianInfiltrator | P42 30F 30O / 3F | 7 · 45F 30O |
| 5 | Техножрец-доминус | `TechPriestDominus` | Heroes → TechPriestDominus | P42 30E 30F 120I / 1.5E 1.5F | 7 · 37.5E 37.5F 120I |
| 5 | Техножрец Манипулус | `TechPriestManipulus` | Heroes → TechPriestManipulus | P42 30E 30F 120I / 1.5E 1.5F | 7 · 37.5E 37.5F 120I |
| 6 | Археоптер Трансвектор | `ArchaeopterTransvector` | AdvancedVehicles | P42 30E 30O / 1.5E 1.5O | 4 · 37.5E 37.5O |
| 6 | Электрожрецы-фульгуриты | `FulguriteElectroPriest` | Monastery | P48 20E 20F / 2E 2F | 4 · 30E 30F |
| 7 | Оруженосец «Хельверин» | `ArmigerHelverin` | AdvancedVehicles → ArmigerHelverin | P54 60E 60O / 3E 3O | 5 · 75E 75O |
| 7 | Катафроны-уничтожители | `KataphronDestroyer` | AdvancedInfantry → KataphronDestroyer | P48 40F 40O / 4F | 4 · 60F 40O |
| 7 | Сикарийские ловцы | `SicarianRuststalker` | AdvancedInfantry → SicarianRuststalker | P54 50F 50O / 5F | 5 · 75F 50O |
| 8 | Археоптер Стратохищник | `ArchaeopterStratoraptor` | AdvancedVehicles → ArchaeopterStratoraptor | P54 60E 60O / 3E 3O | 5 · 75E 75O |
| 8 | Скорпиус Дезинтегратор | `SkorpiusDisintegrator` | AdvancedInfantry → SkorpiusDisintegrator | P54 120O / 6O | 5 · 150O |
| 10 | Рыцарь-крестоносец | `KnightCrusader` | AdvancedVehicles → KnightCrusader | P66 120E 120O / 6E 6O | 6 · 150E 150O |

</details>

<details>
<summary>Технические профили — характеристики, оружие и способности</summary>

| Юнит | Число × HP · броня · мораль · ход | Точность Б/Д · атаки Б · сила | Оружие · дальность (атаки × урон / пробитие) | Действия · T / перезарядка |
|---|---|---|---|---|
| SkitariiVanguard | 5×2 · 6 · 6 · 3 | 6/8 · 1 · 1 | RadiumCarbine·2 (3×1/1) | OrbsOfTheOmnissiah·уровень 3/10, RadSaturation |
| IronstriderBallistarius | 1×16 · 7 · 10 · 3 | 8/8 · 1 · – | TwinLinkedCognisAutocannon·3 (4×2/2) | BroadSpectrumDataTether·уровень 7, hammerOfWrath·T10/3 |
| SkitariiMarshal | 1×14 · 6 · 12 · 3 | 10/10 · 1 · 1 | RadiumSerpenta·1 (1×1/0), ControlStave | OrbsOfTheOmnissiah·уровень 3/10, GiftOfTheOmnissiah, CyberneticaEnhancement/3, ServoSkullUplink, EnrichedRounds/2 |
| SydonianDragoon | 1×16 · 7 · 10 · 3 | 8/8 · 2 · 2 | TaserLance | BroadSpectrumDataTether·уровень 7, hammerOfWrath·T10/3 |
| SerberysSulphurhound | 2×10 · 6 · 6 · 4 | 6/8 · 1 · 1 | 2×PhosphorPistol·1 (1×1/2), SulphurBreath·1 (1×1/2) | OrbsOfTheOmnissiah·уровень 3/10, RadSaturation |
| SkorpiusDunerider | 1×24 · 8 · 10 · 4 | 2/8 · 2 · – | TwinLinkedCognisHeavyStubber·2 (3×3/0), 2×HeavyStubberArray·2 (3×2/0) | BroadSpectrumDataTether·уровень 7 |
| PteraxiiSterylizor | 4×3.5 · 6 · 6 · 4 | 8/8 · 1.5 · 1.5 | PhosphorTorch·1 (1×1.5/2) | OrbsOfTheOmnissiah·уровень 3/10, jumpPack/3 |
| SkitariiRanger | 5×2.6 · 6 · 6 · 3 | 6/8 · 1 · 1 | TransuranicArquebus·3 (2×1/4) | scout/3, OrbsOfTheOmnissiah·уровень 3/10 |
| Cinderfang | 1×30 · 6 · 8 · 4 | 6/8 · 0 · – | MeltaCannon·2 (1×6/8), HeavyPhosphorBlaster·2 (3×3/4) | createSmokeScreen·уровень 6/10, BroadSpectrumDataTether·уровень 7 |
| CyberneticaDatasmith | 1×9 · 8 · 12 · 3 | 6/8 · 1 · 1.5 | GammaPistol·1 (1×3/6), Dataspike, PowerFist | foundCity, ClearTile/1, MasterOfMachines/1, ReprogramKastelanRobot/10, constructImperialStrongpoint·уровень 6/10 |
| KastelanRobot | 1×24 · 8 · 6 · 3 | 6/8 · 2 · 3 | TwinLinkedHeavyPhosphorBlaster·2 (3×3/4), IncendineCombustor·1 (1×1.5/1), HeavyPhosphorBlasterKastelan·2 (3×3/4) | BroadSpectrumDataTether·уровень 7, hammerOfWrath·T10/3 |
| KataphronBreacher | 2×8 · 8 · 10 · 3 | 6/6 · 1 · 2 | HeavyArcRifle·2 (2×3/1), ArcClaw | — |
| OnagerDunecrawler | 1×30 · 8 · 10 · 3 | 6/8 · 1 · – | TwinLinkedIcarusAutocannon·3 (2×4/2), DaedalusMissileLauncher·3 (1×5/6), GatlingRocketLauncher·3 (5×3/2), CognisHeavyStubber·2 (3×1.5/0) | BroadSpectrumDataTether·уровень 7, hammerOfWrath·T10/3 |
| SicarianInfiltrator | 3×6 · 6 · 6 · 3 | 8/8 · 1 · 1.5 | FlechetteBlaster·2 (5×0.7/2), TaserGoad | OrbsOfTheOmnissiah·уровень 3/10, VoicesInTheCode |
| TechPriestDominus | 1×18 · 8 · 12 · 3 | 8/10 · 1 · 1.5 | PowerAxe, Dataspike, PhosphorSerpenta·2 (1×2/2), VolkiteBlaster·2 (3×3/1) | MasterOfMachines/1, ReprogramKastelanRobot/10, DigitalWeapons/3, Armorbane/3, Scryerskull/3–1, DeployBreacher/5 |
| TechPriestManipulus | 1×12 · 8 · 12 · 3 | 8/10 · 1 · 1.5 | MagnarailLance·2 (1×4/6), ManipulusMechadendrites, OmnissianStaff | MasterOfMachines/1, TechAdept/3, GalvanicAegis/2, ReprogramKastelanRobot/10, ElectroShocked/3–1, GalvanicField/5 |
| ArchaeopterTransvector | 1×24 · 8 · 12 · 6 | 4/8 · 2 · – | TwinLinkedCognisHeavyStubber·2 (3×3/0), 2×CognisHeavyStubber·2 (3×1.5/0) | jink/3, BroadSpectrumDataTether·уровень 7 |
| FulguriteElectroPriest | 4×4 · 0 · 12 · 3 | 8/6 · 3 · 1.5 | ElectroleechStave | hammerOfWrath·T10/3, OrbsOfTheOmnissiah·уровень 3/10 |
| ArmigerHelverin | 1×56 · 6 · 10 · 3 | 8/8 · 2 · 3 | 2×ArmigerAutocannon·2 (4×4/4), Meltagun·2 (1×6/8) | hammerOfWrath·T10/3, BroadSpectrumDataTether·уровень 7 |
| KataphronDestroyer | 3×8 · 6 · 10 · 3 | 6/6 · 1 · 2 | HeavyGravCannon·2 (5×2.5/6), PhosphorBlaster·2 (1×2/2) | — |
| SicarianRuststalker | 4×7.5 · 6 · 6 · 3 | 8/8 · 1.5 · 1.5 | TransonicBlade, TransonicBlade | VoicesInTheCode |
| ArchaeopterStratoraptor | 1×24 · 8 · 12 · 6 | 4/8 · 2 · – | 2×HeavyPhosphorBlaster·2 (3×3/4), TwinLinkedCognisLascannon·3 (1×8/6), 2×CognisHeavyStubber·2 (3×1.5/0) | jink/3, BroadSpectrumDataTether·уровень 7 |
| SkorpiusDisintegrator | 1×48 · 8 · 10 · 4 | 2/8 · 2 · – | FerrumiteCannon·3 (3×6/6), DisruptorMissileLauncher·2 (3×4/4), 3×CognisHeavyStubber·2 (3×1.5/0) | BroadSpectrumDataTether·уровень 7 |
| KnightCrusader | 1×72 · 8 · 10 · 3 | 8/8 · 2 · 12 | AvengerGatlingCannonKnightCrusader·2 (6×3/4), RapidFireBattleCannonKnightCrusader·2 (2×3/4), 2×HeavyStubber·2 (3×1.5/0), HeavyFlamer·1 (1×2/2), TwinLinkedIcarusAutocannon·3 (2×4/2) | auraOfFear, BroadSpectrumDataTether·уровень 7, hammerOfWrath·T10/3, stomp/1 |

</details>

<details>
<summary>Технический справочник — черты и маркеры</summary>

| Юнит | Черты без requiredUpgrade в списке traits |
|---|---|
| SkitariiVanguard | DoctrinaImperatives, Bionics |
| IronstriderBallistarius | Bionics, DoctrinaImperatives, Dunestrider, OpenTopped, PrecisionShots, техника, Walker |
| SkitariiMarshal | DoctrinaImperatives, FeelNoPain, Hero |
| SydonianDragoon | Bionics, DoctrinaImperatives, Dunestrider, IncenseCloud, OpenTopped, техника, Walker |
| SerberysSulphurhound | DoctrinaImperatives, FeelNoPain |
| SkorpiusDunerider | AssaultVehicle, DoctrinaImperatives, OpenTopped, машина на антигравитационной подушке, Transport, техника |
| PteraxiiSterylizor | DoctrinaImperatives, Bulky, Bionics, MoveThroughCover |
| SkitariiRanger | DoctrinaImperatives, Bionics, MoveThroughCover, неутомимость |
| Cinderfang | DoctrinaImperatives, EmanatusForceField, Tank, техника |
| CyberneticaDatasmith | CanticlesOfTheOmnissiah, FeelNoPain |
| KastelanRobot | CanticlesOfTheOmnissiah, Fearless, FeelNoPain, RepulsorGrid, техника, Walker |
| KataphronBreacher | CanticlesOfTheOmnissiah, Bionics, неутомимость, MoveThroughCover, VeryBulky |
| OnagerDunecrawler | DoctrinaImperatives, EmanatusForceField, MoveThroughCover, техника, Walker |
| SicarianInfiltrator | Bulky, DoctrinaImperatives, Dunestrider, BattleFocus, FeelNoPain, Infiltrate, Stealth, MoveThroughCover |
| TechPriestDominus | CanticlesOfTheOmnissiah, FeelNoPain, Hero, неутомимость |
| TechPriestManipulus | CanticlesOfTheOmnissiah, FeelNoPain, Hero, неутомимость |
| ArchaeopterTransvector | DoctrinaImperatives, летательный аппарат, Transport, техника |
| FulguriteElectroPriest | CanticlesOfTheOmnissiah, FeelNoPain, Zealot, SiphonVigour, VoltagheistField |
| ArmigerHelverin | CanticlesOfTheOmnissiah, IonShield, техника, Walker |
| KataphronDestroyer | CanticlesOfTheOmnissiah, Bionics, неутомимость, MoveThroughCover, VeryBulky |
| SicarianRuststalker | Bulky, DoctrinaImperatives, Dunestrider, FeelNoPain, FuriousCharge |
| ArchaeopterStratoraptor | DoctrinaImperatives, летательный аппарат, техника |
| SkorpiusDisintegrator | DoctrinaImperatives, машина на антигравитационной подушке, Tank, техника |
| KnightCrusader | CanticlesOfTheOmnissiah, IonShield, MoveThroughCover, Strikedown, SuperHeavy, техника, Walker |

</details>

## Космодесант Хаоса

**На старте** — 1 × Космодесантники Хаоса, 2 × Культисты Хаоса.

Сохраните культистов для второго города. На третьем уровне поставьте разорителей за пехотой. Если противник прячется в укрытиях, на четвёртом уровне добавьте шумодесантников. Берсерков подвозите к стрелкам на «Носороге».

**Вопрос для теста.** Когда шумодесантники выгоднее разорителей, несмотря на меньшую дальность?

| Уровень | Отряд | Как использовать | Где нанять | Цена |
|---|---|---|---|---|
| 0 | **Культисты Хаоса** | Сохраните культистов для основания города или поставьте укрепление на подступах | Культ Хаоса<br>Поляна Скорби (ур. 3) | 10 эн., 10 пищи |
| 1 | **Носорог Хаоса** | Доставьте берсерков к противнику, чтобы они не шли под огнём пешком | Проклятый Фабрикатор | 40 руды |
| 1 | **Космодесантники Хаоса** | Удерживайте центр. Выберите метку Хаоса, когда увидите состав противника | Абоминаторный генолаб | 20 пищи, 20 руды |
| 2 | **Лорд Хаоса** | Добивайте ослабленные отряды ради даров Хаоса | Абоминаторный генолаб | 30 пищи, 30 руды, 120 влияния |
| 2 | **Темные последователи** | Поддерживайте героя за линией культистов | Культ Хаоса | 20 эн., 20 пищи |
| 2 | **Возвышенный чумной зомби** | Задержите врага на подходе к более дорогой пехоте | Культ Хаоса | 15 эн., 15 пищи |
| 2 | **Варп-кузнец** | Ремонтируйте машины в затяжном наступлении | Проклятый Фабрикатор | 30 эн., 30 руды, 120 влияния |
| 3 | **Отродье Хаоса** | Занимайте выход из прохода | Культ Хаоса | 25 эн., 25 пищи |
| 3 | **Разорители** | Остановитесь в трёх клетках от цели. После движения точность падает | Абоминаторный генолаб | 30 пищи, 30 руды |
| 3 | **Магистр Одержимости** | Поддерживайте демоническую группу | Культ Хаоса | 30 эн., 30 пищи, 120 влияния |
| 3 | **Чумные десантники** | Удерживайте проход и восстанавливайте здоровье между атаками | Абоминаторный генолаб | 30 пищи, 30 руды |
| 3 | **Гибельный ползун** | Ведите огонь рядом с наступающей пехотой | Проклятый Фабрикатор | 60 руды |
| 4 | **Хелбрут** | Перехватите врагов, прорвавшихся к разорителям | Проклятый Фабрикатор | 30 эн., 30 руды |
| 4 | **Берсерки Кхорна** | Атакуйте, когда противник уже потратил ответный огонь на другой отряд | Абоминаторный генолаб | 30 пищи, 30 руды |
| 4 | **Шумодесантники** | Обстреливайте пехоту в укрытии. Оружие игнорирует его защиту | Абоминаторный генолаб | 30 пищи, 30 руды |
| 5 | **Князь демонов** | Усиливайте прорыв и раздавайте дары | Зал Вечноизбранных | 60 эн., 60 руды, 240 влияния |
| 5 | **Бойцовый дьявол** | Сокрушайте машины на короткой дистанции | Тёмная кузница | 80 руды |
| 5 | **Рубриканты** | Стреляйте по бронированной пехоте из-за спин союзников | Зал Вечноизбранных | 30 эн., 30 пищи |
| 6 | **Стальной дьявол** | Ведите огонь по тяжёлой цели за заслоном | Тёмная кузница | 80 руды |
| 6 | **Мутанты** | Подведите к группе врагов и примените способность, поражающую ближайшие отряды | Культ Хаоса | 60 эн., 40 пищи |
| 6 | **Варповые когти** | Прыгайте к стрелкам на второй линии | Зал Вечноизбранных | 40 эн., 20 пищи, 20 руды |
| 7 | **Терминаторы Хаоса** | Удерживайте захваченный участок | Зал Вечноизбранных | 40 эн., 20 пищи, 20 руды |
| 7 | **Осквернитель** | Сочетайте обстрел с защитой от прорыва | Тёмная кузница | 120 руды |
| 7 | **Хель-драконы** | Облетите передовую и атакуйте пехоту в тылу | Тёмная кузница | 60 эн., 60 руды |
| 8 | **Ленд-рейдер Хаоса** | Доставляйте элиту к линии обороны | Тёмная кузница | 160 руды |
| 8 | **Облитераторы** | Меняйте оружие в зависимости от того, стреляете по пехоте или технике | Зал Вечноизбранных | 60 эн., 30 пищи, 30 руды |
| 10 | **Большой медный скорпион** | Пробейте проход в обороне для следующей волны пехоты | Тёмная кузница | 240 руды |

[К списку фракций](#1-карта-решений) · [Противостояния](#противостояния)

<details>
<summary>Тактика, экономика и расчёты по файлам игры</summary>

**Экономика.** Стартовый Marine прикрывает двух Cultist. Пополнение культистов идёт из Heroes уже на уровень 0, Marine — через Infantry уровень 1, Rhino — Vehicles уровень 1. Не переносите сюда очередь Cult демонов. Дополнительный Cultist стоит P24, 10E и 10F. Выбор между новым городом, NoctilithCrown и сохранением заслона особенно важен, пока пехотная очередь занята.

Городские обряды Pestilence уровень 1, Change уровень 4 и Blood уровень 5 дают модификаторы +33% соответственно к пище, науке и руде, а также к производству предусмотренных чертой зданий. UnholyPleasure уровень 8 усиливает влияние и лояльность. Выбирайте обряд до начала серии заказов. У действий перезарядка 10.

**Специализация.** В Factions/Космодесант Хаоса четыре действия без базовой цены и с нулевой перезарядкой. Для обычного Marine проверяются принадлежность, отсутствие укрепление и четырёх меток. Именной маркер Undivided из мод Chaos Demons здесь не требуется.

| Метка | Выгода | Уязвимость и применение |
|---|---|---|
| Кхорн | +25% атак, +0,25 защиты вблизи | −3 брони. У уже отмеченного Berzerker сырые 9 превращаются в 6 до других эффектов. BloodForTheBloodGod даёт lifeStealFactor +0,33. Подвозите под защитой Rhino |
| Нургл | +25% HP, действие добавляет Regeneration | −1 движения. PlagueMarine с обеими чертами держит проход, но плохо преследует |
| Слаанеш | +1 движения, действие выдаёт HarbringerOfLust с +50% урона по целям ниже половины HP | −25% HP. У NoiseMarine врождённая метка даёт 15 HP на группу вместо сырых 20. Дополнительный эффект кнопки проверять отдельно |
| Тзинч | +0,17 Feel No Pain, действие добавляет SoulBlaze | +50% к meleeDamageTaken. RubricMarine с этими чертами нужен заслон |

**Иконы.** Все пять действий отсекают уже имеющих Fearless, Infiltrate или одну из трёх профильных икон. Поэтому NoiseMarine с врождённым Fearless не годится для IconOfExcess. На отмеченном обычном Marine сравните Vengeance уровень 5 (Fearless), Despair уровень 6 (возврат 0,25 урона вблизи), Flame уровень 6 (выдаёт Infiltrate), Excess уровень 7 (consumedMovement max 0) и Wrath уровень 7 (+25% атак при перевесе врагов в радиусе 1).

**Проверка связок.** У NoiseMarine есть MaliciousVolleys. Удвоение rangedAttacks требует неподвижности, расстояния больше 1 и черты RapidFire у оружия. В SonicBlaster указаны Assault, IgnoresCover и Salvo, прямого RapidFire нет. До проверки не включайте удвоение в расчёт. У KhorneBerzerker BloodRage даёт +1 движения и игнорирование зоны контроля. Для WorthyOffering проверяйте союзных ChampionOfChaos и множитель шанса от +25% до +75% по рангу. GiftOfMutation вызывает случайный дар и удаляет себя при обработке хода.

**Поздний бой.** Rubric и DaemonPrince конкурируют за AdvancedInfantry уровень 5, причём принц требует ещё 240I. Maulerfiend выходит из другой очереди. При плотной обороне сначала обеспечьте доставку ударной группы. Для WorthyOffering и BoonOfMutation ведите журнал получателей и случайных результатов, иначе удачный герой исказит оценку всей фракции.

У NoctilithCrown 24 HP, LashingWarpEnergies дальности 2, LoathsomeAura и MalevolentLocus. Для обряда на десять ходов нужен один житель. Проверяйте, останется ли персонал в зданиях, которые получат бонус.

### Город и производство

**Старт** — 1 × космодесантник Хаоса, 2 × культист Хаоса. Ресурсы — 25E 25F 50O 25I. Базовые бонусы штаба — 6E 6F 6O 6I 6 исслед. 17 лояльн. 6 лимита.

| Здание | T | Цена | Содержание | Работники / слоты | Базовый выход |
|---|---|---|---|---|---|
| пища | 0 | P24 30O | 1E | 1 / 1 | 6F |
| руда | 0 | P24 30O | 1E | 1 / 1 | 6O |
| энергия | 0 | P24 30O | 1O | 1 / 1 | 6E |
| исследование | 0 | P24 30O | 1E | 1 / 1 | 6 исслед. |
| влияние | 0 | P24 30O | 1E | 1 / 1 | 6I |
| Housing | 0 | P30 40O | 2E | 0 / 1 | 6 лимита |
| Heroes | 0 | P36 50O | 2E | 1 / 1 | P6 2F 2 лояльн. |
| Infantry | 1 | P36 50O | 2E | 1 / 1 | P6 2I 2 лимита |
| Vehicles | 1 | P36 50O | 2E | 1 / 1 | P6 2O 2I |
| лояльность | 3 | P48 90O | 4E | 1 / 2 | P6 10 лояльн. |
| строительство | 4 | P48 80O | 3E | 1 / 1 | P6 2F 2O 2I |
| AdvancedInfantry | 5 | P48 80O | 4E | 2 / 2 | P12 4F 2I 2 лимита |
| AdvancedVehicles | 5 | P48 80O | 4E | 2 / 2 | P12 4O 2I 2 исслед. |

Без обычной позиции исследования в этой цепочке — Aircraft.

### Два варианта развития

| Порог | Очереди и такты | Стройка · работники/слоты | Войска / за ход | Остаток за ход | Такты группы |
|---|---|---|---|---|---|
| уровень 3 | Heroes → культист Хаоса (4)<br>Infantry → космодесантник Хаоса (6), разоритель (7) | P72 100O · 2/2 | P102 10E 60F 50O / 6F | -1E +0F +8O +10I | 13 |
| уровень 5 | Vehicles → ChaosRhino (5)<br>Infantry → KhorneBerzerker (6)<br>AdvancedInfantry → RubricMarine (4) | P120 180O · 4/4 | P108 30E 60F 70O / 1.5E 4.5F 2O | -6.5E +3.5F +8O +14I | 6 |

**Порядок вложений.** При угрозе городу сохраните культиста, начните с Heroes и готовьте Infantry к уровень 1. Для экспансии отдельно отложите цену основания. Первой группе энергия вернёт запас E, но при нулевом F следующий наём потребует пища. Для второй группы одной энергия мало на 0,5E. Отложите Vehicles, если Rhino не сокращает путь до контакта.

#### Выбор цели

| Профиль · дальность | П2 | П6 | П8 | П10 | Т6 | М10 | У10, % | П8/P42 |
|---|---|---|---|---|---|---|---|---|
| космодесантник Хаоса · 2 | 9,2 | 5,8 | 4,2 | 2,5 | 5,8 | 2,5 | 2,6 | 4,9 |
| разоритель · 3 | 8,0 | 10,7 | 8,0 | 5,3 | 10,7 | 5,3 | 5,6 | 8,0 |
| KhorneBerzerker · Б | 10,9 | 7,3 | 5,5 | 3,6 | 7,3 | 3,6 | 3,8 | 6,4 |
| NoiseMarine · 2 | 13,3 | 13,3 | 12,2 | 10,0 | 13,3 | 10,0 | 10,4 | 12,2 |
| RubricMarine · 2 | 13,3 | 11,1 | 8,9 | 6,7 | 11,1 | 6,7 | 6,9 | 8,9 |

**Конкуренция и баланс.** Против П8 лишний залп разоритель с третьей клетки даёт больше, чем разница между ним и Rubric за несколько ходов на позиции. Зато после движения у разоритель остаётся 4 против 8,9 у Rubric. При равных P42 и 30F 30O особенно опасен NoiseMarine уровень 4. Его 12,2 по П8 и IgnoresCover оставляют разоритель преимущество дальности, а Rubric — более быстрый выпуск из готовой очереди и InfernalFusillade. На уровень 4 Berzerker нужен ради доступа к стрелкам, его базовые 5,5 сами по себе не окупят пропущенный ход атаки. Проверьте стоимость смены специализации на двух последовательных боях с разным составом противника и запишите, кто действительно получил икону.

[Расчёт и ограничения](#семь-контрольных-целей) · [Карта решений](#1-карта-решений)

</details>

<details>
<summary>Справочник для сверки с XML — названия, исследования, сроки и содержание</summary>

| Уровень | Название в игре | Код отряда | Здание → исследование | Цена / содержание | Такты · расходы за пять ходов |
|---|---|---|---|---|---|
| 0 | Культисты Хаоса | `культист Хаоса` | Heroes, лояльность (уровень 3) | P24 10E 10F / 1F | 4/4 · 10E 15F |
| 1 | Носорог Хаоса | `ChaosRhino` | Vehicles | P30 40O / 2O | 5 · 50O |
| 1 | Космодесантники Хаоса | `космодесантник Хаоса` | Infantry | P36 20F 20O / 2F | 6 · 30F 20O |
| 2 | Лорд Хаоса | `ChaosLord` | Infantry → ChaosLord | P42 30F 30O 120I / 1.5F 1.5O | 7 · 37.5F 37.5O 120I |
| 2 | Темные последователи | `DarkDisciple` | Heroes → DarkDisciple | P36 20E 20F / 0.75E 0.75F | 6 · 23.75E 23.75F |
| 2 | Возвышенный чумной зомби | `ExaltedPoxwalker` | Heroes → ExaltedPoxwalker | P30 15E 15F / 0.75E 0.75F | 5 · 18.75E 18.75F |
| 2 | Варп-кузнец | `Warpsmith` | Vehicles → Warpsmith | P42 30E 30O 120I / 1.5E 1.5O | 7 · 37.5E 37.5O 120I |
| 3 | Отродье Хаоса | `ChaosSpawn` | Heroes → ChaosSpawn | P39 25E 25F / 1.25E 1.25F | 7 · 31.25E 31.25F |
| 3 | Разорители | `разоритель` | Infantry → разоритель | P42 30F 30O / 3F | 7 · 45F 30O |
| 3 | Магистр Одержимости | `MasterOfPossession` | Heroes → MasterOfPossession | P42 30E 30F 120I / 1.5E 1.5F | 7 · 37.5E 37.5F 120I |
| 3 | Чумные десантники | `PlagueMarine` | Infantry → PlagueMarine | P42 30F 30O / 3F | 7 · 45F 30O |
| 3 | Гибельный ползун | `Venomcrawler` | Vehicles → Venomcrawler | P42 60O / 3O | 7 · 75O |
| 4 | Хелбрут | `Helbrute` | Vehicles → Helbrute | P42 30E 30O / 1.5E 1.5O | 7 · 37.5E 37.5O |
| 4 | Берсерки Кхорна | `KhorneBerzerker` | Infantry → KhorneBerzerker | P36 30F 30O / 3F | 6 · 45F 30O |
| 4 | Шумодесантники | `NoiseMarine` | Infantry → NoiseMarine | P42 30F 30O / 3F | 7 · 45F 30O |
| 5 | Князь демонов | `DaemonPrince` | AdvancedInfantry | P54 60E 60O 240I / 3E 3O | 5 · 75E 75O 240I |
| 5 | Бойцовый дьявол | `Maulerfiend` | AdvancedVehicles | P48 80O / 4O | 4 · 100O |
| 5 | Рубриканты | `RubricMarine` | AdvancedInfantry | P42 30E 30F / 1.5E 1.5F | 4 · 37.5E 37.5F |
| 6 | Стальной дьявол | `Forgefiend` | AdvancedVehicles → Forgefiend | P48 80O / 4O | 4 · 100O |
| 6 | Мутанты | `Mutant` | Heroes → Mutant | P54 60E 40F / 3E 2F | 9 · 75E 50F |
| 6 | Варповые когти | `WarpTalon` | AdvancedInfantry → WarpTalon | P48 40E 20F 20O / 2E 1F 1O | 4 · 50E 25F 25O |
| 7 | Терминаторы Хаоса | `ChaosTerminator` | AdvancedInfantry → ChaosTerminator | P48 40E 20F 20O / 2E 1F 1O | 4 · 50E 25F 25O |
| 7 | Осквернитель | `Defiler` | AdvancedVehicles → Defiler | P54 120O / 8O | 5 · 160O |
| 7 | Хель-драконы | `Heldrake` | AdvancedVehicles → Heldrake | P54 60E 60O / 3E 3O | 5 · 75E 75O |
| 8 | Ленд-рейдер Хаоса | `«Лэндрейдер» Хаоса` | AdvancedVehicles → «Лэндрейдер» Хаоса | P60 160O / 8O | 5 · 200O |
| 8 | Облитераторы | `Obliterator` | AdvancedInfantry → Obliterator | P54 60E 30F 30O / 3E 1.5F 1.5O | 5 · 75E 37.5F 37.5O |
| 10 | Большой медный скорпион | `GreaterBrassScorpionOfKhorne` | AdvancedVehicles → GreaterBrassScorpionOfKhorne | P66 240O / 12O | 6 · 300O |

</details>

<details>
<summary>Технические профили — характеристики, оружие и способности</summary>

| Юнит | Число × HP · броня · мораль · ход | Точность Б/Д · атаки Б · сила | Оружие · дальность (атаки × урон / пробитие) | Действия · T / перезарядка |
|---|---|---|---|---|
| культист Хаоса | 10×2 · 2 · 4 · 3 | 8/4 · 1 · 1 | Autopistol·1 (1×1/0), CloseCombatWeapon | foundCity, ClearTile/1, CultistSacrifice, constructNoctilithCrown·уровень 4/10 |
| ChaosRhino | 1×20 · 6 · 10 · 4 | 6/8 · 0 · – | CombiBolter·2 (1×1.5/1), HavocLauncher·3 (2×1.5/1) | DirgeCaster?, SelfRepair/1, createSmokeScreen·уровень 9/10 |
| космодесантник Хаоса | 5×3 · 8 · 8 · 3 | 8/8 · 1.5 · 1.5 | Boltgun·2 (2×1.5/1) | FragGrenade·уровень 2/10, KrakGrenade·уровень 2/10 |
| ChaosLord | 1×18 · 8 · 12 · 3 | 12/10 · 3 · 1.5 | ThunderHammer, PlasmaPistol·1 (1×4/6) | FragGrenade·уровень 2/10, KrakGrenade·уровень 2/10, IchorBlood/2, WorthyOffering, DarkGlory, ExaltedStrike/3 |
| DarkDisciple | 7×2 · 4 · 6 · 3 | 6/6 · 1 · 1 | CloseCombatWeapon | DeferredAbsolution, DarkSorcery/2, Martyrdom/1 |
| ExaltedPoxwalker | 7×3.5 · 0 · 6 · 4 | 6/4 · 1.5 · 2 | CloseCombatWeapon | SkullsquirmBlight |
| Warpsmith | 1×18 · 10 · 12 · 3 | 8/12 · 4 · 1.5 | PowerAxe, BoltPistol·1 (1×1.5/1) | FragGrenade·уровень 2/10, KrakGrenade·уровень 2/10, MasterOfMechanisms/3, ShatterDefences/3–1, Mechatendrils/2, InfernalIndustry |
| ChaosSpawn | 3×8 · 0 · 12 · 4 | 6/6 · 2 · 2 | DaemonClaws | auraOfFear, MindBreakingMutations |
| разоритель | 3×4 · 8 · 8 · 3 | 8/8 · 1.5 · 1.5 | Autocannon·3 (2×4/2) | FragGrenade·уровень 2/10, KrakGrenade·уровень 2/10 |
| MasterOfPossession | 1×18 · 8 · 12 · 3 | 10/8 · 2 · 1.5 | MasterOfPossessionForceStave | auraOfFear, FragGrenade·уровень 2/10, KrakGrenade·уровень 2/10, Sacrifice/1, InfernalPower/3, Possession/5–1, Incursion/5, BindHorror/10 |
| PlagueMarine | 3×7 · 8 · 8 · 4 | 8/8 · 1 · 1.5 | PlagueSpewer·1 (1×2/0) | NurglesGift, BlightGrenade/5 |
| Venomcrawler | 1×24 · 4 · 10 · 3 | 6/6 · 2 · 1 | 2×ExcruciatorCannon·2 (6×1/3), SoulflayerTendrils | auraOfFear, ReservoirOfDaemonicEnergy, DaemonforgeBullets·уровень 5/3 |
| Helbrute | 1×30 · 7 · 10 · 3 | 8/8 · 2 · 2 | PowerScourge, ReaperAutocannon·2 | Daemonforge·уровень 5/3 |
| KhorneBerzerker | 5×4 · 9 · 8 · 3 | 10/6 · 1.75 · 1.5 | Chainsword, BoltPistol·1 (1×1.5/1) | FragGrenade·уровень 2/10, KrakGrenade·уровень 2/10, BloodRage/1 |
| NoiseMarine | 5×4 · 9 · 10 · 3 | 8/8 · 1.5 · 1.5 | SonicBlaster·2 (2×2/7) | FragGrenade·уровень 2/10 |
| DaemonPrince | 1×25 · 8 · 12 · 3 | 12/10 · 3 · 3 | CloseCombatWeapon | auraOfFear, hammerOfWrath/3, PrinceOfChaos, BoonOfMutation/4–2, GiftOfContagion/3, SensoryOverload/5–3/3, GodChosenWarlord/10 |
| Maulerfiend | 1×36 · 5 · 10 · 4 | 10/6 · 1 · 3 | 2×PowerFist, 2×MagmaCutter·2 (1×6/8) | auraOfFear, LasherTendrils, Daemonforge·уровень 5/3 |
| RubricMarine | 5×3 · 8 · 8 · 3 | 8/8 · 1.5 · 1.5 | InfernoBoltgun·2 (2×2/4) | FragGrenade·уровень 2/10, KrakGrenade·уровень 2/10, InfernalFusillade/5 |
| Forgefiend | 1×32 · 5 · 10 · 3 | 6/6 · 2 · 3 | 2×HadesAutocannon·2 (4×6/2) | auraOfFear, DaemonforgeBullets·уровень 6/3 |
| Mutant | 4×10 · 9 · 10 · 3 | 6/6 · 0 · – | CloseCombatWeapon | DeathWail/5, PrometheanRend/3, BoonOfMutation/4 |
| WarpTalon | 5×3 · 8 · 10 · 3 | 8/8 · 1.5 · 1.5 | 2×LightningClaws | auraOfFear, WarpflameStrike/3, FragGrenade·уровень 2/10, KrakGrenade·уровень 2/10 |
| ChaosTerminator | 5×4 · 10 · 10 · 3 | 10/6 · 2 · 1.5 | Boltgun·2 (2×1.5/1), PowerSword | CombiPlasma/3 |
| Defiler | 1×48 · 6 · 10 · 3 | 6/6 · 1 · 6 | BattleCannon·3 (1×6/4), 2×PowerFist, TwinLinkedLascannon·3 (1×8/6), 2×HeavyFlamer·1 (1×2/2) | auraOfFear, Daemonforge·уровень 6/3, createSmokeScreen·уровень 9/10 |
| Heldrake | 1×36 · 8 · 10 · 6 | 6/6 · 0 · – | Baleflamer·1 (3×3/4), MeteoricDescent | auraOfFear, jink/3, Daemonforge·уровень 6/3 |
| «Лэндрейдер» Хаоса | 1×64 · 10 · 12 · 4 | 6/8 · 0 · – | 2×TwinLinkedLascannon·3 (1×8/6), TwinLinkedHeavyBolter·2 (3×2/2), HavocLauncher·3 (2×1.5/1), DestroyerBlades·1 | DirgeCaster?, createSmokeScreen·уровень 9/10 |
| Obliterator | 3×7 · 10 · 10 · 3 | 8/8 · 1 · 1.5 | PowerFist, AssaultCannon·3 (3×3/2) | auraOfFear, cycleWeapon |
| GreaterBrassScorpionOfKhorne | 1×110 · 9 · 12 · 3 | 6/6 · 3 · 12 | ScorpionCannon·2 (10×3/4), 2×HellmawCannon·1 (1×3/4) | auraOfFear, hammerOfWrath·HammerOfWrath?/3, SoulburnerCannon/1, stomp/1 |

</details>

<details>
<summary>Технический справочник — черты и маркеры</summary>

| Юнит | Черты без requiredUpgrade в списке traits |
|---|---|
| культист Хаоса | ChampionOfChaos, LeaderInRange |
| ChaosRhino | Tank, Transport, техника |
| космодесантник Хаоса | ChampionOfChaos, LeaderOfChaos |
| ChaosLord | ChampionOfChaos, LeaderOfChaos, Fearless, Hero |
| DarkDisciple | MarkOfTzeentch, DarkDisciple, ChampionOfChaos, LeaderInRange |
| ExaltedPoxwalker | ChampionOfChaos, UnendingHorde, LeaderInRange, MarkOfNurgle, Regeneration |
| Warpsmith | ChampionOfChaos, LeaderOfChaos, Hero |
| ChaosSpawn | MoveThroughCover, Daemon, MutatedBeyondReason, VeryBulky |
| разоритель | ChampionOfChaos, LeaderOfChaos |
| MasterOfPossession | ChampionOfChaos, Daemon, LeaderOfChaos, Hero, Psyker |
| PlagueMarine | ChampionOfChaos, MarkOfNurgle, Regeneration |
| Venomcrawler | Daemon, Fleet, техника, Walker |
| Helbrute | Crazed, Flail, техника, Walker |
| KhorneBerzerker | BloodForTheBloodGod, ChampionOfChaos, LeaderOfChaos, MarkOfKhorne |
| NoiseMarine | LeaderOfChaos, ChampionOfChaos, Fearless, MaliciousVolleys, MarkOfSlaanesh, TerrifyingCrescendo |
| DaemonPrince | Daemon, Fearless, Hero, LeaderOfChaos, монстр, MoveThroughCover, Psyker, неутомимость, Smash |
| Maulerfiend | Daemon, MoveThroughCover, SiegeCrawler, техника, Walker |
| RubricMarine | AuraOfDarkGlory, ChampionOfChaos, LeaderOfChaos, MarkOfTzeentch, SoulBlaze |
| Forgefiend | Daemon, техника, Walker |
| Mutant | ChampionOfChaos |
| WarpTalon | Bulky, ChampionOfChaos, LeaderOfChaos, Daemon |
| ChaosTerminator | Bulky, ChampionOfChaos, LeaderOfChaos, неутомимость, TerminatorArmour |
| Defiler | Daemon, техника, Walker |
| Heldrake | Daemon, летательный аппарат, ItWillNotDie, техника |
| «Лэндрейдер» Хаоса | AssaultVehicle, Tank, Transport, техника |
| Obliterator | Bulky, Daemon, медленное, но уверенное наступление, LeaderOfChaos |
| GreaterBrassScorpionOfKhorne | Daemon, ItWillNotDie, MultiLeggedTerror, MoveThroughCover, RunesOfTheBloodGod, Smash, Strikedown, SuperHeavy, техника, Walker |

</details>

## Друкхари

**На старте** — 2 × Воины-кабалиты.

Пока ведьмы атакуют стрелков в ближнем бою, подведите кабалитов на расстояние выстрела. Оставьте свободный путь к вратам. Против техники отправляйте бичевателей, против монстров лучше сохранить обычных стрелков.

**Вопрос для теста.** Сколько отрядов успевает вернуться после налёта до подхода подкреплений?

| Уровень | Отряд | Как использовать | Где нанять | Цена |
|---|---|---|---|---|
| 0 | **Воины-кабалиты** | Стреляйте с соседней клетки. Для атаки из-за спин союзников сначала увеличьте дальность | Кабалитская крепость | 15 пищи, 15 руды |
| 0 | **Ведьмы (за руду)** | Вступите в ближний бой со стрелками, пока они не отошли | Кабалитская крепость | 15 пищи, 15 руды |
| 1 | **Суккуб** | Вместе с ведьмами окружите отряд, отставший от основной армии | Кабалитская крепость | 20 пищи, 20 руды, 80 влияния |
| 1 | **Яд** | Подвезите лёгкую ударную группу | Тёмная литейная | 30 руды |
| 1 | **Ведьмы (за энергию)** | Нанимайте за энергию, когда здание пехоты занято. Направьте к стрелкам противника | Ковен ваятелей плоти | 15 эн., 15 пищи |
| 2 | **Разбойники** | Перехватывайте отставшие отряды | Тёмная литейная | 40 руды |
| 2 | **Угробища** | Перекройте узкий проход и держите лекаря рядом | Ковен ваятелей плоти | 20 эн., 20 пищи |
| 3 | **Гемункул** | Держитесь рядом с угробищами, пока они сдерживают наступление | Ковен ваятелей плоти | 30 эн., 30 пищи, 120 влияния |
| 3 | **Мандрагоры** | Обойдите первую линию и атакуйте отряды поддержки | Кабалитская крепость | 30 пищи, 30 руды |
| 4 | **Кронос** | Держитесь рядом с пехотой, которой предстоит несколько боёв подряд | Ковен ваятелей плоти | 30 эн., 30 руды |
| 4 | **Рейдер** | Подвезите стрелков к цели и прикройте их огнём при высадке | Тёмная литейная | 60 руды |
| 4 | **Бичеватели** | Прыгните на соседнюю с машиной клетку. Против монстра бонус к урону пропадёт | Кабалитская крепость | 30 пищи, 30 руды |
| 5 | **Архонт** | Начинайте штурм, когда защитное поле героя готово принять удар | Святилище Обсидианового Клинка | 40 эн., 40 пищи, 160 влияния |
| 5 | **Гелионы** | Преследуйте лёгкую пехоту | Святилище Обсидианового Клинка | 30 пищи, 30 руды |
| 6 | **Вернорождённые кабалиты** | Высадитесь для короткого огневого налёта | Святилище Обсидианового Клинка | 40 пищи, 40 руды |
| 6 | **Губитель** | Охотьтесь на тяжёлую технику | Доки пустотных барж | 80 руды |
| 7 | **Инкубы** | После высадки атакуйте элитную пехоту | Святилище Обсидианового Клинка | 40 пищи, 40 руды |
| 7 | **Истребитель «Острокрыл»** | Перехватывайте воздушные цели | Святилище Обсидианового Клинка | 60 эн., 60 руды |
| 7 | **Талос** | Защищайте место высадки | Доки пустотных барж | 60 эн., 60 руды |
| 8 | **Бомбардировщик «Пустотный ворон»** | Бомбите скопления войск под прикрытием истребителя | Доки пустотных барж | 80 эн., 80 руды |
| 9 | **Тантал** | Высадите пехоту и прикройте её огнём с двух клеток | Доки пустотных барж | 160 руды |

[К списку фракций](#1-карта-решений) · [Противостояния](#противостояния)

<details>
<summary>Тактика, экономика и расчёты по файлам игры</summary>

**План рейда.** KabaliteWarrior и Wyche выходят из Infantry без исследования. За два заказа нужно 30F и 30O. Альтернативный Wyche1 из Heroes уровень 1 заменяет 15O на 15E, а содержание 1,5F на 0,75F и 0,75E. Профиль 6×2 HP с бронёй 3 сохраняется. Если руда нужна на Raider, этот путь одновременно освобождает Infantry и позволяет строить транспорт.

**Доход от убийств.** Все 21 позиции имеют SoulHunger с influencePerKillValue +3. SoulHungerUpgrade добавляет researchPerKillValue +2, Upgrade1 и Upgrade2 дают ещё по 2 к коэффициенту влияния. Сравните добивания дешёвой и дорогой цели до оплаты следующего рейда. У 16 типов PowerFromPain добавляет 0,10 Feel No Pain.

**Маршрут и усиления.** Активация WebwayGate стоит базовые 10I. RaiderFortress на уровень 3 требует 60I, 30F и 30O у подходящих ворот. RaidFromTheWebway стоит 60I и назначает Summon на три хода. Оценивайте ворота по сокращению времени доставки. Противник может выгодно перекрыть сам выход дешёвым отрядом.

- У Kabalite базовый SplinterRifle имеет дальность 1. Hypex добавляет 1 и меняет число стрелков, способных участвовать в бою. Painbringer даёт +33% к circumstanceMeleeDamage. Проверяйте набор препаратов конкретного бойца по профилю. У GraveLotus +1 брони зависит от EnhancedCombatDrugs1, дальнейшие ступени дают 0,10 Feel No Pain, 0,20 вампиризма и −0,33 к потерям морали.
- При наличии WeaponRacks высадка даёт TwinLinked на ход. Отдельно у носителей RaidersTactics, например Trueborn, профильные исследования добавляют на ход +17% урона и минимум защиты 0,17. Отделяйте пользу доставки Incubi в контакт от выигрыша стрелков Trueborn при высадке. Учитывайте, переживёт ли транспорт обратный путь.

**Долгая партия.** На уровень 5 Archon стоит 160I. Это две базовые активации по 80I. Для BonusResources записаны +17% производства и +33% к ряду выходов, WealthPlunder даёт исследование за убийство, FeastOfTorment лечит на 2, SacrificeToKhaine даёт +17% урона, SoulHungerLoyalty добавляет 3 лояльности. У этих действий длительность 10, SoulHungerCost даёт −20% цены. Их скрытые требования не позволяют считать все эффекты доступными с первого хода. Сравните доход от рейда и длительного удержания ворот при одинаковой доступности этих действий.

Не смешивайте временный WebwayPortal на 16 HP с WebwayGate на 32 HP. Для RaiderFortress нужен именно тип Eldar/WebwayGate. Если портал уничтожат до завершения рейда, отдельно запишите стоимость выхода группы из боя.

### Город и производство

**Старт** — 2 × KabaliteWarrior. Ресурсы — 25E 25F 50O 25I. Базовые бонусы штаба — 6E 6F 6O 6I 6 исслед. 17 лояльн. 6 лимита.

| Здание | T | Цена | Содержание | Работники / слоты | Базовый выход |
|---|---|---|---|---|---|
| пища | 0 | P24 30O | 1E | 1 / 1 | 6F |
| руда | 0 | P24 30O | 1E | 1 / 1 | 6O |
| энергия | 0 | P24 30O | 1O | 1 / 1 | 6E |
| исследование | 0 | P24 30O | 1E | 1 / 1 | 6 исслед. |
| лояльность | 0 | P30 40O | 2E | 1 / 1 | 6 лояльн. |
| Housing | 0 | P30 40O | 2E | 0 / 1 | 6 лимита |
| Infantry | 0 | P36 50O | 2E | 1 / 1 | P6 2F 2I |
| влияние | 1 | P24 30O | — | 1 / 2 | 6I 2 лимита |
| Vehicles | 1 | P36 50O | 2E | 1 / 1 | P6 2O 2I |
| Heroes | 1 | P36 50O | 2E | 1 / 1 | P6 2E 2 лимита |
| строительство | 4 | P48 80O | 3E | 1 / 1 | P6 2F 2O 2I |
| AdvancedInfantry | 5 | P48 80O | 2E 2O | 2 / 2 | P12 2E 4F 2O |
| AdvancedVehicles | 6 | P48 80O | 2E 2O | 2 / 2 | P12 4E 4O |

Без обычной позиции исследования в этой цепочке — Aircraft.

### Два варианта развития

| Порог | Очереди и такты | Стройка · работники/слоты | Войска / за ход | Остаток за ход | Такты группы |
|---|---|---|---|---|---|
| уровень 1 | Infantry → KabaliteWarrior (5), Wyche (5)<br>Vehicles → Venom (5) | P72 100O · 2/2 | P90 30F 60O / 3F 1.5O | -1E +4F +8.5O +12I | 10 |
| уровень 6 | Infantry → Scourge (7), Scourge (7)<br>AdvancedVehicles → Ravager (4) | P84 130O · 3/3 | P132 60F 140O / 6F 4O | +3E +1F +6O +10I | 14 |

**Порядок вложений.** При близком противнике первым берите Wyche из Infantry под две стартовые группы Kabalite. На дальнем маршруте откройте Venom и компенсируйте −1E. Во втором составе первый Scourge выходит на семь тактов раньше второго. Не ждите пару, если уже есть доступ к одиночной машине. Оставьте влияние на возврат через сеть.

#### Выбор цели

| Профиль · дальность | П2 | П6 | П8 | П10 | Т6 | М10 | У10, % | П8/P42 |
|---|---|---|---|---|---|---|---|---|
| KabaliteWarrior · 1 | 11,0 | 7,0 | 5,0 | 3,0 | 7,0 | 3,0 | 3,1 | 7,0 |
| Wyche · Б | 10,3 | 6,5 | 4,7 | 2,8 | 6,5 | 2,8 | 2,9 | 6,5 |
| Scourge · 1 | 5,0 | 3,3 | 2,5 | 1,7 | 15,0 | 1,7 | 15,6 | 2,5 |
| KabaliteTrueborn · 2 | 20,0 | 15,0 | 15,6 | 11,1 | 20,0 | 11,1 | 11,6 | 13,6 |
| Ravager · 2 | 12,0 | 15,0 | 15,0 | 12,0 | 18,0 | 12,0 | 12,5 | 13,1 |

**Конкуренция и баланс.** У Scourge против Т6 оценка 15, против монстра с той же бронёй только 3,3. В последнем случае дороже всего обойдётся попытка подойти на одну клетку. На уровень 6 Trueborn с дистанции 2 даёт 15,6 по П8 против 10 у двух Kabalite в упор, стоит на 10F и 10O больше пары, зато занимает одну клетку. У Ravager три DisintegratorCannon дают 15 по П8 и 12 по М10 при тех же P48. При дефиците пищи выбирайте машину за 80O, при угрозе Haywire — пехоту. Проверяйте Trueborn на повторяемость двух полных залпов без потери моделей.

[Расчёт и ограничения](#семь-контрольных-целей) · [Карта решений](#1-карта-решений)

</details>

<details>
<summary>Справочник для сверки с XML — названия, исследования, сроки и содержание</summary>

| Уровень | Название в игре | Код отряда | Здание → исследование | Цена / содержание | Такты · расходы за пять ходов |
|---|---|---|---|---|---|
| 0 | Воины-кабалиты | `KabaliteWarrior` | Infantry | P30 15F 15O / 1.5F | 5 · 22.5F 15O |
| 0 | Ведьмы (за руду) | `Wyche` | Infantry | P30 15F 15O / 1.5F | 5 · 22.5F 15O |
| 1 | Суккуб | `Succubus` | Infantry → Succubus | P36 20F 20O 80I / 2F | 6 · 30F 20O 80I |
| 1 | Яд | `Venom` | Vehicles | P30 30O / 1.5O | 5 · 37.5O |
| 1 | Ведьмы (за энергию) | `Wyche1` | Heroes | P30 15E 15F / 0.75E 0.75F | 5 · 18.75E 18.75F |
| 2 | Разбойники | `Reaver` | Vehicles → Reaver | P36 40O / 2O | 6 · 50O |
| 2 | Угробища | `Wrack` | Heroes → Wrack | P36 20E 20F / 1E 1F | 6 · 25E 25F |
| 3 | Гемункул | `Haemonculus` | Heroes → Haemonculus | P42 30E 30F 120I / 1.5E 1.5F | 7 · 37.5E 37.5F 120I |
| 3 | Мандрагоры | `Mandrake` | Infantry → Mandrake | P42 30F 30O / 2F | 7 · 40F 30O |
| 4 | Кронос | `Cronos` | Heroes → Cronos | P42 30E 30O / 1.5E 1.5O | 7 · 37.5E 37.5O |
| 4 | Рейдер | `Raider` | Vehicles → Raider | P42 60O / 2O | 7 · 70O |
| 4 | Бичеватели | `Scourge` | Infantry → Scourge | P42 30F 30O / 3F | 7 · 45F 30O |
| 5 | Архонт | `Archon` | AdvancedInfantry | P48 40E 40F 160I / 2E 2F | 4 · 50E 50F 160I |
| 5 | Гелионы | `Hellion` | AdvancedInfantry | P36 30F 30O / 3F | 3 · 45F 30O |
| 6 | Вернорождённые кабалиты | `KabaliteTrueborn` | AdvancedInfantry → KabaliteTrueborn | P48 40F 40O / 4F | 4 · 60F 40O |
| 6 | Губитель | `Ravager` | AdvancedVehicles | P48 80O / 4O | 4 · 100O |
| 7 | Инкубы | `Incubi` | AdvancedInfantry → Incubi | P48 40F 40O / 4F | 4 · 60F 40O |
| 7 | Истребитель «Острокрыл» | `RazorwingJetfighter` | AdvancedInfantry → RazorwingJetfighter | P54 60E 60O / 4E | 5 · 80E 60O |
| 7 | Талос | `Talos` | AdvancedVehicles → Talos | P54 60E 60O / 3E 3O | 5 · 75E 75O |
| 8 | Бомбардировщик «Пустотный ворон» | `VoidravenBomber` | AdvancedVehicles → VoidravenBomber | P60 80E 80O / 6E | 5 · 110E 80O |
| 9 | Тантал | `Tantalus` | AdvancedVehicles → Tantalus | P60 160O / 8O | 5 · 200O |

</details>

<details>
<summary>Технические профили — характеристики, оружие и способности</summary>

| Юнит | Число × HP · броня · мораль · ход | Точность Б/Д · атаки Б · сила | Оружие · дальность (атаки × урон / пробитие) | Действия · T / перезарядка |
|---|---|---|---|---|
| KabaliteWarrior | 6×2 · 4 · 8 · 3 | 8/8 · 1 · 1 | SplinterRifle·1 (2×1.5/1) | WebwayTravel, PlasmaGrenade·уровень 1/10, HaywireGrenade·уровень 3/10, Hypex/5, GraveLotus·уровень 4/5 |
| Wyche | 6×2 · 3 · 8 · 3 | 8/8 · 1 · 1.4 | 2×Razorflail | WebwayTravel, PlasmaGrenade·уровень 1/10, HaywireGrenade·уровень 3/10, GraveLotus·уровень 4/5, Painbringer/5 |
| Succubus | 1×20 · 5 · 10 · 4 | 10/12 · 3 · 1 | ArchiteGlaive, Agoniser | WebwayTravel, GraveLotus·уровень 4/5, Painbringer/5, SirensCall/3, NoEscape/3, BridesOfDeath, WhirlingDeath/3 |
| Venom | 1×16 · 6 · 8 · 5 | 6/8 · 0 · – | SplinterCannon·2 (4×2/3), 2×SplinterRifleArray·1 (2×1.5/1) | WebwayTravel, FieldRepairs·уровень 7/3, GrislyTrophies?, jink/3, Hypex/5 |
| Wyche1 | 6×2 · 3 · 8 · 3 | 8/8 · 1 · 1.4 | 2×Razorflail | WebwayTravel, PlasmaGrenade·уровень 1/10, HaywireGrenade·уровень 3/10, GraveLotus·уровень 4/5, Painbringer/5 |
| Reaver | 3×4 · 6 · 8 · 5 | 8/8 · 1 · 1 | HeatLance·1 (1×5/8) | WebwayTravel, turboBoost/3, SkilledJink/3, Hypex/5, GraveLotus·уровень 4/5, hammerOfWrath·T10/3 |
| Wrack | 6×3 · 2 · 8 · 4 | 8/8 · 1 · 1 | 2×WrackTools | WebwayTravel, GraveLotus/5, ClearTile/1 |
| Haemonculus | 1×18 · 2 · 10 · 3 | 6/6 · 1 · 1 | Scissorhand, StingerPistol·1 (3×4/1) | WebwayTravel, Hypex/5, GraveLotus·уровень 4/5, TwistedAnimator/1, IWantThisForMyCollection/8–4, Fleshcraft/3, CrucibleOfMalediction/3, MasterOfPain |
| Mandrake | 4×4 · 0 · 8 · 3 | 8/8 · 2 · 1.5 | CloseCombatWeapon, Baleblast·1 (3×2/0) | auraOfFear, WebwayTravel, HaywireGrenade·уровень 3/10, Hypex/5, GraveLotus·уровень 4/5, hammerOfWrath·T10/3, FadeAway/10 |
| Cronos | 1×24 · 8 · 12 · 3 | 6/6 · 6 · 2 | SpiritSyphon·1 (1×1/4), CloseCombatWeapon | WebwayTravel, auraOfFear, ReservoirOfPain/1, GraveLotus·уровень 4/5, Painbringer/5, LasherTendrils |
| Raider | 1×24 · 6 · 8 · 5 | 6/8 · 0 · – | DisintegratorCannon·2 (3×3/6), TormentGrenadeLaunchers·2 (3×2/8), 4×SplinterRifleArray·1 (2×1.5/1) | WebwayTravel, FieldRepairs·уровень 7/3, GrislyTrophies?, jink/3, EnhancedAethersails·уровень 8/2, Hypex/5 |
| Scourge | 5×2.5 · 6 · 8 · 3 | 8/8 · 1.2 · 1 | HaywireBlaster·1 (1×1.5/2) | PlasmaGrenade·уровень 1/10, WebwayTravel, jumpPack/3, Hypex/5, GraveLotus·уровень 4/5 |
| Archon | 1×28 · 6 · 12 · 4 | 10/10 · 1 · 1 | BlastPistol·1 (3×4/6), Huskblade | WebwayTravel, Hypex/5, GraveLotus·уровень 4/5, Painbringer/5, Shadowfield/3, Overlord, AnimusVitae/3, SplinteredGenius/8–4, HonorGuard/8 |
| Hellion | 5×3 · 4 · 8 · 3 | 8/8 · 1.5 · 1 | SplinterPods·1 (3×2/0), Hellglaive | jumpPack/3, WebwayTravel, PlasmaGrenade·уровень 1/10, HaywireGrenade·уровень 3/10, Hypex/5, GraveLotus·уровень 4/5, Painbringer/5 |
| KabaliteTrueborn | 5×4 · 6 · 10 · 3 | 8/8 · 1.5 · 1 | SplinterCannon·2 (4×2/3) | WebwayTravel, PlasmaGrenade·уровень 1/10, HaywireGrenade·уровень 3/10, Hypex/5, GraveLotus·уровень 4/5 |
| Ravager | 1×24 · 7 · 8 · 5 | 6/8 · 0 · – | 3×DisintegratorCannon·2 (3×3/6), TormentGrenadeLaunchers·2 (3×2/8) | WebwayTravel, jink/3, FieldRepairs·уровень 7/3, GrislyTrophies?, EnhancedAethersails·уровень 8/2, Hypex/5 |
| Incubi | 4×6 · 8 · 10 · 3 | 10/8 · 2 · 1 | Klaive | WebwayTravel, PlasmaGrenade·уровень 1/10, HaywireGrenade·уровень 3/10, GraveLotus·уровень 4/5, Painbringer/5 |
| RazorwingJetfighter | 1×24 · 6 · 8 · 6 | 6/8 · 0 · – | 2×DisintegratorCannon·2 (3×3/6), 2×ShatterfieldMissile·2 (1×4/0) | WebwayTravel, jink/3, supersonic/3, FieldRepairs·уровень 7/2, Hypex/5 |
| Talos | 1×32 · 8 · 12 · 3 | 10/6 · 2 · 4 | ChainFlails, CloseCombatWeapon | WebwayTravel, auraOfFear, hammerOfWrath·T10/3, GraveLotus·уровень 4/5, Painbringer/5, PainEngine, StingerPod/1 |
| VoidravenBomber | 1×24 · 6 · 8 · 6 | 6/8 · 0 · – | 3×VoidLance·2 (1×8/6), 3×ImplosionMissile·2 (1×3/6) | WebwayTravel, jink/3, supersonic/3, FieldRepairs·уровень 7/2, heavyBombClusters/3, Hypex/5 |
| Tantalus | 1×60 · 8 · 8 · 5 | 6/8 · 0 · – | 2×PulseDisintegrator·2 (6×2/6), TormentGrenadeLaunchers·2 (3×2/8), 10×SplinterRifleArray·1 (2×1.5/1) | WebwayTravel, jink/3, FieldRepairs·уровень 7/3, GrislyTrophies?, EnhancedAethersails·уровень 8/2, Hypex/5 |

</details>

<details>
<summary>Технический справочник — черты и маркеры</summary>

| Юнит | Черты без requiredUpgrade в списке traits |
|---|---|
| KabaliteWarrior | Fleet, PowerFromPain, RaidersTactics, SoulHunger |
| Wyche | Fleet, Dodge, PowerFromPain, RaidersTactics, SoulHunger |
| Succubus | Dodge, PowerFromPain, Hero, Fleet, RaidersTactics, SoulHunger |
| Venom | AssaultVehicle, Flickerfield, машина на антигравитационной подушке, Transport, техника, OpenTopped, SoulHunger |
| Wyche1 | Fleet, Dodge, PowerFromPain, RaidersTactics, SoulHunger |
| Reaver | HitAndRun, реактивный мотоцикл, PowerFromPain, RaidersTactics, неутомимость, VeryBulky, SoulHunger |
| Wrack | BladeArtists, FeelNoPain, RaidersTactics, SoulHunger |
| Haemonculus | FeelNoPain, Hero, RaidersTactics, SoulHunger |
| Mandrake | Fleet, Infiltrate, MoveThroughCover, Shrouded, Stealth, PowerFromPain, RaidersTactics, SoulHunger |
| Cronos | Fearless, монстр, FeelNoPain, MoveThroughCover, неутомимость, Smash, SoulHunger |
| Raider | PowerFromPain, машина на антигравитационной подушке, Transport, техника, AssaultVehicle, OpenTopped, SoulHunger |
| Scourge | Bulky, Fleet, GhostplateArmour, PowerFromPain, RaidersTactics, SoulHunger |
| Archon | BladeArtists, Fleet, Hero, PowerFromPain, RaidersTactics, SoulHunger |
| Hellion | Bulky, Fleet, HitAndRun, PowerFromPain, RaidersTactics, SoulHunger |
| KabaliteTrueborn | Fleet, PowerFromPain, RaidersTactics, SoulHunger |
| Ravager | PowerFromPain, машина на антигравитационной подушке, техника, OpenTopped, SoulHunger |
| Incubi | Fleet, Rampage, BladeArtists, PowerFromPain, RaidersTactics, SoulHunger |
| RazorwingJetfighter | PowerFromPain, летательный аппарат, техника, SoulHunger |
| Talos | Fearless, монстр, FeelNoPain, MoveThroughCover, неутомимость, Smash, SoulHunger |
| VoidravenBomber | PowerFromPain, летательный аппарат, техника, SoulHunger |
| Tantalus | Flickerfield, PowerFromPain, машина на антигравитационной подушке, Transport, техника, AssaultVehicle, OpenTopped, SoulHunger |

</details>

## Эльдары

**На старте** — 2 × Стражники.

Разведайте путь к вратам и оставьте стражникам место для отхода. Против танков выбирайте огненных драконов, если можно подойти вплотную. На открытом участке тёмные жнецы могут успеть выстрелить дважды с трёх клеток.

**Вопрос для теста.** Окупается ли доставка драконов по сравнению с огнём жнецов издалека?

| Уровень | Отряд | Как использовать | Где нанять | Цена |
|---|---|---|---|---|
| 0 | **Стражники** | Прежде чем выйти на дальность выстрела, оставьте свободной клетку для отхода | Горнило Азуриана | 15 пищи, 15 руды |
| 1 | **Автарх** | Возглавляйте мобильную группу | Горнило Азуриана | 20 пищи, 20 руды, 80 влияния |
| 1 | **Странники** | Открывайте обзор для батареи | Анклав путников | 20 эн., 20 пищи |
| 1 | **Сияющие Копья** | Связывайте расчёты после обхода | Великий вход | 40 руды |
| 2 | **Провидец Оседлавший ветер** | Ослабьте одну цель психосилой до того, как по ней выстрелят остальные | Великий вход | 30 пищи, 30 руды, 120 влияния |
| 2 | **Воющие Баньши** | Прорвитесь к стрелкам из укрытия | Горнило Азуриана | 25 пищи, 25 руды |
| 2 | **Духовидец** | Следуйте за призрачными клинками и поддерживайте их в ближнем бою | Анклав путников | 20 эн., 20 пищи, 80 влияния |
| 3 | **Огненные Драконы** | Подойдите вплотную к танку, когда противник уже израсходовал ответный огонь | Горнило Азуриана | 30 пищи, 30 руды |
| 3 | **Шершень** | Усиливайте огонь на удалённом фланге | Великий вход | 40 руды |
| 3 | **Платформа тяжёлого оружия: лазерное копьё** | Бейте по разведанным целям из тыла | Анклав путников | 30 эн., 30 руды |
| 4 | **Тёмные Жнецы** | Обстреливайте проход с трёх клеток. После выстрела врагу придётся сближаться | Горнило Азуриана | 30 пищи, 30 руды |
| 4 | **«Гадюки»** | Обойдите препятствие и ударьте с фланга по цели, которую атакует пехота | Великий вход | 60 руды |
| 4 | **Призрачные клинки** | Прикройте огненных драконов от контратаки после их выстрела | Анклав путников | 40 эн., 40 руды |
| 5 | **Волновой змей** | Подвезите призрачные клинки к занятой врагом точке | Призменная литейная | 60 руды |
| 5 | **Призрачный Лорд** | Поддерживайте пехоту в затяжной схватке | Кузница духов | 40 эн., 40 руды |
| 6 | **Огненная призма** | Объединяйте огонь пары против брони | Призменная литейная | 80 руды |
| 6 | **Колдуны** | Перебросьте союзников через портал на участок, где противник не ждёт атаки | Кузница духов | 40 эн., 40 пищи |
| 6 | **Варповые Пауки** | Прыгайте для короткого налёта | Горнило Азуриана | 25 пищи, 25 руды |
| 7 | **Аватар Кхейна** | Ведите прорыв через узкий проход | Кузница духов | 60 эн., 60 руды, 240 влияния |
| 7 | **Багровый охотник** | Охраняйте фланг от авиации | Призменная литейная | 40 эн., 40 руды |
| 7 | **Истребитель Болиголов** | Снижайте боевой дух вражеской пехоты | Кузница духов | 60 эн., 60 руды |
| 8 | **Боевой шагоход** | Поддерживайте удар огнём с края боя | Призменная литейная | 160 руды |
| 8 | **Призрачный рыцарь** | Держите центр при поддержке стрелков | Кузница духов | 80 эн., 80 руды |
| 10 | **Скорпион** | Выбивайте тяжёлую цель с подготовленной позиции | Кузница духов<br>Призменная литейная | 240 руды |

[К списку фракций](#1-карта-решений) · [Противостояния](#противостояния)

<details>
<summary>Тактика, экономика и расчёты по файлам игры</summary>

**Экономика.** RemnantsOfTheFall даёт −15% роста. При дефиците работников второй производственный комплекс может отложить выход армии. У городских AsuryaniArrivals, Forgehosts и Freewinds базовая цена 60I и перезарядка 10. У каждого есть +20% к росту и профильному производству, ресурсный бонус +25% идёт соответственно в пищу, руду или энергию. Для партии через Fire Prism сначала проверьте Forgehosts. Доступ к Heroes проходит через исследование Ranger.

Все 24 позиции имеют SpiritPreservation. При onUnitDisappeared для игрока задан коэффициент energyFromExperienceValueFactor +3, после SpiritPreservationBonus ещё +1. Проверяйте поступление энергии при потере опытного отряда отдельно от затрат на его замену.

**Удар и отход.** У 13 типов есть BattleFocus. Эта черта ограничивает расход движения, поэтому заранее оставляйте свободную клетку выхода. У Ranger разведка и StalkersGrace помогают подготовить удар. FireDragon доступен на уровень 3, но только с уровень 4 CrackShot за 10I даёт +1 дальности на ход с перезарядкой 4. Сравните обычный подход на одну клетку с выстрелом с двух под Doom от FarseerSkyrunner. Противник может заставить тратить усиление на заслон.

**Два способа прорыва.** На уровень 4 Wraithblade уже можно накопить к выходу WaveSerpent уровень 5. Для стрельбы на открытой местности пара FirePrism уровень 6 требует 160O, P96 и 8O за ход. LinkedFire выбирает соседнюю союзную призму ровно в одной клетке, исключает уже отмеченную и даёт на ход +100% damage и +2 пробития. Повторное применение к уже усиленной цели блокируется. Сравните два независимых выстрела с усиленным ударом по одной бронецели. Для лёгких целей важна потеря возможности разделить огонь. CrystalTargetingMatrix уровень 7 и VectoredEngines уровень 9 требуют по 10I на FirePrism.

Для WebwayRedoubt уровень 3 важна сохранность ворот. Сравните пользу ещё одной точки для WebwayTravel и нового города, который займёт эту клетку.

### Город и производство

**Старт** — 2 × Guardian. Ресурсы — 25E 25F 50O 25I. Базовые бонусы штаба — 6E 6F 6O 6I 6 исслед. 17 лояльн. 6 лимита.

| Здание | T | Цена | Содержание | Работники / слоты | Базовый выход |
|---|---|---|---|---|---|
| пища | 0 | P24 30O | 1E | 1 / 1 | 6F |
| руда | 0 | P24 30O | 1E | 1 / 1 | 6O |
| энергия | 0 | P24 30O | 1O | 1 / 1 | 6E |
| исследование | 0 | P24 30O | 1E | 1 / 1 | 6 исслед. |
| влияние | 0 | P24 30O | 1E | 1 / 1 | 6I |
| лояльность | 0 | P30 40O | 2E | 1 / 1 | 6 лояльн. |
| Housing | 0 | P30 40O | 2E | 0 / 1 | 6 лимита |
| Infantry | 0 | P36 50O | 2E | 1 / 1 | P6 2F 2I |
| Heroes (Ranger) | 1 | P36 50O | 2O | 1 / 1 | P6 2E 2 лимита |
| Vehicles | 1 | P36 50O | 2E | 1 / 1 | P6 2O 2I |
| строительство | 4 | P48 80O | 3E | 1 / 1 | P6 2F 2O 2I |
| AdvancedInfantry | 5 | P48 80O | 4O | 2 / 2 | P12 4E 2O 2I |
| AdvancedVehicles | 5 | P48 80O | 4E | 2 / 2 | P12 4O 2 лимита |

Без обычной позиции исследования в этой цепочке — Aircraft.

### Два варианта развития

| Порог | Очереди и такты | Стройка · работники/слоты | Войска / за ход | Остаток за ход | Такты группы |
|---|---|---|---|---|---|
| уровень 2 | Infantry → Guardian (5), HowlingBanshee (7)<br>Heroes → Ranger (6) | P72 100O · 2/2 | P105 20E 60F 40O / 1E 4.5F | +2E +2.5F +6O +10I | 12 |
| уровень 5 | Infantry → FireDragon (7), тёмный жнец (7)<br>AdvancedVehicles → WaveSerpent (4) | P84 130O · 3/3 | P126 60F 120O / 6F 3O | -3E +1F +9O +10I | 14 |

**Порядок вложений.** При угрозе быстрого обхода сначала Infantry и Banshee, Ranger из Heroes оставьте для свободного работника. При безопасном подходе развивайте производство руды к WaveSerpent. Перед вторым составом энергия поднимет запас до +3E. Транспорт строится за 4 такта в готовой очереди, пассажиры за 14 в одной Infantry. Начните обучать их ещё до окончания стройки.

#### Выбор цели

| Профиль · дальность | П2 | П6 | П8 | П10 | Т6 | М10 | У10, % | П8/P42 |
|---|---|---|---|---|---|---|---|---|
| Guardian · 2 | 11,0 | 7,0 | 5,0 | 3,0 | 7,0 | 3,0 | 3,1 | 7,0 |
| FireDragon · 1 | 5,3 | 8,0 | 10,7 | 13,3 | 16,0 | 13,3 | 13,9 | 10,7 |
| тёмный жнец · 3 | 4,0 | 6,0 | 8,0 | 8,0 | 13,3 | 8,0 | 8,3 | 8,0 |

**Конкуренция и баланс.** На уровень 3 FireDragon и на уровень 4 тёмный жнец стоят одинаково. Против М10 два выстрела Reaper дают 16 против 13,3 за один выход Dragon. При доставке без пропуска атаки выгоднее Dragon. В бою за ворота отслеживайте, удаётся ли сделать второй выстрел после отхода. Если Reaper стреляет без потерь и в открытом поле, и у ворот, проверяйте сочетание дальности с медленное, но уверенное наступление.

[Расчёт и ограничения](#семь-контрольных-целей) · [Карта решений](#1-карта-решений)

</details>

<details>
<summary>Справочник для сверки с XML — названия, исследования, сроки и содержание</summary>

| Уровень | Название в игре | Код отряда | Здание → исследование | Цена / содержание | Такты · расходы за пять ходов |
|---|---|---|---|---|---|
| 0 | Стражники | `Guardian` | Infantry | P30 15F 15O / 1.5F | 5 · 22.5F 15O |
| 1 | Автарх | `Autarch` | Infantry → Autarch | P36 20F 20O 80I / 2F | 6 · 30F 20O 80I |
| 1 | Странники | `Ranger` | Heroes | P36 20E 20F / 1E 1F | 6 · 25E 25F |
| 1 | Сияющие Копья | `ShiningSpear` | Vehicles | P36 40O / 2O | 6 · 50O |
| 2 | Провидец Оседлавший ветер | `FarseerSkyrunner` | Vehicles → FarseerSkyrunner | P42 30F 30O 120I / 1.5F 1.5O | 7 · 37.5F 37.5O 120I |
| 2 | Воющие Баньши | `HowlingBanshee` | Infantry → HowlingBanshee | P39 25F 25O / 2F | 7 · 35F 25O |
| 2 | Духовидец | `Spiritseer` | Heroes → Spiritseer | P36 20E 20F 80I / 1E 1F | 6 · 25E 25F 80I |
| 3 | Огненные Драконы | `FireDragon` | Infantry → FireDragon | P42 30F 30O / 3F | 7 · 45F 30O |
| 3 | Шершень | `Hornet` | Vehicles → Hornet | P36 40O / 2O | 6 · 50O |
| 3 | Платформа тяжёлого оружия: лазерное копьё | `VaulsWrathSupportBattery` | Heroes → VaulsWrathSupportBattery | P42 30E 30O / 1.5E 1.5O | 7 · 37.5E 37.5O |
| 4 | Тёмные Жнецы | `тёмный жнец` | Infantry → тёмный жнец | P42 30F 30O / 3F | 7 · 45F 30O |
| 4 | «Гадюки» | `Vyper` | Vehicles → Vyper | P42 60O / 3O | 7 · 75O |
| 4 | Призрачные клинки | `Wraithblade` | Heroes → Wraithblade | P48 40E 40O / 2E 2O | 8 · 50E 50O |
| 5 | Волновой змей | `WaveSerpent` | AdvancedVehicles | P42 60O / 3O | 4 · 75O |
| 5 | Призрачный Лорд | `Wraithlord` | AdvancedInfantry | P48 40E 40O / 2E 2O | 4 · 50E 50O |
| 6 | Огненная призма | `FirePrism` | AdvancedVehicles → FirePrism | P48 80O / 4O | 4 · 100O |
| 6 | Колдуны | `Warlock` | AdvancedInfantry → Warlock | P48 40E 40F / 3E | 4 · 55E 40F |
| 6 | Варповые Пауки | `WarpSpider` | Infantry → WarpSpider | P39 25F 25O / 2F | 7 · 35F 25O |
| 7 | Аватар Кхейна | `AvatarOfKhaine` | AdvancedInfantry → AvatarOfKhaine | P54 60E 60O 240I / 2E 2O | 5 · 70E 70O 240I |
| 7 | Багровый охотник | `CrimsonHunter` | AdvancedVehicles → CrimsonHunter | P48 40E 40O / 4E | 4 · 60E 40O |
| 7 | Истребитель Болиголов | `HemlockWraithfighter` | AdvancedInfantry → HemlockWraithfighter | P54 60E 60O / 6E | 5 · 90E 60O |
| 8 | Боевой шагоход | `WarWalker` | AdvancedVehicles → WarWalker | P60 160O / 8O | 5 · 200O |
| 8 | Призрачный рыцарь | `Wraithknight` | AdvancedInfantry → Wraithknight | P60 80E 80O / 4E 4O | 5 · 100E 100O |
| 10 | Скорпион | `Scorpion` | AdvancedInfantry → Scorpion, AdvancedVehicles → Scorpion | P66 240O / 12O | 6/6 · 300O |

</details>

<details>
<summary>Технические профили — характеристики, оружие и способности</summary>

| Юнит | Число × HP · броня · мораль · ход | Точность Б/Д · атаки Б · сила | Оружие · дальность (атаки × урон / пробитие) | Действия · T / перезарядка |
|---|---|---|---|---|
| Guardian | 6×2 · 6 · 8 · 3 | 8/8 · 1 · 1 | ShurikenCatapult·2 (2×1.5/1) | WebwayTravel, PlasmaGrenade·уровень 1/10, PychoReactiveArmor·уровень 2/3 |
| Autarch | 1×18 · 6 · 12 · 4 | 12/12 · 5 · 1 | PowerSword, FusionPistol·1 (1×6/8) | WebwayTravel, HaywireGrenade/10, PlasmaGrenade·уровень 1/10, jumpPack/3, PychoReactiveArmor·уровень 2/4, KhainesMight/3, Command/4, AutarchsAssault/3, ReturnOfTheAeldari/5 |
| Ranger | 5×2 · 4 · 8 · 3 | 8/8 · 1 · 1 | RangerLongRifle·3 (2×1/2) | WebwayTravel, PlasmaGrenade·уровень 1/10, scout/3, StalkersGrace·уровень 3/4 |
| ShiningSpear | 2×5 · 8 · 10 · 5 | 8/8 · 1 · 1 | LaserLanceMelee, LaserLanceRanged·2 (1×3/4), TwinLinkedShurikenCatapult·2 (2×1.5/1) | WebwayTravel, scout/3, turboBoost/3, SkilledJink/3, ExpertHunter·уровень 2/4 |
| FarseerSkyrunner | 1×18 · 8 · 12 · 5 | 10/10 · 2 · 1 | Witchblade, TwinLinkedShurikenCatapult·2 (2×1.5/1) | WebwayTravel, jink/3, ExpertHunter·уровень 2/4, MindWar/3, Doom/3, JetBikeAssault/10–6, eldritchStorm/5 |
| HowlingBanshee | 4×4.5 · 6 · 10 · 4 | 8/4 · 1.5 · 1 | ShurikenPistol·1 (1×1.5/1), PowerSwordBanshee | WebwayTravel, auraOfFear, WarShout·уровень 3/3, PlasmaGrenade·уровень 1/10 |
| Spiritseer | 1×16 · 0 · 10 · 3 | 10/10 · 1 · 1 | CloseCombatWeapon, WitchStaff | WebwayTravel, SpiritMark, DestructorRenewer/2, ProtectJinx/2, EmboldenHorrify/2, Hallucination/3 |
| FireDragon | 4×3.5 · 8 · 10 · 3 | 8/8 · 1 · 1 | FusionGun·1 (1×6/8) | WebwayTravel, PlasmaGrenade·уровень 1/10, CrackShot·уровень 4/4 |
| Hornet | 1×20 · 6 · 10 · 4 | 6/8 · 0 · – | 2×HornetPulseLaser·2 (5×2/4) | WebwayTravel, scout/3, jink/3, CrystalTargetingMatrix·уровень 7/5, VectoredEngines·уровень 9/5, VoidStrike·уровень 5/4 |
| VaulsWrathSupportBattery | 2×12 · 6 · 8 · 3 | 8/8 · 1 · 1 | LaserLanceSupportBattery·3 (1×10/8) | WebwayTravel, ClearTile/1, StalkersGrace·уровень 3/4 |
| тёмный жнец | 3×3 · 8 · 10 · 3 | 8/8 · 2 · 1 | ReaperLauncherStarshotMissile·3 (1×8/4) | cycleWeapon, WebwayTravel, PlasmaGrenade·уровень 1/10, VoidStrike·уровень 5/4 |
| Vyper | 1×24 · 6 · 10 · 4 | 6/8 · 0 · – | EldarMissileLauncherPlasmaMissile·3 (4×1.5/2), 2×TwinLinkedShurikenCatapult·2 (2×1.5/1) | cycleWeapon, WebwayTravel, jink/3, CrystalTargetingMatrix·уровень 7/5, VectoredEngines·уровень 9/5 |
| Wraithblade | 5×5.5 · 5 · 12 · 3 | 8/8 · 1 · 2 | Ghostaxe | WebwayTravel |
| WaveSerpent | 1×32 · 6 · 10 · 4 | 6/8 · 0 · – | TwinLinkedShurikenCannon·2 (3×3/1), TwinLinkedShurikenCatapult·2 (2×1.5/1) | WebwayTravel, jink/3, serpentShield/5, CrystalTargetingMatrix·уровень 7/5, VectoredEngines·уровень 9/5 |
| Wraithlord | 1×36 · 8 · 12 · 3 | 8/8 · 2 · 6 | 2×BrightLance·2 (1×6/6), 2×Flamer·1 (1×1.5/1), Ghostglaive | WebwayTravel, auraOfFear, hammerOfWrath·T10/3 |
| FirePrism | 1×36 · 8 · 10 · 4 | 6/8 · 0 · – | PrismCannonLance·3 (1×8/7), ShurikenCannonFirePrism·2 (3×2/1) | WebwayTravel, jink/3, cycleWeapon, LinkedFire/1, CrystalTargetingMatrix·уровень 7/5, VectoredEngines·уровень 9/5 |
| Warlock | 4×4 · 0 · 10 · 3 | 8/8 · 2 · 1 | SingingSpearMelee, SingingSpearRanged·2 (1×4/4), ShurikenPistol·1 (1×1.5/1) | WebwayTravel, GateOfInfinity/5, Hammerhand/3, CleansingFlame?/5 |
| WarpSpider | 5×3.5 · 8 · 10 · 3 | 8/8 · 1 · 1 | DeathSpinner·1 (2×3/0) | WebwayTravel, WarpJumpGenerator/3 |
| AvatarOfKhaine | 1×30 · 8 · 12 · 3 | 12/12 · 5 · 3 | WailingDoomMelee | WebwayTravel, auraOfFear, KhaineAwakened, PresenceOfKhain, Impaled/3, GodOfWar/10, hammerOfWrath·T10/3 |
| CrimsonHunter | 1×24 · 6 · 10 · 6 | 6/8 · 0 · – | 2×BrightLance·2 (1×6/6), PulseLaser·3 (4×3/6) | WebwayTravel, jink/3, VectorDancer/5 |
| HemlockWraithfighter | 1×24 · 6 · 10 · 6 | 6/8 · 0 · – | 2×HeavyDScythe·1 (1×12/6) | WebwayTravel, auraOfFear, jink/3, VectorDancer/5, Shrouding/3, Dominate·уровень 9/1 |
| WarWalker | 3×16 · 6 · 10 · 3 | 6/8 · 0 · – | BrightLance·2 (1×6/6), Starcannon·2 (3×3/6) | WebwayTravel, scout/3, CrystalTargetingMatrix·уровень 7/5, VectoredEngines·уровень 9/5, hammerOfWrath·T10/3 |
| Wraithknight | 1×56 · 8 · 12 · 3 | 8/8 · 2 · 6 | Suncannon·3 (8×3/6), 2×Starcannon·2 (3×3/6) | WebwayTravel, auraOfFear, jumpPack/3, stomp/1, hammerOfWrath·T10/3 |
| Scorpion | 1×92 · 8 · 10 · 3 | 6/8 · 0 · – | TwinLinkedPulsar·3 (6×6/8), ShurikenCannon·2 (3×3/1) | WebwayTravel, auraOfFear, VectoredEngines·уровень 9/5 |

</details>

<details>
<summary>Технический справочник — черты и маркеры</summary>

| Юнит | Черты без requiredUpgrade в списке traits |
|---|---|
| Guardian | BattleFocus, Fleet, SpiritPreservation |
| Autarch | BattleFocus, Bulky, Forceshield, Hero, Psyker, SpiritPreservation |
| Ranger | BattleFocus, Fleet, Infiltrate, MoveThroughCover, Shrouded, SpiritPreservation |
| ShiningSpear | AerobaticGrace, BattleFocus, реактивный мотоцикл, неутомимость, VeryBulky, SpiritPreservation |
| FarseerSkyrunner | BattleFocus, Hero, реактивный мотоцикл, Psyker, неутомимость, RuneArmour, SpiritPreservation, VeryBulky |
| HowlingBanshee | BansheeMask, Dodge, BattleFocus, Fleet, SpiritPreservation |
| Spiritseer | BattleFocus, Fleet, Hero, Psyker, RuneArmour, SpiritPreservation |
| FireDragon | AssuredDestruction, BattleFocus, Fleet, SpiritPreservation |
| Hornet | машина на антигравитационной подушке, техника, SpiritPreservation |
| VaulsWrathSupportBattery | BattleFocus, Fleet, SpiritPreservation, VeryBulky |
| тёмный жнец | InescapableAccuracy, медленное, но уверенное наступление, ReaperRangefinder, SpiritPreservation |
| Vyper | OpenTopped, машина на антигравитационной подушке, техника, SpiritPreservation |
| Wraithblade | Bulky, Forceshield, Fearless, Rage, SpiritPreservation |
| WaveSerpent | SerpentShield, машина на антигравитационной подушке, Tank, Transport, техника, SpiritPreservation |
| Wraithlord | Fearless, монстр, MoveThroughCover, неутомимость, SpiritPreservation |
| FirePrism | машина на антигравитационной подушке, Tank, техника, SpiritPreservation |
| Warlock | BattleFocus, Fleet, Psyker, RuneArmour, SpiritPreservation |
| WarpSpider | BattleFocus, Bulky, Fleet, HitAndRun, SpiritPreservation |
| AvatarOfKhaine | BattleFocus, Daemon, Fleet, Hero, MoltenBody, монстр, MoveThroughCover, SpiritPreservation, Unique, Fearless |
| CrimsonHunter | MarksmansEye, летательный аппарат, Skyhunter, SpiritPreservation, техника |
| HemlockWraithfighter | SpiritStones, летательный аппарат, техника, SpiritPreservation |
| WarWalker | BattleFocus, PowerField, Fleet, OpenTopped, техника, Walker, SpiritPreservation |
| Wraithknight | Fearless, FeelNoPain, Gargantuan, монстр, MoveThroughCover, неутомимость, Scattershield, Smash, Strikedown, SpiritPreservation |
| Scorpion | ScorpionDamage, TitanHoloFields, MoveThroughCover, машина на антигравитационной подушке, SuperHeavy, Tank, техника, SpiritPreservation |

</details>

## Некроны

**На старте** — 1 × Каноптековые пауки, 2 × Воины Некронов.

Меняйте раненых воинов на свежих до гибели последнего бойца. На третьем уровне против тяжёлой техники добавьте уничтожителей. На пятом уровне в тесном проходе замените две группы воинов одной группой бессмертных.

**Вопрос для теста.** Сколько бойцов успевает восстановиться между атаками противника?

| Уровень | Отряд | Как использовать | Где нанять | Цена |
|---|---|---|---|---|
| 0 | **Воины Некронов** | После залпа отведите повреждённый отряд за соседний и начните ремонт | Призывающее ядро | 30 эн. |
| 1 | **Каноптековые скарабеи** | Блокируйте клетку и прикрывайте отход | Каноптекская матрица | 15 эн., 15 руды |
| 1 | **Криптеки** | Защитите раненый отряд, пока тот отходит на ремонт | Каноптекская матрица | 20 эн., 20 руды, 80 влияния |
| 1 | **Освежёванные** | Перехватывайте пехоту на фланге | Призывающее ядро | 30 эн. |
| 1 | **Лорд** | Ведите воинов некронов в бой и прикрывайте их от атак вблизи | Призывающее ядро | 40 эн., 80 влияния |
| 1 | **Могильный клинок** | Перерезайте маршрут подкреплений | Гипостильный храм | 40 руды |
| 2 | **Смертоуказатели** | Добивайте открытую приоритетную цель | Призывающее ядро | 40 эн. |
| 2 | **Ковчег духов** | Подвезите пехоту к линии | Гипостильный храм | 40 руды |
| 3 | **Аннигиляционная баржа** | Обстреливайте скопления лёгкой пехоты | Гипостильный храм | 60 руды |
| 3 | **Каноптековый реаниматор** | Поддерживайте восстановление воинов и выпускайте скарабеев для прикрытия | Каноптекская матрица<br>Рабы дома Вечности (ур. 4) | 20 эн., 20 руды |
| 3 | **Каноптековые пауки** | Выбирайте между расширением и малым пилоном | Каноптекская матрица<br>Рабы дома Вечности (ур. 4) | 20 эн., 20 руды |
| 3 | **Уничтожители** | Пробивайте броню тяжёлой цели с двух клеток | Призывающее ядро | 60 эн. |
| 4 | **Лорд-уничтожитель** | Сопровождайте мобильную ударную группу | Гипостильный храм | 30 эн., 30 руды, 120 влияния |
| 4 | **Преторианцы Триархии** | Перепрыгивайте заслон | Призывающее ядро | 60 эн. |
| 4 | **Триархические охотники** | Сначала атакуйте крупную цель этой машиной, затем остальными стрелками | Гипостильный храм | 60 руды |
| 5 | **Каноптековые призраки** | Атакуйте тыловые отряды и отходите на ремонт до окружения | Гиперфазовый нексус | 30 эн., 30 руды |
| 5 | **Уничтожитель-хексмарк** | Встречайте группы лёгкой пехоты у прохода | Гиперфазовый нексус | 60 руды |
| 5 | **Бессмертные** | Чередуйте на передовой два отряда, чтобы раненые успевали восстановиться | Некрополь Бессмертных | 60 эн. |
| 6 | **Ковчег «Судный день»** | Оставьте за пехотой и стреляйте с трёх клеток в дальнобойном режиме | Гиперфазовый нексус | 80 руды |
| 6 | **Ночная коса** | Перебрасывайте пехоту на фланг | Некрополь Бессмертных | 30 эн., 30 руды |
| 6 | **Трансцендентный К'тан** | Атакуйте самостоятельно или сохраните для объединения с обелиском | Некрополь Бессмертных | 50 эн., 50 руды, 100 влияния |
| 7 | **Гибельная коса** | Бейте по технике с воздуха | Гиперфазовый нексус | 40 эн., 40 руды |
| 7 | **Скорпехи-уничтожители** | Завершайте прорыв после огневой подготовки | Некрополь Бессмертных | 80 эн. |
| 8 | **Монолит** | Закрепляйте плацдарм тяжёлой платформой | Некрополь Бессмертных | 160 руды |
| 8 | **Обелиск** | Удерживайте участок до объединения с осколком К’тана | Гиперфазовый нексус | 80 эн., 80 руды |
| 10 | **Тяжёлый конструкт сераптек** | Занимайте центр при устойчивом доходе | Гиперфазовый нексус | 160 эн., 160 руды |

[К списку фракций](#1-карта-решений) · [Противостояния](#противостояния)

<details>
<summary>Тактика, экономика и расчёты по файлам игры</summary>

**План.** При штабе 12O и 9E неудобно заказывать только пехоту. Warrior требует 30E, GhostArk — 40O. Их пара расходует разные запасы. В начале берегите Spyder для города и ремонта. На уровень 3 CanoptekSpyder и Reanimator можно нанять в Heroes, с уровень 4 также через строительство. Ищите NecronTomb для основания города и время сопровождения. Покупки PurchaseOre и PurchaseEnergy конкурируют за влияние с восстановлением на фронте.

**Два источника восстановления.** У Warrior, Immortal и SkorpekhDestroyer есть ReanimationProtocols. Это +1 HP за ход и ещё по единице с исследованиями уровень 3, уровень 5 и уровень 8. LivingMetal задаёт те же ступени для своих носителей. У Cryptek, Lord и DestroyerLord вместе с ReanimationProtocols есть HeroReanimationBonus (+0,5 HP и ещё +0,5 с ReanimationProtocols2). NecrodermisRepair — отдельное действие. У Warrior оно требует повреждения, 10I, одного доступного очка действия, восстанавливает 25% максимума и имеет перезарядку 5. На уровень 2 расход очка ограничен нулём, исходное требование остаётся. На уровень 7 добавляется 15% максимума, на уровень 9 перезарядка сокращается на 2. Сравните ремонт перед выстрелом и после него. Отмечайте также число вернувшихся моделей.

**Размен.** Два Warrior и один Immortal стоят одинаковые 60E и 3E за ход. У пары 30 HP и броня 6, у одиночной группы 24 HP и броня 8. Пара требует P60 и две клетки, Immortal — P42 и одну. Фиксированное лечение выгоднее при распределённом уроне по нескольким уцелевшим группам. Противник должен концентрировать огонь. Ремонт Immortal стоит уже 20I, Skorpekh — 30I. На уровень 7 Skorpekh с 40 HP выигрывает от процентного ремонта, если доживает до своего хода.

**Другие пути.** На уровень 4 ScarabHive у Spyder и Reanimator создаёт CanoptekScarab1 с Summon на три хода. Это временный заслон. Малый пилон ставит Spyder, большой — штаб. На T10 TheBoundCoalescent у TranscendentCtan выбирает соседний союзный Obelisk. В endTargets есть удаление компонентов и создание TesseractVault. Сравнивайте полученную платформу с двумя отдельными отрядами и двумя независимыми действиями.

У SmallGaussPylon 36 HP и дальность 3, у GaussPylon 96 HP и дальность 4. Для TesseractVault с 100 HP базовая сумма затрат на Obelisk и TranscendentCtan составляет P108 в двух очередях, 130E, 130O и 100I. Содержание компонентов до слияния — по 6,5E и 6,5O.

### Город и производство

**Старт** — 1 × CanoptekSpyder, 2 × Warrior. Ресурсы — 50E 50O 25I. Базовые бонусы штаба — 9E 12O 6I 6 исслед. 17 лояльн. 6 лимита.

| Здание | T | Цена | Содержание | Работники / слоты | Базовый выход |
|---|---|---|---|---|---|
| руда | 0 | P24 15E 15O | 0.5E 0.5O | 1 / 1 | 6O |
| энергия | 0 | P24 15E 15O | 0.5E 0.5O | 1 / 1 | 6E |
| исследование | 0 | P24 15E 15O | 0.5E 0.5O | 1 / 1 | 6 исслед. |
| влияние | 0 | P24 15E 15O | 0.5E 0.5O | 1 / 1 | 6I |
| лояльность | 0 | P30 20E 20O | 1E 1O | 1 / 1 | 6 лояльн. |
| Housing | 0 | P30 20E 20O | 1E 1O | 0 / 1 | 6 лимита |
| Infantry | 0 | P36 25E 25O | 1E 1O | 1 / 1 | P6 2E 2I |
| Heroes | 1 | P36 25E 25O | 1E 1O | 1 / 1 | P6 1E 1O 2 лимита |
| Vehicles | 1 | P36 25E 25O | 1E 1O | 1 / 1 | P6 2O 2I |
| строительство | 4 | P48 40E 40O | 1.5E 1.5O | 1 / 1 | P6 2E 2O 2I |
| AdvancedVehicles | 5 | P48 40E 40O | 4E | 2 / 2 | P12 4O 2I 1 лимита |
| AdvancedInfantry | 5 | P48 40E 40O | 4O | 2 / 2 | P12 4E 2I 1 лимита |
| EnergyOre | 7 | P42 30E 30O | 1E 1O | 2 / 2 | 7E 7O 1I 1 лимита |

### Два варианта развития

| Порог | Очереди и такты | Стройка · работники/слоты | Войска / за ход | Остаток за ход | Такты группы |
|---|---|---|---|---|---|
| уровень 2 | Infantry → Warrior (5), Warrior (5)<br>Vehicles → GhostArk (6) | P72 50E 50O · 2/2 | P96 60E 40O / 3E 2O | +2.5E +9.5O +12I | 10 |
| уровень 5 | Infantry → HeavyDestroyer (7)<br>AdvancedInfantry → Immortal (4)<br>Heroes → CanoptekReanimator (6) | P120 90E 90O · 4/4 | P120 140E 20O / 7E 1O | +3.5E +5.5O +12I | 7 |

**Порядок вложений.** При старте через Infantry на два Warrior после постройки нужно ещё 60E, в начальном запасе останется 25E. Если энергия задерживает заказ, переводите руду в GhostArk через Vehicles. Второй состав требует 230E вместе со стройкой. Даже при положительном остатке после выпуска отложите покупку Immortal, если она задержит ответ на броню.

#### Выбор цели

| Профиль · дальность | П2 | П6 | П8 | П10 | Т6 | М10 | У10, % | П8/P42 |
|---|---|---|---|---|---|---|---|---|
| Warrior · 2 | 4,6 | 2,9 | 2,1 | 1,2 | 2,9 | 1,2 | 1,3 | 2,9 |
| HeavyDestroyer · 2 | 3,3 | 5,0 | 6,7 | 8,9 | 13,3 | 8,9 | 9,3 | 6,7 |
| Immortal · 2 | 12,0 | 13,5 | 10,5 | 7,5 | 13,5 | 7,5 | 7,8 | 10,5 |

**Конкуренция и баланс.** На уровень 3 HeavyDestroyer уже доступен за те же 60E, что Immortal на уровень 5. По М10 он впереди даже до проверки Gauss, по П2 сильно проигрывает. Потеря одной модели убирает половину его стволов против четверти у Immortal. Два Warrior обеспечивают два независимых направления восстановления. Проверяйте, сколько залпов Tesla нужно, чтобы оправдать AdvancedInfantry, и сравнивайте с двумя полными группами на двух клетках.

[Расчёт и ограничения](#семь-контрольных-целей) · [Карта решений](#1-карта-решений)

</details>

<details>
<summary>Справочник для сверки с XML — названия, исследования, сроки и содержание</summary>

| Уровень | Название в игре | Код отряда | Здание → исследование | Цена / содержание | Такты · расходы за пять ходов |
|---|---|---|---|---|---|
| 0 | Воины Некронов | `Warrior` | Infantry | P30 30E / 1.5E | 5 · 37.5E |
| 1 | Каноптековые скарабеи | `CanoptekScarab` | Heroes | P30 15E 15O / 0.75E 0.75O | 5 · 18.75E 18.75O |
| 1 | Криптеки | `Cryptek` | Heroes | P36 20E 20O 80I / 1E 1O | 6 · 25E 25O 80I |
| 1 | Освежёванные | `FlayedOne` | Infantry → FlayedOne | P30 30E / 1.5E | 5 · 37.5E |
| 1 | Лорд | `Lord` | Infantry → Lord | P36 40E 80I / 2E | 6 · 50E 80I |
| 1 | Могильный клинок | `TombBlade` | Vehicles | P36 40O / 2O | 6 · 50O |
| 2 | Смертоуказатели | `Deathmark` | Infantry → Deathmark | P36 40E / 2E | 6 · 50E |
| 2 | Ковчег духов | `GhostArk` | Vehicles → GhostArk | P36 40O / 2O | 6 · 50O |
| 3 | Аннигиляционная баржа | `AnnihilationBarge` | Vehicles → AnnihilationBarge | P42 60O / 3O | 7 · 75O |
| 3 | Каноптековый реаниматор | `CanoptekReanimator` | Heroes → CanoptekReanimator, строительство → CanoptekReanimator (уровень 4) | P36 20E 20O / 1E 1O | 6/6 · 25E 25O |
| 3 | Каноптековые пауки | `CanoptekSpyder` | Heroes → CanoptekSpyder, строительство → CanoptekSpyder (уровень 4) | P36 20E 20O / 1E 1O | 6/6 · 25E 25O |
| 3 | Уничтожители | `HeavyDestroyer` | Infantry → HeavyDestroyer | P42 60E / 3E | 7 · 75E |
| 4 | Лорд-уничтожитель | `DestroyerLord` | Vehicles → DestroyerLord | P42 30E 30O 120I / 1.5E 1.5O | 7 · 37.5E 37.5O 120I |
| 4 | Преторианцы Триархии | `TriarchPraetorian` | Infantry → TriarchPraetorian | P42 60E / 3E | 7 · 75E |
| 4 | Триархические охотники | `TriarchStalker` | Vehicles → TriarchStalker | P42 60O / 3O | 7 · 75O |
| 5 | Каноптековые призраки | `CanoptekWraith` | AdvancedVehicles | P42 30E 30O / 1.5E 1.5O | 4 · 37.5E 37.5O |
| 5 | Уничтожитель-хексмарк | `HexmarkDestroyer` | AdvancedVehicles | P36 60O / 2O | 3 · 70O |
| 5 | Бессмертные | `Immortal` | AdvancedInfantry | P42 60E / 3E | 4 · 75E |
| 6 | Ковчег «Судный день» | `DoomsdayArk` | AdvancedVehicles → DoomsdayArk | P48 80O / 4O | 4 · 100O |
| 6 | Ночная коса | `NightScythe` | AdvancedInfantry → NightScythe | P42 30E 30O / 3E 3O | 4 · 45E 45O |
| 6 | Трансцендентный К'тан | `TranscendentCtan` | AdvancedInfantry → TranscendentCtan | P48 50E 50O 100I / 2.5E 2.5O | 4 · 62.5E 62.5O 100I |
| 7 | Гибельная коса | `DoomScythe` | AdvancedVehicles → DoomScythe | P48 40E 40O / 4E 4O | 4 · 60E 60O |
| 7 | Скорпехи-уничтожители | `SkorpekhDestroyer` | AdvancedInfantry → SkorpekhDestroyer | P48 80E / 4E | 4 · 100E |
| 8 | Монолит | `Monolith` | AdvancedInfantry → Monolith | P60 160O / 8O | 5 · 200O |
| 8 | Обелиск | `Obelisk` | AdvancedVehicles → Obelisk | P60 80E 80O / 4E 4O | 5 · 100E 100O |
| 10 | Тяжёлый конструкт сераптек | `SeraptekHeavyConstruct` | AdvancedVehicles → SeraptekHeavyConstruct | P72 160E 160O / 8E 8O | 6 · 200E 200O |

</details>

<details>
<summary>Технические профили — характеристики, оружие и способности</summary>

| Юнит | Число × HP · броня · мораль · ход | Точность Б/Д · атаки Б · сила | Оружие · дальность (атаки × урон / пробитие) | Действия · T / перезарядка |
|---|---|---|---|---|
| Warrior | 5×3 · 6 · 10 · 3 | 8/8 · 1 · 1.5 | GaussFlayer·2 (1×1.5/1) | NecrodermisRepair/5, DimensionalCorridor·уровень 1/3 |
| CanoptekScarab | 5×5 · 2 · 12 · 4 | 6/4 · 3 · 1 | CloseCombatWeapon | EndlessSwarm, NecrodermisRepair/5 |
| Cryptek | 1×18 · 6 · 12 · 3 | 8/8 · 1 · 1.5 | StaffOfLight·2 (1×8/4) | NecrodermisRepair/5, DimensionalCorridor·уровень 1/3, ResurrectionOrb/3, Chronometron/1, MindshackleScarabs/1, SolarPulse/5 |
| FlayedOne | 5×3 · 6 · 10 · 3 | 8/2 · 1 · 1.5 | 2×FlayerClaws | NecrodermisRepair/5, DimensionalCorridor·уровень 1/3, auraOfFear |
| Lord | 1×22 · 8 · 12 · 3 | 8/8 · 3 · 2 | StaffOfLight·2 (1×8/4), Voidblade | NecrodermisRepair/5, DimensionalCorridor·уровень 1/3, VoidStrike/3, StaffofSearingLight/5–3, TheArtOfWar, RoyalGuard/5 |
| TombBlade | 2×7 · 6 · 10 · 5 | 8/8 · 1 · 1.5 | 2×TwinLinkedGaussBlaster·2 (2×1/0) | NecrodermisRepair/5, turboBoost/3, jink/3, hammerOfWrath·уровень 9/3, DimensionalCorridor·уровень 1/3 |
| Deathmark | 5×3 · 6 · 10 · 3 | 8/8 · 1 · 1.5 | SynapticDisintegrator·3 (2×1/1) | NecrodermisRepair/5, DimensionalCorridor·уровень 1/3, HuntersFromHyperspace/10, scout/3 |
| GhostArk | 1×24 · 6 · 12 · 4 | 6/8 · 0 · – | GaussFlayerArrayGhostark·2 (6×1.5/1), GaussFlayerArrayManned·2 (6×1.5/1) | NecrodermisRepair/5, jink/3, QuantumShielding·уровень 7/2 |
| AnnihilationBarge | 1×24 · 7 · 12 · 4 | 6/8 · 0 · – | GaussCannon·2 (2×2/4), TwinLinkedTeslaDestructor·2 (6.5×2/0) | NecrodermisRepair/5, jink/3, QuantumShielding·уровень 7/2 |
| CanoptekReanimator | 1×24 · 6 · 12 · 3 | 6/6 · 1 · 2 | 2×AtomiserBeam·2 (3×3/0) | FoundCityNecrons, NecrodermisRepair/5, ClearTile/1, auraOfFear, hammerOfWrath·уровень 9/3, NanoscarabReanimationBeam, ScarabHive·уровень 4/7, GloomPrism·уровень 8 |
| CanoptekSpyder | 1×24 · 6 · 12 · 3 | 6/6 · 2 · 2 | 2×CloseCombatWeapon, TwinLinkedParticleBeamer·2 (1×3/1) | NecrodermisRepair/5, FoundCityNecrons, ClearTile/1, auraOfFear, ScarabHive·уровень 4/7, FabricatorClawArray/1, GloomPrism·уровень 8, hammerOfWrath·уровень 9/3, SmallGaussPylon·уровень 6/10 |
| HeavyDestroyer | 2×10 · 8 · 12 · 3 | 8/10 · 1 · 1.5 | HeavyGaussCannon·2 (1×8/6) | NecrodermisRepair/5, DimensionalCorridor·уровень 1/3 |
| DestroyerLord | 1×32 · 8 · 12 · 3 | 8/8 · 5 · 1 | Warscythe | NecrodermisRepair/5, DimensionalCorridor·уровень 1/3, JetCharge/3, BloodyCrusade, DestructionProtocols, Reaper/10 |
| TriarchPraetorian | 3×7 · 8 · 12 · 4 | 8/8 · 3 · 2 | RodOfCovenantMelee, RodOfCovenantRanged·2 (3×1/2) | NecrodermisRepair/5, DimensionalCorridor·уровень 1/3, jumpPack/3 |
| TriarchStalker | 1×24 · 7 · 12 · 4 | 8/8 · 3 · – | HeatRayFocused·2 (3×6/8) | NecrodermisRepair/5, QuantumShielding·уровень 7/2, cycleWeapon, hammerOfWrath·уровень 9/3 |
| CanoptekWraith | 2×10 · 8 · 12 · 5 | 8/8 · 3 · 3 | WhipCoils | NecrodermisRepair/5 |
| HexmarkDestroyer | 2×15 · 6 · 12 · 3 | 8/8 · 2 · 2 | 6×EnmiticDisintegratorPistol·1 (1×1.2/2) | NecrodermisRepair/1, DimensionalCorridor·уровень 1/3, DimensionalTranslocation/10 |
| Immortal | 4×6 · 8 · 12 · 3 | 8/8 · 1 · 1.5 | TeslaCarbine·2 (1.5×3/3) | NecrodermisRepair/5, DimensionalCorridor·уровень 1/3 |
| DoomsdayArk | 1×32 · 8 · 12 · 4 | 6/8 · 0 · – | DoomsdayCannonHighPower·3 (1×10/8), DoomsdayCannonLowPower·2 (1×6/4) | NecrodermisRepair/5, GaussFlayerArray/1, jink/3, QuantumShielding·уровень 7/2 |
| NightScythe | 1×30 · 7 · 12 · 5 | 6/8 · 0 · – | 2×TeslaDestructor·2 (5×2/0) | NecrodermisRepair/5, jink/3, supersonic/3 |
| TranscendentCtan | 1×20 · 6 · 12 · 3 | 12/12 · 4 · 3 | CloseCombatWeapon | NecrodermisRepair/5, auraOfFear, WrithingWorldscape, hammerOfWrath·уровень 9/3, transdimensionalThunderbolt/3, skyOfFallingStars/3, seismicAssault·уровень 9/3, TheBoundCoalescent·T10 |
| DoomScythe | 1×24 · 7 · 12 · 6 | 6/8 · 0 · – | 2×DeathRay·2 (1×12/8) | NecrodermisRepair/5, jink/3, supersonic/3 |
| SkorpekhDestroyer | 5×8 · 8 · 12 · 3 | 8/8 · 2 · 2 | HyperphaseThreshers | NecrodermisRepair/5, DimensionalCorridor·уровень 1/3 |
| Monolith | 1×64 · 10 · 12 · 3 | 6/8 · 0 · – | ParticleWhip·2 (1×10/6) | NecrodermisRepair/5, GaussFluxArc/1 |
| Obelisk | 1×64 · 10 · 12 · 3 | 6/8 · 0 · – | 4×TeslaSphere·2 (5×4/0) | auraOfFear, NecrodermisRepair/5, GravityPulse |
| SeraptekHeavyConstruct | 1×72 · 8 · 12 · 3 | 8/8 · 3 · 6 | 2×SynapticObliterator·3 (2×12/6), 2×TransdimensionalProjector·2 (1×3/4) | NecrodermisRepair/5, hammerOfWrath·уровень 9/3, auraOfFear, stomp/1 |

</details>

<details>
<summary>Технический справочник — черты и маркеры</summary>

| Юнит | Черты без requiredUpgrade в списке traits |
|---|---|
| Warrior | ReanimationProtocols |
| CanoptekScarab | EntropicStrike, Fearless, LivingMetal, MoveThroughCover, Swarms |
| Cryptek | Hero, ReanimationProtocols, Technomancer, HeroReanimationBonus |
| FlayedOne | ReanimationProtocols, Infiltrate |
| Lord | Hero, ReanimationProtocols, HeroReanimationBonus |
| TombBlade | реактивный мотоцикл, Nebuloscope, LivingMetal, VeryBulky |
| Deathmark | ReanimationProtocols |
| GhostArk | AssaultVehicle, LivingMetal, OpenTopped, машина на антигравитационной подушке, Transport, техника |
| AnnihilationBarge | LivingMetal, OpenTopped, машина на антигравитационной подушке, техника |
| CanoptekReanimator | Fearless, VeryBulky, MoveThroughCover, LivingMetal, неутомимость, монстр, Walker |
| CanoptekSpyder | Fearless, VeryBulky, MoveThroughCover, LivingMetal, неутомимость, монстр |
| HeavyDestroyer | Bulky, реактивный ранец, неутомимость, ReanimationProtocols |
| DestroyerLord | Bulky, Hero, реактивный ранец, PreferredEnemy, ReanimationProtocols, HeroReanimationBonus |
| TriarchPraetorian | Bulky, Fearless, ReanimationProtocols |
| TriarchStalker | LivingMetal, OpenTopped, TargetingRelay, техника, Walker |
| CanoptekWraith | Fearless, Fleet, LivingMetal, MoveThroughCover, VeryBulky, WraithForm, Wraithflight |
| HexmarkDestroyer | InescapableDeath, MultiThreatEliminator1, LivingMetal, FeelNoPain, Walker |
| Immortal | ReanimationProtocols |
| DoomsdayArk | LivingMetal, OpenTopped, машина на антигравитационной подушке, техника |
| NightScythe | летательный аппарат, InvasionBeams, LivingMetal, Transport, техника |
| TranscendentCtan | Fearless, ImmuneToNaturalLaw, MoveThroughCover, неутомимость, Smash |
| DoomScythe | летательный аппарат, LivingMetal, техника |
| SkorpekhDestroyer | Bulky, HardwiredForDestruction, ReanimationProtocols |
| Monolith | EternityGate, LivingMetal, машина на антигравитационной подушке, Tank, техника |
| Obelisk | MoveThroughCover, LivingMetal, машина на антигравитационной подушке, SuperHeavy, техника |
| SeraptekHeavyConstruct | ContainmentField, LivingMetal, MoveThroughCover, Smash, Strikedown, SuperHeavy, техника, Walker |

</details>

## Орки

**На старте** — 1 × Меки, 3 × Парни.

Сначала перекройте проход парнями. Понторезов держите на две клетки от цели и оставляйте им часть движения для точного залпа. Если противник отходит, до заказа меганобов проверьте, хватит ли влияния на пять ходов без боя.

**Вопрос для теста.** На каком ходу армия начинает тратить накопленное влияние?

| Уровень | Отряд | Как использовать | Где нанять | Цена |
|---|---|---|---|---|
| 0 | **Парни** | Идите первыми и задержите врага перед стрелками. В затишье следите за расходом влияния | Куча для Дакки<br>Загон банды (ур. 2) | 10 пищи, 10 руды |
| 1 | **Айболила** | Лечите пехоту, пока в отряде ещё остались бойцы | Куча для Дакки | 20 пищи, 20 руды, 80 влияния |
| 1 | **Баивые багги** | Найдите слабый фланг | Культ скорости | 30 руды |
| 2 | **Жыгало-парни** | Выжигайте плотный пехотный заслон | Куча для Дакки | 15 пищи, 15 руды |
| 2 | **Меки** | Основывайте город или сопровождайте технику | Двор Меков | 15 эн., 15 пищи |
| 2 | **Баивые матациклисты** | Преследуйте отходящих | Культ скорости | 40 руды |
| 2 | **Чудила** | Поддерживайте парней психосилами в бою за проход | Куча для Дакки | 20 эн., 20 пищи, 80 влияния |
| 3 | **Банки-убийцы** | Закрывайте проход перед стрелками | Двор Меков | 20 эн., 20 руды |
| 3 | **Мегатрак Реактивный лом** | Контратакуйте на открытом фланге | Культ скорости | 40 руды |
| 3 | **Танкобои** | Стреляйте по машинам из-за спин пехоты. Против монстров бонус к пробитию не действует | Куча для Дакки | 20 пищи, 20 руды |
| 4 | **Понторезы** | Стреляйте с двух клеток из-за спин парней. Сохраните запас движения для бонуса к точности | Боссовская яма | 30 пищи, 30 руды |
| 4 | **Камандос** | Обойдите линию к расчётам | Куча для Дакки | 25 пищи, 25 руды |
| 4 | **Мека-пушка** | Держите под огнём подход к позиции с трёх клеток | Двор Меков | 30 эн., 30 руды |
| 4 | **Варбосс** | Наступайте вместе с парнями, чтобы они успели добраться до стрелков противника | Боссовская яма | 40 пищи, 40 руды, 80 влияния |
| 5 | **Баивая фура** | Доставьте меганобов прямо к месту боя, сократив путь под огнём | Культ скорости | 60 руды |
| 5 | **Смертодред** | Ломайте строй в тесном проходе | Кузня дредов | 60 руды |
| 5 | **Смертолёт** | Атакуйте машины с тыла | Двор Меков | 30 эн., 30 руды |
| 5 | **Меганоб** | Займите точку, если у противника мало оружия с высоким пробитием | Боссовская яма | 30 пищи, 30 руды |
| 6 | **Башой Мек** | Сопровождайте тяжёлые машины | Кузня дредов | 40 эн., 40 пищи |
| 6 | **Дакка-истребитель** | Перехватывайте самолёты | Боссовская яма | 40 эн., 40 руды |
| 6 | **Убойный разрывала** | Направьте на участок, где обычным стрелкам не хватает бронепробития | Кузня дредов | 80 руды |
| 7 | **Жыгало-бомбила** | Бомбите плотные группы после разведки | Кузня дредов | 50 эн., 50 руды |
| 7 | **Сквигосвинщики** | Преследуйте монстров | Боссовская яма | 40 пищи, 40 руды |
| 8 | **Горканавт** | Прикрывайте наступление тяжёлой пехоты | Кузня дредов | 60 эн., 60 руды |
| 9 | **Разразила-истребитель** | Атакуйте тяжёлую цель с воздуха | Кузня дредов | 60 эн., 60 руды |
| 10 | **Гигантский Сквиггот** | Принимайте первый удар при штурме | Боссовская яма | 100 пищи, 100 руды |

[К списку фракций](#1-карта-решений) · [Противостояния](#противостояния)

<details>
<summary>Тактика, экономика и расчёты по файлам игры</summary>

**План.** Наступайте волнами, чтобы оплачивать следующий бой. Стартовый Mek нужен и для города, и для ремонта. На уровень 2 Colonizers открывает нового Mek. Housing того же тира стоит P30 и 60O, занимает два слота, даёт лимит +6, P4 и позволяет выпускать Boy. На уровень 4 из Colonizers выходит MekGun. Потеря инженера в этот момент вытесняет из очереди огневую поддержку.

**Доход от боя.** На Boy и меганоб есть MightMakesRight с influencePerCombatFromUpkeepFactor +3 и Scavenger с orePerKillValue +3. Их улучшения дают по +33% к соответствующим коэффициентам. Это разные события. Один бой без убийства и одно добивание нужно записывать раздельно. GreenTideHealing усиливает healingRate на 50%, с HealingRate есть дополнительный модификатор 25%.

У MobRule вклад союзника в области равен −0,03 к коэффициенту потерь морали с нижней границей −0,30. Сгруппировав Boy, проверьте, окупает ли устойчивость к морали уязвимость к площадному урону. У Waaagh и Animosity записаны изменения атак и лояльности от 2 до 20% с разными знаками. Эти диапазоны не определяют пороги перехода между рангами. Записывайте запас и изменение I, текущий ранг и число атак до и после боя. Проверяйте отдельно ProphetOfTheWaaagh у Warboss с +1 движения, +2 брони и усилением коэффициента дохода от боя.

**Пик уровень 4–уровень 5.** Warboss, FlashGitz и меганоб занимают Heroes. При нехватке I ставьте FlashGitz позади Boy и не задерживайте подход ради героя. Warboss и два меганоб требуют 10I содержания за ход ещё до транспорта. С Battlewagon это 13I. Штаб, Heroes и Vehicles вместе дают 10I. Если учитывать только их и этот отряд с транспортом, за пять ходов без боя уйдёт 15I из запаса. С строительство, тремя Boy и Mek из примера ниже расход запаса составит уже 27,5I. Против такой группы выгодно отступать с огнём, избегая дешёвых жертв. На уровень 8 Gorkanaut добавит ещё 6I в ход, поэтому перед заказом проверьте доход без сражений.

При потере темпа используйте запас руды на Warbuggy для разведки или прикрытия открытого фланга. Сравнивайте с расходом того же ресурса на выход к Heroes. Вторая машина не должна задерживать первую полноценную ударную группу.

### Город и производство

**Старт** — 1 × Mek, 3 × Boy. Ресурсы — 25E 25F 50O 25I. Базовые бонусы штаба — 6E 6F 6O 6I 6 исслед. 17 лояльн. 6 лимита.

| Здание | T | Цена | Содержание | Работники / слоты | Базовый выход |
|---|---|---|---|---|---|
| пища | 0 | P24 30O | 1E | 1 / 1 | 6F |
| руда | 0 | P24 30O | 1E | 1 / 1 | 6O |
| энергия | 0 | P24 30O | 1O | 1 / 1 | 6E |
| исследование | 0 | P24 30O | 1E | 1 / 1 | 6 исслед. |
| влияние | 0 | P24 30O | 1E | 1 / 1 | 6I |
| лояльность | 0 | P30 40O | 2E | 1 / 1 | 6 лояльн. |
| Infantry | 0 | P36 50O | 2E | 1 / 1 | P6 2F 2I |
| Vehicles | 1 | P36 50O | 2E | 1 / 1 | P6 2O 2I |
| Housing | 2 | P30 60O | 2E | 0 / 2 | P4 6 лимита |
| Colonizers | 2 | P36 50O | 2E | 1 / 1 | P6 2E 2I |
| Heroes | 4 | P48 80O | 4E | 2 / 2 | P12 4F 2O 2I |
| строительство | 4 | P48 80O | 3E | 1 / 1 | P6 2O 2I 1 лимита |
| AdvancedVehicles | 5 | P48 80O | 4E | 2 / 2 | P12 2E 4O 2I |

### Два варианта развития

| Порог | Очереди и такты | Стройка · работники/слоты | Войска / за ход | Остаток за ход | Такты группы |
|---|---|---|---|---|---|
| уровень 3 | Infantry → Boy (4), Boy (4), Tankbusta (6) | P36 50O · 1/1 | P84 40F 40O / 4F 4I | +1E -0.5F +8O +1.5I | 14 |
| уровень 5 | Heroes → Warboss (4), меганоб (4), меганоб (4)<br>Vehicles → Battlewagon (7) | P84 130O · 3/3 | P174 100F 160O 80I / 10F 3O 13I | -3E -4.5F +9O -5.5I | 12 |

**Порядок вложений.** Если оппонент отступает, начните с Infantry и пища. Первая группа тогда даёт +5,5F, но 0E. Для второй группы энергия, пища и влияние вместе меняют остаток на +1E, +1,5F, +8O и +0,5I. На них дополнительно нужны P72 и 90O. Даже без потерь нет достаточного запаса I для частых новых расходов.

#### Выбор цели

| Профиль · дальность | П2 | П6 | П8 | П10 | Т6 | М10 | У10, % | П8/P42 |
|---|---|---|---|---|---|---|---|---|
| Boy · Б | 6,7 | 4,0 | 2,7 | 1,3 | 4,0 | 1,3 | 1,4 | 4,7 |
| Tankbusta · 2 | 3,3 | 5,0 | 6,7 | 5,0 | 8,3 | 5,0 | 5,2 | 7,8 |
| FlashGitz · 2 | 16,0 | 12,0 | 9,3 | 6,7 | 12,0 | 6,7 | 6,9 | 9,3 |

**Конкуренция и баланс.** На уровень 3 TankHunters увеличивает пробитие ракет против техника с 4 до 6. По Т6 это 10 вместо 8,3. У FlashGitz Gitfinda при movement больше нуля поднимает точность с 6 до 8 и результат по Т6 с 12 до 16. Проверьте именно остаток движения перед атакой. Если проход простреливается, первый FlashGitz разумнее второго меганоб. Риск вытеснения Tankbusta проверяйте отдельно до и после открытия бомбы.

[Расчёт и ограничения](#семь-контрольных-целей) · [Карта решений](#1-карта-решений)

</details>

<details>
<summary>Справочник для сверки с XML — названия, исследования, сроки и содержание</summary>

| Уровень | Название в игре | Код отряда | Здание → исследование | Цена / содержание | Такты · расходы за пять ходов |
|---|---|---|---|---|---|
| 0 | Парни | `Boy` | Infantry, Housing (уровень 2) | P24 10F 10O / 1F 1I | 4/6 · 15F 10O 5I |
| 1 | Айболила | `Painboy` | Infantry → Painboy | P36 20F 20O 80I / 2F 2I | 6 · 30F 20O 90I |
| 1 | Баивые багги | `Warbuggy` | Vehicles | P30 30O / 1.5O 1.5I | 5 · 37.5O 7.5I |
| 2 | Жыгало-парни | `BurnaBoy` | Infantry → BurnaBoy | P30 15F 15O / 1.5F 1.5I | 5 · 22.5F 15O 7.5I |
| 2 | Меки | `Mek` | Colonizers | P30 15E 15F / 1.5F 1.5I | 5 · 15E 22.5F 7.5I |
| 2 | Баивые матациклисты | `Warbiker` | Vehicles → Warbiker | P36 40O / 2O 2I | 6 · 50O 10I |
| 2 | Чудила | `Weirdboy` | Infantry → Weirdboy | P36 20E 20F 80I / 2F 2I | 6 · 20E 30F 90I |
| 3 | Банки-убийцы | `KillaKan` | Colonizers → KillaKan | P36 20E 20O / 1E 1O 2I | 6 · 25E 25O 10I |
| 3 | Мегатрак Реактивный лом | `MegatrakkScrapjet` | Vehicles → MegatrakkScrapjet | P36 40O / 2O 2I | 6 · 50O 10I |
| 3 | Танкобои | `Tankbusta` | Infantry → Tankbusta | P36 20F 20O / 2F 2I | 6 · 30F 20O 10I |
| 4 | Понторезы | `FlashGitz` | Heroes | P42 30F 30O / 2.5F 2.5I | 4 · 42.5F 30O 12.5I |
| 4 | Камандос | `Kommando` | Infantry → Kommando | P39 25F 25O / 3F 3I | 7 · 40F 25O 15I |
| 4 | Мека-пушка | `MekGun` | Colonizers → MekGun | P36 30E 30O / 1.5E 1.5O 3I | 6 · 37.5E 37.5O 15I |
| 4 | Варбосс | `Warboss` | Heroes | P48 40F 40O 80I / 4F 4I | 4 · 60F 40O 100I |
| 5 | Баивая фура | `Battlewagon` | Vehicles → Battlewagon | P42 60O / 3O 3I | 7 · 75O 15I |
| 5 | Смертодред | `DeffDread` | AdvancedVehicles | P42 60O / 3O 3I | 4 · 75O 15I |
| 5 | Смертолёт | `Deffkopta` | Colonizers → Deffkopta | P42 30E 30O / 1.5E 1.5O 3I | 7 · 37.5E 37.5O 15I |
| 5 | Меганоб | `меганоб` | Heroes → меганоб | P42 30F 30O / 3F 3I | 4 · 45F 30O 15I |
| 6 | Башой Мек | `BigMek` | AdvancedVehicles → BigMek | P48 40E 40F / 2E 2F 4I | 4 · 50E 50F 20I |
| 6 | Дакка-истребитель | `Dakkajet` | Heroes → Dakkajet | P48 40E 40O / 2E 2O 4I | 4 · 50E 50O 20I |
| 6 | Убойный разрывала | `KillBursta` | AdvancedVehicles → KillBursta | P48 80O / 4O 4I | 4 · 100O 20I |
| 7 | Жыгало-бомбила | `BurnaBommer` | AdvancedVehicles → BurnaBommer | P54 50E 50O / 2.5E 2.5O 5I | 5 · 62.5E 62.5O 25I |
| 7 | Сквигосвинщики | `SquighogBoy` | Heroes → SquighogBoy | P48 40F 40O / 2F 2O 4I | 4 · 50F 50O 20I |
| 8 | Горканавт | `Gorkanaut` | AdvancedVehicles → Gorkanaut | P54 60E 60O / 3E 3O 6I | 5 · 75E 75O 30I |
| 9 | Разразила-истребитель | `WazbomBlastajet` | AdvancedVehicles → WazbomBlastajet | P60 60E 60O / 3E 3O 6I | 5 · 75E 75O 30I |
| 10 | Гигантский Сквиггот | `GargantuanSquiggoth` | Heroes → GargantuanSquiggoth | P60 100F 100O / 10F 10I | 5 · 150F 100O 50I |

</details>

<details>
<summary>Технические профили — характеристики, оружие и способности</summary>

| Юнит | Число × HP · броня · мораль · ход | Точность Б/Д · атаки Б · сила | Оружие · дальность (атаки × урон / пробитие) | Действия · T / перезарядка |
|---|---|---|---|---|
| Boy | 6×3 · 2 · 6 · 3 | 8/4 · 2 · 1 | Slugga·1 (1×1.5/0), Choppa | ereWeGo/5, Stikkbomb·уровень 1/10 |
| Painboy | 1×24 · 5 · 6 · 3 | 8/4 · 2 · 1 | UrtySyringe | ereWeGo/5, DoksTools/1, PickYaPoizon/3, CyborkImplants/3, ExperimentalProcedure/5 |
| Warbuggy | 1×18 · 6 · 6 · 4 | 8/6 · 6 · – | 2×TwinLinkedBigShoota·2 (3×2/1) | Stikkbomb·уровень 1/10 |
| BurnaBoy | 4×3 · 4 · 6 · 3 | 8/4 · 2 · 1 | Burna·1 (1×1.5/1) | ereWeGo/5, Stikkbomb·уровень 1/10 |
| Mek | 5×3 · 3 · 6 · 3 | 8/4 · 2 · 1 | KustomMegaSlugga·1 (1×6/6) | foundCity, ClearTile/1, ereWeGo/5, meksTools/1, TankbustaBomb·уровень 4/10 |
| Warbiker | 3×6 · 5 · 6 · 4 | 8/4 · 3 · 1 | TwinLinkedDakkagun·1 (2×2/1), Choppa | ereWeGo/5, WarbikeTurboBoost/3, hammerOfWrath·T10/3, TankbustaBomb·уровень 4/10 |
| Weirdboy | 1×24 · 2 · 6 · 3 | 8/4 · 2 · 1.5 | WeirdboyStaff | ereWeGo/5, Frazzle/1, DaBigZzap/2, Krumpify/3, DaJump/5–5 |
| KillaKan | 2×12 · 5 · 6 · 3 | 4/6 · 1 · 2 | Skorcha·1 (1×2/2), KanKlaw | hammerOfWrath·T10/3 |
| MegatrakkScrapjet | 1×20 · 6 · 8 · 4 | 6/4 · 2 · 3 | RokkitKannon·2 (1×6/4), TwinLinkedBigShoota·2 (3×2/1), 2×WingMissiles·2 (1×6/4), NoseDrill | ereWeGo/5 |
| Tankbusta | 5×3 · 4 · 6 · 3 | 8/4 · 2 · 1 | RokkitLauncha·2 (1×6/4) | ereWeGo/5, Stikkbomb·уровень 1/10, TankbustaBomb·уровень 4/10, ammoRunt·уровень 6/5 |
| FlashGitz | 4×7 · 6 · 6 · 3 | 8/6 · 2 · 1.5 | Snazzgun·2 (4×2/3) | ereWeGo/5, Stikkbomb·уровень 1/10, ammoRunt·уровень 6/5 |
| Kommando | 5×5 · 2 · 6 · 4 | 8/6 · 2 · 1 | KustomShoota·1 (4×1.5/1) | ereWeGo/5, Stikkbomb·уровень 1/5, TankbustaBomb·уровень 4/5, DaBigAlphaKrump/5 |
| MekGun | 2×10 · 6 · 4 · 3 | 4/6 · 1 · 0.75 | TraktorKannon·3 (1×12/6) | ammoRunt·уровень 6/5 |
| Warboss | 1×32 · 5 · 10 · 3 | 10/4 · 3 · 1 | PowerKlaw, AttackSquig, SnazzgunWarboss·2 (8×2/1) | cycleWeapon, ereWeGo/5, DaMegaKrumpa, DakkaDiscipline, BustHeads, ProphetOfTheWaaagh/10 |
| Battlewagon | 1×40 · 6 · 8 · 4 | 6/4 · 0 · – | BigShoota·2 (3×2/1), ZzapGun·2 (1×8/6), RokkitLauncha·2 (1×6/4), BigShootaarray·2 (3×2/1), RokkitLaunchaarray·2 (1×6/4), RokkitLaunchaarray·2 (1×6/4), BigShootaarray·2 (3×2/1) | grabbinKlaw·уровень 6/3 |
| DeffDread | 1×32 · 9 · 8 · 3 | 8/6 · 2 · 2 | 2×RokkitLauncha·2 (1×6/4), 2×PowerKlaw | hammerOfWrath·T10/3, ereWeGo/5 |
| Deffkopta | 3×9 · 6 · 6 · 4 | 8/6 · 2 · 1.5 | TwinLinkedBigShoota·2 (3×2/1) | turboBoost/3, jink/3, scout/3, hammerOfWrath·T10/3, Bigbomm/10 |
| меганоб | 3×8 · 10 · 6 · 3 | 8/4 · 2 · 1.5 | TwinLinkedShoota·1 (2×1.5/0), PowerKlaw | ereWeGo/5, Stikkbomb·уровень 1/10 |
| BigMek | 3×8 · 6 · 10 · 3 | 8/4 · 2 · 1.5 | KustomMegaBlasta·2 (2×5/6) | KustomForceField, ereWeGo/5, meksTools/1, ammoRunt·уровень 6/5, TankbustaBomb·уровень 4/10 |
| Dakkajet | 1×24 · 6 · 6 · 6 | 6/6 · 0 · – | 3×TwinLinkedSupaShoota·2 (3×3/2) | supersonic/3, jink/3 |
| KillBursta | 1×48 · 7 · 10 · 4 | 6/4 · 0 · – | BurstaKannon·2 (1×12/6), BigShootaarray·2 (3×2/1), RokkitLaunchaarray·2 (1×6/4), BigShootaarray·2 (3×2/1), RokkitLaunchaarray·2 (1×6/4) | auraOfFear |
| BurnaBommer | 1×40 · 6 · 6 · 5 | 6/6 · 0 · – | TwinLinkedSupaShoota·2 (3×3/2), 4×SkorchaMissile·1 (1×6/6) | supersonic/3, jink/3, burnaBomb/3 |
| SquighogBoy | 3×12 · 6 · 6 · 4 | 6/6 · 1 · 2 | StikkaRanged·2 (2×4/4), SquighogJaws | ereWeGo/5, hammerOfWrath·T10/3 |
| Gorkanaut | 1×60 · 9 · 8 · 3 | 8/4 · 1 · 6 | DeffstormMegaShoota·2 (7×3/2), 2×TwinLinkedBigShoota·2 (3×2/1), 2×RokkitLauncha·2 (1×6/4), Skorcha·1 (1×2/2), KlawOfGork | hammerOfWrath·T10/3 |
| WazbomBlastajet | 1×40 · 6 · 6 · 6 | 6/6 · 0 · – | TwinLinkedSupaShoota·2 (3×3/2), TwinLinkedWazbomMegaKannon·2 (1×12/4), SmashaGun·3 (1×8/6) | supersonic/3, jink/3 |
| GargantuanSquiggoth | 1×120 · 6 · 8 · 3 | 4/4 · 3 · 12 | CloseCombatWeapon, 3×BigShootaarray·2 (3×2/1), 3×RokkitLaunchaarray·2 (1×6/4) | auraOfFear, hammerOfWrath·T10/3, SupaLobba/1, stomp/1 |

</details>

<details>
<summary>Технический справочник — черты и маркеры</summary>

| Юнит | Черты без requiredUpgrade в списке traits |
|---|---|
| Boy | CreateOrkoidFungusOnDeath, FuriousCharge, MightMakesRight, MobRule, GreenTideHealing, Scavenger |
| Painboy | CreateOrkoidFungusOnDeath, Hero, FuriousCharge, MightMakesRight, MobRule, GreenTideHealing, Scavenger |
| Warbuggy | CreateOrkoidFungusOnDeath, MightMakesRight, OpenTopped, GreenTideHealing, Scavenger, техника |
| BurnaBoy | CreateOrkoidFungusOnDeath, FuriousCharge, MightMakesRight, MobRule, GreenTideHealing, Scavenger |
| Mek | CreateOrkoidFungusOnDeath, MightMakesRight, MobRule, GreenTideHealing, Scavenger |
| Warbiker | Bike, CreateOrkoidFungusOnDeath, FuriousCharge, MightMakesRight, MobRule, GreenTideHealing, Scavenger, VeryBulky |
| Weirdboy | Hero, MightMakesRight, MobRule, GreenTideHealing, Scavenger, FeelNoPain, Psyker |
| KillaKan | CreateOrkoidFungusOnDeath, MightMakesRight, GreenTideHealing, Scavenger, техника, Walker |
| MegatrakkScrapjet | CreateOrkoidFungusOnDeath, MightMakesRight, GreenTideHealing, Scavenger, техника |
| Tankbusta | CreateOrkoidFungusOnDeath, MightMakesRight, MobRule, GreenTideHealing, Scavenger, TankHunters |
| FlashGitz | CreateOrkoidFungusOnDeath, MightMakesRight, MobRule, Gitfinda, GreenTideHealing, Scavenger |
| Kommando | Infiltrate, ForestStalker, RuinStalker, MoveThroughCover, CreateOrkoidFungusOnDeath, GreenTideHealing, MightMakesRight, MobRule, Scavenger |
| MekGun | CreateOrkoidFungusOnDeath, MightMakesRight, GreenTideHealing, Scavenger |
| Warboss | CreateOrkoidFungusOnDeath, Hero, MightMakesRight, MobRule, Warboss, GreenTideHealing, Scavenger |
| Battlewagon | AssaultVehicle, CreateOrkoidFungusOnDeath, MightMakesRight, OpenTopped, GreenTideHealing, Scavenger, Tank, Transport, техника |
| DeffDread | CreateOrkoidFungusOnDeath, MightMakesRight, GreenTideHealing, Scavenger, техника, Walker |
| Deffkopta | CreateOrkoidFungusOnDeath, HitAndRun, реактивный мотоцикл, MightMakesRight, MobRule, неутомимость, GreenTideHealing, Scavenger, VeryBulky |
| меганоб | Bulky, CreateOrkoidFungusOnDeath, FuriousCharge, MightMakesRight, MobRule, GreenTideHealing, Scavenger, медленное, но уверенное наступление |
| BigMek | Bulky, CreateOrkoidFungusOnDeath, FuriousCharge, Gitfinda, MightMakesRight, MobRule, GreenTideHealing, Scavenger |
| Dakkajet | CreateOrkoidFungusOnDeath, Flyboss, летательный аппарат, GreenTideHealing, MightMakesRight, Scavenger, техника |
| KillBursta | AssaultVehicle, CreateOrkoidFungusOnDeath, MightMakesRight, MoveThroughCover, GreenTideHealing, Scavenger, Tank, Transport, техника |
| BurnaBommer | CreateOrkoidFungusOnDeath, летательный аппарат, GreenTideHealing, GrotGunner, MightMakesRight, Scavenger, техника |
| SquighogBoy | BeastSnagga, MobRule, CreateOrkoidFungusOnDeath, GreenTideHealing, MightMakesRight, Scavenger, FuriousCharge, VeryBulky |
| Gorkanaut | CreateOrkoidFungusOnDeath, GreenTideHealing, MightMakesRight, Scavenger, Transport, техника, Walker |
| WazbomBlastajet | BlastajetAttackRun, BlastajetForceField, CreateOrkoidFungusOnDeath, летательный аппарат, GreenTideHealing, MightMakesRight, Scavenger, техника |
| GargantuanSquiggoth | AssaultVehicle, Fearless, Gargantuan, MightMakesRight, монстр, MoveThroughCover, неутомимость, GreenTideHealing, Smash, Strikedown, Transport |

</details>

## Сёстры битвы

**На старте** — 1 × Госпитальерки, 2 × Сёстры Битвы.

Отводите раненых к госпитальеркам. На третьем уровне выбирайте воздаятельниц с тяжёлыми болтерами против многочисленной пехоты, обычных воздаятельниц — против тяжёлой техники. Обеим группам лучше занять позицию заранее.

**Вопрос для теста.** Как меняются потери противника, если стрелкам приходится двигаться перед залпом?

| Уровень | Отряд | Как использовать | Где нанять | Цена |
|---|---|---|---|---|
| 0 | **Сёстры Битвы** | Держите строй рядом с лекарем | Боевая часовня | 40 рекв. |
| 1 | **Арко-флагеллянты** | Задержите противника в ближнем бою, пока сёстры занимают позицию | Боевая часовня | 30 рекв. |
| 1 | **Инквизитор Ордо Еретикус** | Вызовите подкрепления туда, где противник теснит сестёр | Монастырь легатин | 60 рекв., 120 влияния |
| 1 | **Серафим** | Перепрыгните через передовую и атакуйте стрелков | Помазанный ангар | 40 рекв. |
| 2 | **Целестинки-инсидиантки** | Охотьтесь на изолированный отряд | Боевая часовня | 40 рекв. |
| 2 | **Диалогус** | Помогайте линии сохранять мораль | Монастырь легатин | 20 рекв., 20 эн., 80 влияния |
| 2 | **Икононосицы** | Держите рядом с сёстрами, которые первыми встретят врага | Монастырь легатин | 20 рекв., 20 эн. |
| 2 | **Испепелитель** | Подвезите штурмовую пехоту и выжигайте заслон | Помазанный ангар | 60 рекв. |
| 3 | **Канонисса** | Ведите сестёр битвы в атаку на центральную точку | Монастырь легатин | 20 рекв., 20 эн., 80 влияния |
| 3 | **Госпитальерки** | Лечите уцелевших или основайте город | Монастырь легатин<br>Мастерская Министорум (ур. 4) | 25 рекв., 25 эн. |
| 3 | **Умертвитель** | Контратакуйте у линии стрелков | Помазанный ангар | 60 рекв. |
| 3 | **Воздаятельницы** | Подготовьте позицию в двух клетках от танка и стреляйте без движения | Боевая часовня | 60 рекв. |
| 3 | **Воздаятельницы с тяжёлыми болтерами** | Расстреливайте пехоту с защищённой позиции | Боевая часовня | 60 рекв. |
| 3 | **Техножрец машиновидец** | Ремонтируйте технику и укрепляйте участок | Монастырь легатин<br>Мастерская Министорум (ур. 4) | 20 рекв., 20 эн. |
| 4 | **Доминионки** | Вычищайте скопления лёгкой пехоты | Боевая часовня | 60 рекв. |
| 4 | **Сёстры-репентии** | Атакуйте тяжёлую цель после того, как союзники отвлекут огонь. Без брони сёстры уязвимы на подходе | Боевая часовня | 30 рекв., 30 эн. |
| 5 | **Каратели** | Прикрывайте пехоту огнём | Арсенал верных | 80 рекв. |
| 5 | **Зефирим** | Прыгайте к дальнобойной поддержке | Святилище Святой-Мученицы | 60 рекв. |
| 6 | **Экзорцист** | Обстреливайте цели с трёх клеток, оставив пехоту между собой и врагом | Арсенал верных | 120 рекв. |
| 6 | **Истребитель «Молния»** | Защищайте тыл от авиации | Святилище Святой-Мученицы | 30 рекв., 30 эн. |
| 7 | **Неприкосновенные целестинки** | Встаньте между героем и противником на пути к цели | Святилище Святой-Мученицы | 80 рекв. |
| 7 | **Святая Целестина** | Ведите повторную атаку | Святилище Святой-Мученицы | 60 рекв., 60 эн., 240 влияния |
| 8 | **Штурмовик «Мститель»** | Усиливайте удар с воздуха | Арсенал верных | 60 рекв., 60 эн. |
| 8 | **Шагоход «Парагон»** | Удерживайте ближний рубеж против техники | Святилище Святой-Мученицы | 120 рекв. |
| 10 | **Рыцарь-копейщик «Церастус»** | Давите на тяжёлую цель в ближнем бою | Арсенал верных | 240 рекв. |

[К списку фракций](#1-карта-решений) · [Противостояния](#противостояния)

<details>
<summary>Тактика, экономика и расчёты по файлам игры</summary>

**План.** У стартового Hospitaller два назначения, SacredHealing и основание города. До уровень 3 замены нет. При сильных нейтралах сначала сохраните обе группы BattleSister, при безопасной границе сравните это с ранним расширением. На уровень 3 различайте Retributor против брони и RetributorHeavyBolter против пехоты. На уровень 4 HolySite даёт по 1,5R, I и исследований до других эффектов. Одна исследование даёт 6 исследований, поэтому ради конкретного технологического срока смешанный выход может оказаться невыгодным.

**Мораль открывает действия.** У BattleSister LightOfTheEmperor стоит 5I, даёт +3 HP и UsedActOfFaith на ход. Перезарядка 5, с SimulacrumImperialis меньше на 2. Broken запрещает действие. При Shaken нужен LaudHailer, например от Dialogus. У OathOfFaith при Broken есть ещё −17% точности. ShieldOfFaith даёт минимумы 0,17 неуязвимости и защиты от witchfire при отсутствии Broken. VowOfTheMilitantOrder распространяет эти минимумы на Broken. Проверяйте доступ к лечению отдельно от сохранения защиты.

При исчезновении носителя MartyrSpirit союзные Sisters в радиусе 1 получают AvengingZeal на ход. Это −0,17 к потерям морали, с AvengeTheMartyrs есть ещё −0,17. Проверьте порядок применения относительно самой потери отряда.

**Чудеса.** Для Repentia на уровень 4 MiracleOfPurifyingAgony даёт +75% атак и Agony на три хода за 40I. Применяйте перед контактом и вычитайте собственные потери. MiracleOfDivineShielding уровень 5 за те же 40I действует один ход. В файле буквально заданы invulnerableDamageReduction min 10.00, movementMax add −99 и accuracy mul −10.00. Это повод измерить ограничения движка. До проверки используйте как гипотезу для удержания точки ценой потери активности. У обоих чудес перезарядка 5.

**Поздний бой.** На уровень 5 Castigator и Zephyrim дают разные ответы на один заслон, огонь через него или обход. На уровень 7 проверяйте Bodyguard у Sacresant рядом с Celestine. На уровень 8 ParagonWarsuit имеет две модели по 16 HP, броню 10, техника и ShieldOfFaith. Полученные 16 единиц урона могут убрать половину группы. В тесте сравните число оставшихся атак до и после потери модели с одноцелевой машиной.

StrongpointOfFaith от инженера на уровень 6 имеет 50 HP, Transport и три профиля вооружения. Для проверки разместите его так, чтобы огнемёт дальности 1 прикрывал точку, а мультимельта дальности 2 перекрывала подход техники.

### Город и производство

**Старт** — 1 × Hospitaller, 2 × BattleSister. Ресурсы — 75R 25E 25I. Базовые бонусы штаба — 12R 6E 6I 6 исслед. 17 лояльн. 6 лимита.

| Здание | T | Цена | Содержание | Работники / слоты | Базовый выход |
|---|---|---|---|---|---|
| реквизиции | 0 | P24 30R | 1E | 1 / 1 | 6R |
| энергия | 0 | P24 30R | 1R | 1 / 1 | 6E |
| исследование | 0 | P24 30R | 1E | 1 / 1 | 6 исслед. |
| влияние | 0 | P24 30R | 1E | 1 / 1 | 6I |
| лояльность | 0 | P30 40R | 2E | 1 / 1 | 6 лояльн. |
| Housing | 0 | P30 40R | 2E | 0 / 1 | 6 лимита |
| Infantry | 0 | P36 50R | 2E | 1 / 1 | P6 2R 2I |
| Heroes | 1 | P36 50R | 2R | 1 / 1 | P6 2E 2 лимита |
| Vehicles | 1 | P36 50R | 2E | 1 / 1 | P6 2R 2I |
| HolySite | 4 | P24 40R | 1E | 1 / 1 | 1.5R 1.5I 1.5 исслед. |
| строительство | 4 | P48 80R | 3E | 1 / 1 | P6 2R 2E 2I |
| AdvancedInfantry | 5 | P48 80R | 4E | 2 / 2 | P12 4R 4I |
| AdvancedVehicles | 5 | P48 80R | 4E | 2 / 2 | P12 4R 4I |

Без обычной позиции исследования в этой цепочке — Auxiliaries.

### Два варианта развития

| Порог | Очереди и такты | Стройка · работники/слоты | Войска / за ход | Остаток за ход | Такты группы |
|---|---|---|---|---|---|
| уровень 3 | Infantry → BattleSister (6), RetributorHeavyBolter (7)<br>Vehicles → Seraphim (6) | P72 100R · 2/2 | P114 140R / 7R | +6R +0E +12I | 13 |
| уровень 3 | Vehicles → Immolator (7)<br>Infantry → Retributor (7), Retributor (7) | P72 100R · 2/2 | P126 180R / 9R | +4R +0E +12I | 14 |

**Порядок вложений.** Когда пехота соперника уже рядом, ставьте Infantry. Против обхода стройте Vehicles для Seraphim. В обоих вариантах E выходит в ноль. энергия перед дополнительной исследование оставит второй группе +3R и +5E с учётом обеих построек. Две группы Retributor требуют 120R, поэтому при дефиците сначала выпускайте одну и используйте стартовых сестёр для прикрытия.

#### Выбор цели

| Профиль · дальность | П2 | П6 | П8 | П10 | Т6 | М10 | У10, % | П8/P42 |
|---|---|---|---|---|---|---|---|---|
| BattleSister · 2 | 9,2 | 5,8 | 4,2 | 2,5 | 5,8 | 2,5 | 2,6 | 4,9 |
| ArcoFlagellant · Б | 11,1 | 6,7 | 4,4 | 2,2 | 6,7 | 2,2 | 2,3 | 6,2 |
| Retributor · 2 | 5,3 | 8,0 | 10,7 | 13,3 | 16,0 | 13,3 | 13,9 | 10,7 |
| RetributorHeavyBolter · 2 | 16,0 | 10,7 | 8,0 | 5,3 | 10,7 | 5,3 | 5,6 | 8,0 |
| SisterRepentia · Б | 10,7 | 15,0 | 13,3 | 10,7 | 16,0 | 10,7 | 11,1 | 13,3 |

**Конкуренция и баланс.** На уровень 3 выбор специализации почти чистый эксперимент с теми же ценой, защитой и дальностью. Heavy Bolter выигрывает по П2 втрое, MultiMelta по М10 в 2,5 раза. Против смешанной группы разделите профили. На уровень 4 Repentia дают 13,3 по П8, но при потере одной из четырёх моделей до контакта останется 10. Проверяйте доставку и Божественная защита до вывода о превосходстве штурма.

[Расчёт и ограничения](#семь-контрольных-целей) · [Карта решений](#1-карта-решений)

</details>

<details>
<summary>Справочник для сверки с XML — названия, исследования, сроки и содержание</summary>

| Уровень | Название в игре | Код отряда | Здание → исследование | Цена / содержание | Такты · расходы за пять ходов |
|---|---|---|---|---|---|
| 0 | Сёстры Битвы | `BattleSister` | Infantry | P36 40R / 2R | 6 · 50R |
| 1 | Арко-флагеллянты | `ArcoFlagellant` | Infantry → ArcoFlagellant | P30 30R / 1.5R | 5 · 37.5R |
| 1 | Инквизитор Ордо Еретикус | `OrdoHereticusInquisitor` | Heroes | P42 60R 120I / 1R 1E | 7 · 65R 5E 120I |
| 1 | Серафим | `Seraphim` | Vehicles | P36 40R / 2R | 6 · 50R |
| 2 | Целестинки-инсидиантки | `CelestianInsidiant` | Infantry → CelestianInsidiant | P36 40R / 2R | 6 · 50R |
| 2 | Диалогус | `Dialogus` | Heroes → Dialogus | P36 20R 20E 80I / 1R 1E | 6 · 25R 25E 80I |
| 2 | Икононосицы | `Imagifier` | Heroes → Imagifier | P36 20R 20E / 1R 1E | 6 · 25R 25E |
| 2 | Испепелитель | `Immolator` | Vehicles → Immolator | P42 60R / 3R | 7 · 75R |
| 3 | Канонисса | `Canoness` | Heroes → Canoness | P36 20R 20E 80I / 1R 1E | 6 · 25R 25E 80I |
| 3 | Госпитальерки | `Hospitaller` | Heroes → Hospitaller, строительство → Hospitaller (уровень 4) | P36 25R 25E / 1R 1E | 6/6 · 30R 30E |
| 3 | Умертвитель | `Mortifier` | Vehicles → Mortifier | P42 60R / 3R | 7 · 75R |
| 3 | Воздаятельницы | `Retributor` | Infantry → Retributor | P42 60R / 3R | 7 · 75R |
| 3 | Воздаятельницы с тяжёлыми болтерами | `RetributorHeavyBolter` | Infantry → Retributor | P42 60R / 3R | 7 · 75R |
| 3 | Техножрец машиновидец | `TechpriestEnginseerSisterOfBattle` | Heroes → TechpriestEnginseerSisterOfBattle, строительство → TechpriestEnginseerSisterOfBattle (уровень 4) | P36 20R 20E / 1R 1E | 6/6 · 25R 25E |
| 4 | Доминионки | `Dominion` | Infantry → Dominion | P42 60R / 3R | 7 · 75R |
| 4 | Сёстры-репентии | `SisterRepentia` | Infantry → SisterRepentia | P42 30R 30E / 1.5R 1.5E | 7 · 37.5R 37.5E |
| 5 | Каратели | `Castigator` | AdvancedVehicles | P48 80R / 4R | 4 · 100R |
| 5 | Зефирим | `Zephyrim` | AdvancedInfantry | P42 60R / 3R | 4 · 75R |
| 6 | Экзорцист | `Exorcist` | AdvancedVehicles → Exorcist | P54 120R / 6R | 5 · 150R |
| 6 | Истребитель «Молния» | `LightningFighter` | AdvancedInfantry → LightningFighter | P42 30R 30E / 3E | 4 · 30R 45E |
| 7 | Неприкосновенные целестинки | `CelestianSacresant` | AdvancedInfantry → CelestianSacresant | P48 80R / 4R | 4 · 100R |
| 7 | Святая Целестина | `SaintCelestine` | AdvancedInfantry → SaintCelestine | P54 60R 60E 240I / 3R 3E | 5 · 75R 75E 240I |
| 8 | Штурмовик «Мститель» | `AvengerStrikeFighter` | AdvancedVehicles → AvengerStrikeFighter | P54 60R 60E / 4E | 5 · 60R 80E |
| 8 | Шагоход «Парагон» | `ParagonWarsuit` | AdvancedInfantry → ParagonWarsuit | P54 120R / 6R | 5 · 150R |
| 10 | Рыцарь-копейщик «Церастус» | `CerastusKnightLancer` | AdvancedVehicles → CerastusKnightLancer | P66 240R / 12R | 6 · 300R |

</details>

<details>
<summary>Технические профили — характеристики, оружие и способности</summary>

| Юнит | Число × HP · броня · мораль · ход | Точность Б/Д · атаки Б · сила | Оружие · дальность (атаки × урон / пробитие) | Действия · T / перезарядка |
|---|---|---|---|---|
| BattleSister | 5×2.5 · 8 · 8 · 3 | 6/8 · 1.5 · 1 | Boltgun·2 (2×1.5/1) | FragGrenade·уровень 1/10, MeltaBomb·уровень 3/10, LightOfTheEmperor/5 |
| ArcoFlagellant | 10×1.8 · 0 · 8 · 4 | 8/2 · 1 · 1 | 2×ArcoFlail | — |
| OrdoHereticusInquisitor | 1×18 · 8 · 12 · 3 | 10/10 · 2 · 1.5 | WitchbaneCrossbow·1 (4×1.5/6), AbsolutionMaul | InquisitorialResolve, SummonCelestianInsidiants/5–3, AbsolutionMaul/3, Crusade |
| Seraphim | 5×3 · 8 · 8 · 3 | 8/6 · 1 · 1 | 2×HandFlamer·1 (2×1/0) | jumpPack/3, FragGrenade·уровень 1/10, LightOfTheEmperor/5 |
| CelestianInsidiant | 5×2.7 · 8 · 10 · 3 | 8/8 · 1.5 · 1 | CondemnorBoltPistol·1 (1×1.5/1), NullMace | FragGrenade·уровень 1/10, VirtueOfIntolerance/10 |
| Dialogus | 1×14 · 8 · 10 · 3 | 6/8 · 1.35 · 1 | DialogusStaff | SacredHealing/3, LaudHailer, EndlessCrusade/3, VerseOfHolyPiety/3–1, CatechismOfRepugnance/1, StirringRhetoric/3–1, WarHymn/3 |
| Imagifier | 3×2.5 · 8 · 8 · 3 | 8/8 · 1.5 · 1 | Boltgun·2 (2×1.5/1) | TaleOfTheWarrior/1, TaleOfTheStoic/1, TaleOfTheFaithful/1, EndlessCrusade/3, LitanyOfHealingGrace·уровень 8, FragGrenade·уровень 1/10, MeltaBomb·уровень 3/10 |
| Immolator | 1×24 · 7 · 8 · 4 | 6/8 · 0 · – | TwinLinkedHeavyFlamerImmolator·1 (2×2/2), HeavyBolter·2 (3×2/2) | createSmokeScreen·уровень 8/10, LaudHailer, HunterKillerMissile·уровень 4/6 |
| Canoness | 1×14 · 9 · 12 · 3 | 10/10 · 4 · 1.2 | PowerSword, CombiFlamer·1 (1×1.5/1) | CondemnorBoltgunSilverStake/3, ThePassion/6, LeadTheRighteous/3, BringTheCondemned!/5–3, DivineDeliverance, RighteousJudgement/3 |
| Hospitaller | 3×2.5 · 8 · 8 · 3 | 6/8 · 1.5 · 1 | BoltPistol·1 (1×1.5/1) | foundCity, ClearTile/1, EndlessCrusade/3, SacredHealing/1, MedicusMinistorum·уровень 7 |
| Mortifier | 1×24 · 6 · 8 · 3 | 8/8 · 1 · 2 | 2×HeavyFlamer·1 (1×2/2), 2×PenitentBuzzBlade | hammerOfWrath·уровень 9/3, EndlessCrusade/3 |
| Retributor | 4×2.5 · 8 · 8 · 3 | 6/8 · 1.5 · 1 | MultiMelta·2 (1×6/8) | FragGrenade·уровень 1/10, MeltaBomb·уровень 3/10, DivineBurden/6 |
| RetributorHeavyBolter | 4×2.5 · 8 · 8 · 3 | 6/8 · 1.5 · 1 | HeavyBolterSororitas·2 (3×2/2) | FragGrenade·уровень 1/10, MeltaBomb·уровень 3/10, DivineBurden/6 |
| TechpriestEnginseerSisterOfBattle | 3×3 · 8 · 10 · 3 | 6/6 · 1 · 1 | PowerAxe | foundCity, ClearTile/1, ServoArm/1, blessingsOfTheOmnissiah/1, awakenTheMachine·уровень 6/5, constructImperialStrongpoint·уровень 6/10 |
| Dominion | 4×3.75 · 8 · 8 · 3 | 6/8 · 2 · 1 | DominionFlamer·1 (1×1.8/1) | scout/3, FragGrenade·уровень 1/10, MeltaBomb·уровень 3/10, DominionRange/6 |
| SisterRepentia | 4×4 · 0 · 8 · 3 | 8/8 · 2 · 1 | Eviscerator | FragGrenade·уровень 1/10, MeltaBomb·уровень 3/10, SolaceInAnguish/6 |
| Castigator | 1×36 · 8 · 8 · 4 | 6/8 · 0 · – | CastigatorBattleCannonSanctifiedShell·2 (1×10/6), 2×HeavyBolter·2 (3×2/2), HeavyBolter·2 (3×2/2) | cycleWeapon, createSmokeScreen·уровень 8/10, BenedictionOfTheHolyMachine/4 |
| Zephyrim | 5×3.5 · 8 · 8 · 3 | 8/4 · 1.5 · 1 | BoltPistol·1 (1×1.5/1), PowerSwordZephyrim | jumpPack/3, FragGrenade·уровень 1/10, MeltaBomb·уровень 3/10, LightOfTheEmperor/5 |
| Exorcist | 1×30 · 8 · 8 · 4 | 6/8 · 0 · – | ExorcistMissileLauncher·3 (3×8/6), HeavyBolter·2 (3×2/2) | createSmokeScreen·уровень 8/10, LaudHailer?, BenedictionOfTheHolyMachine/4 |
| LightningFighter | 1×16 · 7 · 8 · 6 | 6/6 · 0 · – | 2×Lascannon·3 (1×8/6), 2×SkystrikeMissile·3 (1×4/4) | FaithDrivenAfterburn/3, jink/3, dispenseChaff·уровень 9/5 |
| CelestianSacresant | 3×7 · 10 · 10 · 3 | 8/8 · 2.5 · 1 | AnointedHalberd, BoltPistol·1 (1×1.5/1) | Bodyguard, KeepersOfTheFaith, FragGrenade·уровень 1/10, MeltaBomb·уровень 3/10 |
| SaintCelestine | 1×20 · 10 · 12 · 3 | 12/12 · 7 · 1 | TheArdentBladeMelee, TheArdentBladeRanged·2 (1×2/2) | jumpPack/3, MiraculousIntervention/10, BeaconOfFaith/5, HealingTears/3, SaintlyBlessings, TheEmperorsVengeance/5 |
| AvengerStrikeFighter | 1×24 · 7 · 8 · 5 | 6/6 · 0 · – | AvengerBoltCannon·2 (10×3/4), 2×HellstrikeMissile·3 (1×8/6) | FaithDrivenAfterburn/3, jink/3, dispenseChaff·уровень 9/5 |
| ParagonWarsuit | 2×16 · 10 · 10 · 3 | 8/8 · 2 · 1.5 | MultiMelta·2 (1×6/8), ParagonGrenadeLauncher·2 (2×3/2), ParagonWarBlade | EndlessCrusade/3, hammerOfWrath·уровень 9/3 |
| CerastusKnightLancer | 1×72 · 8 · 12 · 3 | 8/8 · 2 · 12 | CerastusShockLanceRanged·3 (6×4/6), CerastusShockLanceMelee | auraOfFear, LanceOfTheEmperor/3, hammerOfWrath·уровень 9/3, stomp/1 |

</details>

<details>
<summary>Технический справочник — черты и маркеры</summary>

| Юнит | Черты без requiredUpgrade в списке traits |
|---|---|
| BattleSister | ShieldOfFaith, MartyrSpirit, OathOfFaith |
| ArcoFlagellant | FeelNoPain, SacrificeForTheEcclesiarchy, Fearless |
| OrdoHereticusInquisitor | ShieldOfFaith, Martyrdom, Fearless, Hero |
| Seraphim | AngelicVisage, Bulky, MartyrSpirit, OathOfFaith |
| CelestianInsidiant | ShieldOfFaith, MartyrSpirit, OathOfFaith, DenunciaOratory, RitualeNullificatus |
| Dialogus | ShieldOfFaith, OathOfFaith, MartyrSpirit, Hero, Stubborn |
| Imagifier | ShieldOfFaith, MartyrSpirit, OathOfFaith |
| Immolator | ShieldOfFaith, MartyrSpirit, OathOfFaith, Tank, Transport, техника |
| Canoness | ShieldOfFaith, Martyrdom, OathOfFaith, Hero, Rosarius, Stubborn |
| Hospitaller | ShieldOfFaith, MartyrSpirit, FeelNoPain, OathOfFaith |
| Mortifier | Zealot, техника, Walker, AnguishOfTheUnredeemed, BerserkKillingMachine |
| Retributor | ShieldOfFaith, MartyrSpirit, OathOfFaith |
| RetributorHeavyBolter | ShieldOfFaith, MartyrSpirit, OathOfFaith |
| TechpriestEnginseerSisterOfBattle | — |
| Dominion | ShieldOfFaith, MartyrSpirit, OathOfFaith |
| SisterRepentia | AngelicVisage, MartyrSpirit, OathOfFaith, Fleet, Fearless |
| Castigator | ShieldOfFaith, MartyrSpirit, OathOfFaith, Tank, техника |
| Zephyrim | HitAndRun, AngelicVisage, Bulky, MartyrSpirit, OathOfFaith |
| Exorcist | ShieldOfFaith, MartyrSpirit, OathOfFaith, Tank, техника |
| LightningFighter | ShieldOfFaith, MartyrSpirit, летательный аппарат, техника |
| CelestianSacresant | ShieldOfFaith, MartyrSpirit, SacresantShield, OathOfFaith |
| SaintCelestine | ShieldOfFaith, Martyrdom, OathOfFaith, ArmourOfSaintKatherine, Hero, Fearless, HitAndRun, машина на антигравитационной подушке, Unique |
| AvengerStrikeFighter | ShieldOfFaith, MartyrSpirit, StrafingRun, техника, летательный аппарат |
| ParagonWarsuit | ShieldOfFaith, MartyrSpirit, OathOfFaith, ParagonWarsuit, техника, Walker |
| CerastusKnightLancer | IonGauntletShield, ShieldOfFaith, MartyrSpirit, MoveThroughCover, Smash, Strikedown, SuperHeavy, техника, Walker |

</details>

## Тау

**На старте** — 1 × Дрон-строитель, 2 × Воины Огня.

Отметьте одну цель и сосредоточьте на ней огонь нескольких отрядов. Если враг прорывается к стрелкам, добавьте «Кризис» с огнемётом. Против брони на дистанции двух клеток сравните его с «Невидимкой».

**Вопрос для теста.** Кто успевает первым вступить в бой с учётом времени строительства?

| Уровень | Отряд | Как использовать | Где нанять | Цена |
|---|---|---|---|---|
| 0 | **Воины Огня** | Отметьте цель до того, как остальные отряды откроют огонь | Казармы Шас'm | 15 пищи, 15 руды |
| 1 | **Команда прорыва воинов Огня** | Встречайте прорыв на короткой дистанции | Казармы Шас'm | 15 пищи, 15 руды |
| 1 | **Обученные гончие круутов** | Занимайте проход перед стрелками | Центр развёртывания вспомогательных сил | 15 эн., 15 пищи |
| 1 | **TX4 Пиранья** | Найдите фланг для атаки | Арсенал Фио'хар | 20 эн., 20 руды |
| 1 | **Веспид-жалокрыл** | Зайдите к вражеской поддержке | Центр развёртывания вспомогательных сил | 20 эн., 20 пищи |
| 2 | **Кадровый Огненный Клинок** | Усиливайте пехотную огневую линию | Казармы Шас'm | 20 пищи, 20 руды, 80 влияния |
| 2 | **Эфирный** | Сохраняйте боеспособность плотной группы | Центр развёртывания вспомогательных сил | 20 эн., 20 пищи, 80 влияния |
| 3 | **Дрон-строитель** | Основывайте город под защитой пехоты | Центр развёртывания вспомогательных сил<br>Казармы Шас'm<br>Арсенал Фио'хар<br>Литейня Брахьюран (ур. 4) | 20 эн., 20 руды |
| 3 | **TY7 «Рыба-дьявол»** | Доставьте команду прорыва на соседнюю с врагом клетку | Арсенал Фио'хар | 30 эн., 30 руды |
| 3 | **Наездники на крутоксах** | Сопровождайте подвижную пехоту | Центр развёртывания вспомогательных сил | 30 эн., 30 пищи |
| 3 | **Следопыты** | Разворачивайте дронов для контроля подхода | Казармы Шас'm | 30 пищи, 30 руды |
| 4 | **Командующий** | Выбирайте режим под наступление или оборону | Кризисный центр Хар'веса<br>Комплекс поддержки Кор’ваттра (ур. 5) | 30 эн., 30 руды, 120 влияния |
| 4 | **Команда в БСК XV8 «Кризис»** | Стреляйте ракетами с двух клеток. Когда враг подойдёт вплотную, используйте огнемёт | Кризисный центр Хар'веса | 30 пищи, 30 руды |
| 4 | **Налётчики на крутоксах** | Перехватите прорвавшуюся пехоту, чтобы стрелки могли отойти | Центр развёртывания вспомогательных сил | 30 эн., 30 пищи |
| 4 | **Команда в БСК XV25 Невидимка** | Стреляйте по бронетехнике с двух клеток. Отмечайте цель для других стрелков | Казармы Шас'm | 30 пищи, 30 руды |
| 5 | **Команда в БСК XV95 Фантом** | Отвлекайте огонь от тяжёлых стрелков | Комплекс поддержки Кор’ваттра | 40 эн., 40 руды |
| 5 | **Корабль ПВО ТХ78 Небесный скат** | Прикрывайте строй от авиации | Арсенал Фио'хар | 40 эн., 40 руды |
| 6 | **Команда в БСК XV88 «Залп»** | Ведите огонь по броне с трёх клеток | Кризисный центр Хар'веса | 40 пищи, 40 руды |
| 6 | **Боевой корабль TX7 Рыба-молот** | Меняйте позицию для выстрела по танку | Комплекс поддержки Кор’ваттра | 40 эн., 40 руды |
| 6 | **Истребитель AX3 Акула-Бритва** | Перехватывайте авиацию на фланге | Комплекс поддержки Кор’ваттра | 30 эн., 30 руды |
| 7 | **БСК XV104 Быстрина** | Усильте защиту реактором под обстрелом или выберите усиление оружия перед атакой | Кризисный центр Хар'веса | 60 эн., 60 руды |
| 7 | **Бомбардировщик АХ39 Солнечная акула** | Обстреливайте скопления пехоты и выпускайте дрона | Кризисный центр Хар'веса | 40 эн., 40 руды |
| 8 | **БСК XV107 Р'Варна** | Бейте по группам с трёх клеток | Комплекс поддержки Кор’ваттра | 80 эн., 80 руды |
| 9 | **Команда в АСК KV128 Нагон** | Разверните опоры там, откуда можно долго обстреливать подход к точке | Кризисный центр Хар'веса | 120 эн., 120 руды |
| 10 | **Тигровая акула** | Атакуйте приоритетную тяжёлую цель | Комплекс поддержки Кор’ваттра | 160 эн., 160 руды |

[К списку фракций](#1-карта-решений) · [Противостояния](#противостояния)

<details>
<summary>Тактика, экономика и расчёты по файлам игры</summary>

**Экономика.** У штаба Utopia даёт +1 за тип здания и −1 за повтор. UtopiaBonus1 на уровень 5 и UtopiaBonus на уровень 9 добавляют по 0,75 к бонусу за тип. Для повторной очереди сравните дополнительный выпуск с потерей лояльности относительно нового типа. Начальный BuilderDrone до уровень 3 незаменим. Затем его можно заказывать в нескольких очередях. KrootHound1 и VespidStingwing1 из Heroes уровень 1 — собственные варианты. ConvertWildlife выбирает нейтральные KrootHound или VespidStingwing.

**Порядок залпа.** У воин Огня маркерный маяк имеет дальность 3, требует видимость, исключает укрепления и уже отмеченную цель. На один ход выдаётся отмеченная цель. В AIO это `damageTaken mul="0.33"` для встречного участника Тау без сеть маркерных маяков. Ванильные добавка точности, сброс дистанционной защиты и снятие метки после атаки отсутствуют в замещающем файле. Сначала ставьте метку, затем стреляйте несколькими подходящими группами. сеть маркерных маяков даёт собственные +1 точности и 1,0 обхода дистанционной защиты. В контрольном опыте разделяйте этих стрелков.

**Системы поддержки.** У боевой костюм «Кризис» и Broadside ранг SupportSystems 0, у Hammerhead 1. Диапазон черты — от одного до трёх слотов по рангам 0–2. Все десять действий требуют положительного остатка.

- Восемь выдаваемых черт списывают по слоту. Для перестрелки сравните AdvancedTargetingSystem (+2 точности стрельбы) с AutomatedRepairSystem (+2 HP за ход). Для узкой специализации есть RestorativeNanites, система наведения по воздушным целям, CounterfireDefenceSystem, VectoredRetroThrusters, StimulantInjector и ShieldGenerator. Последний исключает также носителей IntegratedShieldGenerator и RiptideShieldGenerator. Counterfire даёт +2 точности на ответном огне, Thrusters добавляет движение и игнорирование зоны контроля, Stimulant даёт 0,17 Feel No Pain.
- CamouflageSystem выдаёт Infiltrate. Трассирующие боеприпасы проверяет отсутствие Тау/Трассирующие боеприпасы, но выдаёт свечение цели. В этих двух выдаваемых чертах списания слота нет. Попробуйте обе до платной системы, затем в обратном порядке. Проверяйте остаток и повторное применение, включая союзного носителя слотов другой фракции.

**система наведения по воздушным целям.** В положительной ветке +33% точности стрельбы стоят четыре trait в одном opponent без match="Any" (летательный аппарат, реактивный ранец, реактивный мотоцикл, машина на антигравитационной подушке). В отрицательной стоят четыре noTrait и −33%. Проверьте чистого летательный аппарат, чистого машина на антигравитационной подушке и наземную цель без этих признаков. Если для плюса нужны все четыре признака сразу, система может давать только штраф и расходовать слот.

**Темп.** боевой костюм «Кризис» уровень 4 доступен сразу из AdvancedInfantry, его три действия дронов требуют уровень 5. У воин Огня уже на уровень 2 базовые перезарядки Gun, Shield и Marker Drone составляют 10, 7 и 5. Pathfinder добавляет Recon, PulseAccelerator и GravInhibitor. Помимо урона дрона считайте сорванные вражеские атаки.

На уровень 6 Broadside и Hammerhead стоят по P48 и 40O. Доплата первого — 40F, второго — 40E. Первый имеет три модели и броню 10, второй — 36 HP на одной машине и движение 4. На уровень 7 BuilderDrone ставит орудийная установка «Тайдволл» за 40E и 40O в пределах одной клетки, перезарядка 10. В Vehicles действие найма скрыто и отключено. У самой позиции 32 HP, броня 6, движение 0 и SupremacyRailgun дальности 3. На уровень 8 у Riptide и R’Varna сравните режимы NovaShield, Boost и Fire. На уровень 9 заставляйте Stormsurge двигаться, иначе StabilisingAnchors даёт +100% rangedAttacks.

У GunDrone дальность 1. ShieldDrone даёт ProjectShield, MarkerDrone ставит метку, StealthDrone использует StealthField. У PulseAcceleratorDrone и GravInhibitorDrone есть соответственно PulseAccelerator и GravityWaveProjector. ReconDrone совмещает разведку и BurstCannon дальности 2. У SunShark есть InterceptorDrone со сменой оружия, у тяжёлых костюмов ShieldedMissileDrone с MissilePod. Отдельно проверяйте ForTheGreaterGood на цели с положительным максимумом морали, действие ограничивает текущую мораль нулём.

### Город и производство

**Старт** — 1 × BuilderDrone, 2 × воин Огня. Ресурсы — 25E 25F 50O 25I. Базовые бонусы штаба — 6E 6F 6O 6I 6 исслед. 17 лояльн. 6 лимита.

| Здание | T | Цена | Содержание | Работники / слоты | Базовый выход |
|---|---|---|---|---|---|
| пища | 0 | P24 30O | 1E | 1 / 1 | 6F |
| руда | 0 | P24 30O | 1E | 1 / 1 | 6O |
| энергия | 0 | P24 30O | 1O | 1 / 1 | 6E |
| исследование | 0 | P24 30O | 1E | 1 / 1 | 6 исслед. |
| влияние | 0 | P24 30O | 1E | 1 / 1 | 6I |
| лояльность | 0 | P30 40O | 2E | 1 / 1 | 6 лояльн. |
| Housing | 0 | P30 40O | 2E | 0 / 1 | 6 лимита |
| Infantry | 0 | P36 50O | 2E | 1 / 1 | P6 2F 2I |
| Heroes | 1 | P36 50O | 2I | 1 / 1 | P6 2 лимита |
| Vehicles | 1 | P36 50O | 2E | 1 / 1 | P6 1E 1O 2I |
| AdvancedInfantry | 4 | P48 80O | 4E | 2 / 2 | P12 4F 2O 2I |
| строительство | 4 | P48 80O | 3E | 1 / 1 | P6 2F 2O 2I |
| AdvancedVehicles | 5 | P48 80O | 4E | 2 / 2 | P12 4O 4I |

Без обычной позиции исследования в этой цепочке — MonstrousCreatures, Aircraft.

### Два варианта развития

| Порог | Очереди и такты | Стройка · работники/слоты | Войска / за ход | Остаток за ход | Такты группы |
|---|---|---|---|---|---|
| уровень 3 | Infantry → воин Огня (5), воин Огня (5), Pathfinder (7) | P36 50O · 1/1 | P102 60F 60O / 6F | +1E +1F +6O +10I | 17 |
| уровень 4 | Infantry → StealthBattlesuit (7)<br>AdvancedInfantry → CrisisBattlesuit (4), CrisisBattlesuit (4) | P84 130O · 3/3 | P126 90F 90O / 9F | -3E +2F +8O +12I | 8 |

**Порядок вложений.** При хорошем обзоре выпускайте Pathfinder первым за 7 тактов вместо 17. На тесном участке сравните замену одного воин Огня на Breacher без изменения цены найма. К уровень 4 одна энергия меняет остаток второй группы на +3E и +7O при прежних +2F. Для следующих 3F содержания уже нужен прирост пищи. Уникальный тип здания заодно поддерживает Utopia.

#### Выбор цели

| Профиль · дальность | П2 | П6 | П8 | П10 | Т6 | М10 | У10, % | П8/P42 |
|---|---|---|---|---|---|---|---|---|
| воин Огня · 2 | 9,2 | 5,8 | 4,2 | 2,5 | 5,8 | 2,5 | 2,6 | 5,8 |
| FireWarriorBreacher · 1 | 10,0 | 7,5 | 5,8 | 4,2 | 7,5 | 4,2 | 4,3 | 8,2 |
| Pathfinder · 2 | 8,0 | 12,0 | 11,7 | 8,3 | 15,0 | 8,3 | 8,7 | 11,7 |
| CrisisBattlesuit · 2 | 6,0 | 8,0 | 6,0 | 4,0 | 8,0 | 4,0 | 4,2 | 6,0 |
| StealthBattlesuit · 2 | 4,0 | 6,0 | 8,0 | 10,0 | 12,0 | 10,0 | 10,4 | 8,0 |

**Конкуренция и баланс.** На уровень 4 оба костюма требуют P42, 30F, 30O и 3F за ход. При готовой Infantry Stealth успеет за 7 тактов, боевой костюм «Кризис» с новой AdvancedInfantry за 12, следующий уже за 4. У боевой костюм «Кризис» 24 HP против 9. По одиночной цели с бронёй 8 и достаточным HP у ракет 6 против 12 у FusionBlaster. По П8 ограничение на попадание сокращает разрыв до 6 против 8. Сравните с Pathfinder уровень 3 за ту же цену. Он даёт 11,7 по П8, но при броне 4 теряет стрелков быстрее под слабым пробитием при равной прочей защите. Отдельно измерьте Shrouded и Stealth под огнём, маркерный маяк и дронов до и после уровень 5.

[Расчёт и ограничения](#семь-контрольных-целей) · [Карта решений](#1-карта-решений)

</details>

<details>
<summary>Справочник для сверки с XML — названия, исследования, сроки и содержание</summary>

| Уровень | Название в игре | Код отряда | Здание → исследование | Цена / содержание | Такты · расходы за пять ходов |
|---|---|---|---|---|---|
| 0 | Воины Огня | `воин Огня` | Infantry | P30 15F 15O / 1.5F | 5 · 22.5F 15O |
| 1 | Команда прорыва воинов Огня | `FireWarriorBreacher` | Infantry → FireWarriorBreacher | P30 15F 15O / 1.5F | 5 · 22.5F 15O |
| 1 | Обученные гончие круутов | `KrootHound1` | Heroes | P30 15E 15F / 0.75E 0.75F | 5 · 18.75E 18.75F |
| 1 | TX4 Пиранья | `Piranha` | Vehicles | P36 20E 20O / 1.5O | 6 · 20E 27.5O |
| 1 | Веспид-жалокрыл | `VespidStingwing1` | Heroes | P36 20E 20F / 1E 1F | 6 · 25E 25F |
| 2 | Кадровый Огненный Клинок | `CadreFireblade` | Infantry → CadreFireblade | P36 20F 20O 80I / 1F 1O | 6 · 25F 25O 80I |
| 2 | Эфирный | `Ethereal` | Heroes → Ethereal | P36 20E 20F 80I / 1E 1F | 6 · 25E 25F 80I |
| 3 | Дрон-строитель | `BuilderDrone` | Heroes → BuilderDrone, Infantry → BuilderDrone, Vehicles → BuilderDrone, строительство → BuilderDrone (уровень 4) | P36 20E 20O / 2O | 6/6/6/6 · 20E 30O |
| 3 | TY7 «Рыба-дьявол» | `Devilfish` | Vehicles → Devilfish | P42 30E 30O / 3O | 7 · 30E 45O |
| 3 | Наездники на крутоксах | `KrootoxRider` | Heroes → KrootoxRider | P42 30E 30F / 1.5E 1.5F | 7 · 37.5E 37.5F |
| 3 | Следопыты | `Pathfinder` | Infantry → Pathfinder | P42 30F 30O / 3F | 7 · 45F 30O |
| 4 | Командующий | `Commander` | AdvancedInfantry, AdvancedVehicles (уровень 5) | P42 30E 30O 120I / 1.5E 1.5O | 4/4 · 37.5E 37.5O 120I |
| 4 | Команда в БСК XV8 «Кризис» | `CrisisBattlesuit` | AdvancedInfantry | P42 30F 30O / 3F | 4 · 45F 30O |
| 4 | Налётчики на крутоксах | `KrootoxRampager` | Heroes → KrootoxRampager | P42 30E 30F / 1.5E 1.5F | 7 · 37.5E 37.5F |
| 4 | Команда в БСК XV25 Невидимка | `StealthBattlesuit` | Infantry → StealthBattlesuit | P42 30F 30O / 3F | 7 · 45F 30O |
| 5 | Команда в БСК XV95 Фантом | `GhostkeelBattlesuit` | AdvancedVehicles | P48 40E 40O / 2E 2O | 4 · 50E 50O |
| 5 | Корабль ПВО ТХ78 Небесный скат | `SkyRayGunship` | Vehicles → SkyRayGunship | P48 40E 40O / 4O | 8 · 40E 60O |
| 6 | Команда в БСК XV88 «Залп» | `BroadsideBattlesuit` | AdvancedInfantry → BroadsideBattlesuit | P48 40F 40O / 4F | 4 · 60F 40O |
| 6 | Боевой корабль TX7 Рыба-молот | `HammerheadGunship` | AdvancedVehicles → HammerheadGunship | P48 40E 40O / 4O | 4 · 40E 60O |
| 6 | Истребитель AX3 Акула-Бритва | `RazorsharkStrikeFighter` | AdvancedVehicles → RazorsharkStrikeFighter | P42 30E 30O / 3E | 4 · 45E 30O |
| 7 | БСК XV104 Быстрина | `RiptideBattlesuit` | AdvancedInfantry → RiptideBattlesuit | P54 60E 60O / 3E 3O | 5 · 75E 75O |
| 7 | Бомбардировщик АХ39 Солнечная акула | `SunSharkBomber` | AdvancedInfantry → SunSharkBomber | P48 40E 40O / 4E | 4 · 60E 40O |
| 8 | БСК XV107 Р'Варна | `RVarnaBattlesuit` | AdvancedVehicles → RVarnaBattlesuit | P60 80E 80O / 4E 4O | 5 · 100E 100O |
| 9 | Команда в АСК KV128 Нагон | `Stormsurge` | AdvancedInfantry → Stormsurge | P66 120E 120O / 6E 6O | 6 · 150E 150O |
| 10 | Тигровая акула | `TigerShark` | AdvancedVehicles → TigerShark | P72 160E 160O / 16E | 6 · 240E 160O |

</details>

<details>
<summary>Технические профили — характеристики, оружие и способности</summary>

| Юнит | Число × HP · броня · мораль · ход | Точность Б/Д · атаки Б · сила | Оружие · дальность (атаки × урон / пробитие) | Действия · T / перезарядка |
|---|---|---|---|---|
| воин Огня | 5×2 · 6 · 6 · 3 | 4/6 · 1 · 1 | PulseRifle·2 (2×2/1) | PhotonGrenade·уровень 1/10, EMPGrenade·уровень 1/10, BondingKnifeRitual·уровень 1/10, маркерный маяк/3, GunDrone·уровень 2/10, ShieldDrone·уровень 2/7, MarkerDrone·уровень 2/5 |
| FireWarriorBreacher | 5×2.5 · 6 · 6 · 3 | 4/6 · 1 · 1 | PulseBlaster·1 (2×2/3) | PhotonGrenade·уровень 1/10, EMPGrenade·уровень 1/10, BondingKnifeRitual·уровень 1/10, маркерный маяк/3, GunDrone·уровень 2/10, ShieldDrone·уровень 2/7, MarkerDrone·уровень 2/5 |
| KrootHound1 | 6×3 · 2 · 4 · 5 | 6/6 · 3 · 1 | CloseCombatWeapon | — |
| Piranha | 1×16 · 6 · 10 · 5 | 6/8 · 0 · – | FusionBlaster·2 (1×6/8), 2×TwinLinkedPulseCarbineVehicle·2 (2×2/1) | SeekerMissile·уровень 2/5, GunDrone·уровень 2/6, ShieldDrone·уровень 2/5, MarkerDrone·уровень 2/4, jink/3 |
| VespidStingwing1 | 4×4 · 5 · 4 · 4 | 6/6 · 1 · 1 | NeutronBlaster1·1 (2×2/4) | PhotonGrenade·уровень 1/10, EMPGrenade·уровень 1/10, jumpPack/3, маркерный маяк/3 |
| CadreFireblade | 1×14 · 6 · 10 · 3 | 8/12 · 2 · 1 | PulseRifleFireblade·2 (4×2/1) | PhotonGrenade·уровень 1/10, EMPGrenade·уровень 1/10, маркерный маяк/3, GunDrone·уровень 2/10, ShieldDrone·уровень 2/7, MarkerDrone·уровень 2/5, VolleyFire/3, BreakComposure, PreciseShot/3, DroneFlood/1 |
| Ethereal | 1×16 · 0 · 12 · 3 | 8/6 · 2 · 1 | HonourBlade | GunDrone·уровень 2/10, ShieldDrone·уровень 2/7, MarkerDrone·уровень 2/5, EtheralCommand/5–3, SummonMyGuard!/8–4, CalmOfTides/3, TheGreaterGood |
| BuilderDrone | 3×2 · 6 · 6 · 3 | 4/4 · 1 · 1 | — | foundCity, ClearTile/1, repair/1, constructTidewallGunrig·уровень 7/10 |
| Devilfish | 1×30 · 7 · 10 · 4 | 6/8 · 0 · – | BurstCannon·2 (4×3/3), 2×TwinLinkedPulseCarbineVehicle·2 (2×2/1) | SeekerMissile·уровень 2/5, GunDrone·уровень 2/6, ShieldDrone·уровень 2/5, MarkerDrone·уровень 2/4, jink/3 |
| KrootoxRider | 3×10 · 4 · 6 · 4 | 6/8 · 2 · 3 | KrootGun·2 (4×2/2), CloseCombatWeaponKrootox | SummonTheHounds/10 |
| Pathfinder | 4×3 · 4 · 6 · 3 | 4/6 · 1 · 1 | IonRifleStandard·2 (2×5/3) | cycleWeapon, PhotonGrenade·уровень 1/10, EMPGrenade·уровень 1/10, BondingKnifeRitual·уровень 1/10, маркерный маяк/3, ReconDrone·уровень 2/10, PulseAcceleratorDrone·уровень 2/6, GravInhibitorDrone·уровень 2/6, scout/3 |
| Commander | 1×24 · 8 · 12 · 3 | 8/10 · 3 · 2 | BurstCannon·2 (4×3/3), MissilePod·2 (2×4/2) | GunDrone·уровень 5/8, ShieldDrone·уровень 5/6, MarkerDrone·уровень 5/5, Montka/3, Kauyon/3, Rinyon/5–3, Ripyka |
| CrisisBattlesuit | 3×8 · 8 · 8 · 3 | 4/6 · 2 · 2 | Flamer·1 (1×1.5/1), MissilePod·2 (2×4/2) | BondingKnifeRitual·уровень 1/10, GunDrone·уровень 5/8, ShieldDrone·уровень 5/6, MarkerDrone·уровень 5/5 |
| KrootoxRampager | 3×10 · 4 · 6 · 4 | 8/6 · 2 · 2 | KrootPistolAndHuntingJavelin·1 (2×1.5/0), 2×CloseCombatWeaponKrootox | scout/3, RampagerCharge/4 |
| StealthBattlesuit | 3×3 · 8 · 8 · 3 | 6/8 · 1 · 1.5 | FusionBlaster·2 (1×6/8) | BondingKnifeRitual·уровень 1/10, маркерный маяк/3, GunDrone·уровень 2/8, ShieldDrone·уровень 2/6, MarkerDrone·уровень 2/5 |
| GhostkeelBattlesuit | 1×20 · 8 · 10 · 4 | 4/8 · 2 · 3 | CyclicIonRakerStandard·2 (8×4/0), TwinLinkedFusionBlaster·2 (1×6/8) | auraOfFear, cycleWeapon, BondingKnifeRitual·уровень 1/10, HolophotonCountermeasures/3, StealthDrone/6 |
| SkyRayGunship | 1×36 · 7 · 10 · 4 | 6/8 · 0 · – | TwinLinkedSmartMissileSystemTX78·3 (10×2/3) | SeekerMissile0/5, SeekerMissile1/5, GunDrone·уровень 5/6, ShieldDrone·уровень 5/5, MarkerDrone·уровень 5/4, jink/3 |
| BroadsideBattlesuit | 3×8 · 10 · 8 · 3 | 4/6 · 2 · 2 | TwinLinkedHeavyRailRifle·3 (1×6/8), TwinLinkedSmartMissileSystem·3 (4×2/1) | BondingKnifeRitual·уровень 1/10, SeekerMissile/5, GunDrone·уровень 5/8, ShieldDrone·уровень 5/6, MarkerDrone·уровень 5/5 |
| HammerheadGunship | 1×36 · 7 · 10 · 4 | 6/8 · 0 · – | RailgunWithSolidShot·3 (1×10/8), TwinLinkedBurstCannon·2 (4×3/3) | GunDrone·уровень 5/6, ShieldDrone·уровень 5/5, MarkerDrone·уровень 5/4, jink/3 |
| RazorsharkStrikeFighter | 1×24 · 6 · 6 · 6 | 6/6 · 0 · – | QuadIonTurretStandard·2 (4×4/2), BurstCannon·2 (4×3/3) | jink/3, cycleWeapon, SeekerMissile/5 |
| RiptideBattlesuit | 1×30 · 10 · 10 · 3 | 4/8 · 2 · 3 | IonAcceleratorStandard·3 (5×4/3), TwinLinkedPlasmaRifle·2 (1×8/6) | auraOfFear, cycleWeapon, BondingKnifeRitual·уровень 1/10, NovaShield·уровень 8/2, NovaBoost·уровень 8/2, NovaFire·уровень 8/2, ShieldedMissileDrone/6 |
| SunSharkBomber | 1×32 · 8 · 6 · 5 | 6/6 · 0 · – | TwinLinkedMissilePod·2 (2×4/2) | jink/3, SeekerMissile/5, heavyBombClusters/3, InterceptorDrone/5 |
| RVarnaBattlesuit | 1×48 · 10 · 10 · 3 | 4/8 · 3 · 3 | 2×PulseSubmunitionsCannon·3 (4×4/4) | auraOfFear, NovaShield·уровень 8/2, NovaBoost·уровень 8/2, NovaFire·уровень 8/2, NovaElectromagneticShockwave/2, ShieldedMissileDrone/6 |
| Stormsurge | 1×48 · 8 · 10 · 3 | 4/6 · 2 · 3 | PulseDriverCannon·3 (1×12/6), TwinLinkedSmartMissileSystem·3 (4×2/1), ClusterRocketSystem·3 (14×2/1), TwinLinkedAirburstingFragmentationProjector·2 (1×1.5/1) | auraOfFear, DestroyerMissile/5, stomp/1 |
| TigerShark | 1×72 · 8 · 10 · 5 | 6/8 · 0 · – | TwinLinkedIonCannonStandard·3 (3×4/4), TwinLinkedMissilePod·2 (2×4/2), 2×BurstCannon·2 (4×3/3) | auraOfFear, supersonic/3, cycleWeapon, SeekerMissile0/5, SeekerMissile1/5 |

</details>

<details>
<summary>Технический справочник — черты и маркеры</summary>

| Юнит | Черты без requiredUpgrade в списке traits |
|---|---|
| воин Огня | NanitesInRange |
| FireWarriorBreacher | FieldAmplifierRelay, NanitesInRange |
| KrootHound1 | Infiltrate, NanitesInRange, MoveThroughCover, ForestStalker, RuinStalker |
| Piranha | OpenTopped, машина на антигравитационной подушке, техника, SupportSystems (0) |
| VespidStingwing1 | Bulky, HitAndRun, NanitesInRange, MoveThroughCover, ForestStalker, RuinStalker |
| CadreFireblade | Hero, NanitesInRange |
| Ethereal | Hero, Stubborn, NanitesInRange |
| BuilderDrone | реактивный ранец |
| Devilfish | машина на антигравитационной подушке, Tank, техника, Transport, SupportSystems (0) |
| KrootoxRider | Bulky, ForestStalker, RuinStalker, Infiltrate, NanitesInRange, MoveThroughCover |
| Pathfinder | NanitesInRange |
| Commander | Hero, реактивный ранец, неутомимость, SupportSystems (1), VeryBulky |
| CrisisBattlesuit | реактивный ранец, SupportSystems (0), неутомимость, VeryBulky |
| KrootoxRampager | Bulky, ForestStalker, RuinStalker, Infiltrate, MoveThroughCover |
| StealthBattlesuit | Bulky, реактивный ранец, SupportSystems (0), Infiltrate, Shrouded, Stealth, неутомимость |
| GhostkeelBattlesuit | GhostkeelElectrowarfareSuite, реактивный ранец, техника, Walker, MoveThroughCover, неутомимость, Stealth, SupportSystems (1) |
| SkyRayGunship | машина на антигравитационной подушке, Tank, техника, SupportSystems (1) |
| BroadsideBattlesuit | SupportSystems (0), VeryBulky |
| HammerheadGunship | машина на антигравитационной подушке, Tank, техника, SupportSystems (1) |
| RazorsharkStrikeFighter | летательный аппарат, техника, SupportSystems (1) |
| RiptideBattlesuit | реактивный ранец, техника, Walker, MoveThroughCover, неутомимость, RiptideShieldGenerator, SupportSystems (1) |
| SunSharkBomber | летательный аппарат, техника, сеть маркерных маяков, SupportSystems (1) |
| RVarnaBattlesuit | IntegratedShieldGenerator, техника, Walker, MoveThroughCover, неутомимость, ArmourHunter, SupportSystems (1) |
| Stormsurge | Fearless, FeelNoPain, Gargantuan, техника, Walker, MoveThroughCover, неутомимость, Smash, StabilisingAnchors, Strikedown, SupportSystems (2) |
| TigerShark | летательный аппарат, StrafingRun, SuperHeavy, техника, сеть маркерных маяков, SupportSystems (1) |

</details>

## Тираниды

**На старте** — 1 × Малантроп (Синапс), 3 × Термаганты.

Оставляйте мелких существ в зоне синапса. До разделения армии подготовьте второго носителя синапса. Ведите карнифекса за первой волной, чтобы к моменту атаки у него осталось хотя бы полздоровья.

**Вопрос для теста.** Сколько действий теряет рой после гибели ближайшего носителя синапса?

| Уровень | Отряд | Как использовать | Где нанять | Цена |
|---|---|---|---|---|
| 0 | **Гормагаунты** | Атакуйте стрелков в ближнем бою, оставаясь в зоне синапса | Логово хищников | 20 биом. |
| 0 | **Термаганты** | Прикрывайте носителя синапса | Нексус выводка | 20 биом. |
| 1 | **Гаргульи** | Быстро занимайте обходной путь | Гнездо охотников | 20 биом. |
| 1 | **Тиранид-прайм (Синапс)** | Прикройте второе направление, чтобы отделившийся рой оставался под контролем | Логово хищников | 80 влияния, 40 биом. |
| 2 | **Малантроп (Синапс)** | Совмещайте расширение с поддержкой роя | Аэдантропум | 40 биом. |
| 2 | **Тираноцит** | Доставляйте подкрепления через препятствия | Гнездо охотников | 40 биом. |
| 2 | **Воины-тираниды (Синапс)** | Следуйте за первой волной. Не оставляйте мелких существ без синапса | Логово хищников<br>Нексус выводка | 50 биом. |
| 3 | **Генокрады** | Обойдите защиту к уязвимой цели | Гнездо охотников | 40 биом. |
| 3 | **Стражи Улья** | Обстреливайте технику из-за заслона | Нексус выводка | 60 биом. |
| 3 | **Равенеры** | Прорвитесь к тылу | Логово хищников | 60 биом. |
| 3 | **Веномтропы** | Защищайте плотную группу от стрельбы | Аэдантропум | 60 биом. |
| 4 | **Биовор** | Перекрывайте проход споровыми минами | Малецепториум | 60 биом. |
| 4 | **Ликторы** | Изолируйте цель на фланге | Гнездо охотников | 60 биом. |
| 4 | **Тервигон (Синапс)** | Создавайте термагантов взамен погибших и закрывайте ими подход к крупным существам | Нексус выводка | 160 влияния, 80 биом. |
| 4 | **Зоантропы (Синапс)** | Сочетайте синапс с пси-ударом | Аэдантропум | 80 биом. |
| 5 | **Карнифекс** | Наступайте, пока осталось не меньше половины здоровья. Ниже этого порога падает точность | Яма созревания Бегемота | 80 биом. |
| 6 | **Гаруспик** | Атакуйте раненую пехоту в ближнем бою | Малецепториум | 80 биом. |
| 7 | **Экзокрин** | Стреляйте по тяжёлой пехоте с двух клеток из-за спин мелких существ | Яма созревания Бегемота | 120 биом. |
| 7 | **Карга** | Охотьтесь на воздушные цели | Яма созревания Бегемота | 120 биом. |
| 7 | **Тиран Улья (Синапс)** | Ведите монстров в зоне синапса | Малецепториум<br>Яма созревания Бегемота | 240 влияния, 120 биом. |
| 7 | **Малецептор (Синапс)** | Сопровождайте прорыв пси-атаками | Малецепториум | 120 биом. |
| 8 | **Гарпия** | Разбрасывайте мины над подходом | Яма созревания Бегемота | 80 биом. |
| 8 | **Тригон** | Создайте новый маршрут через туннель | Яма созревания Бегемота<br>Биокузня Левиафана (ур. 9) | 160 биом. |
| 8 | **Тиранофекс** | Сосредоточьте огонь на одной тяжёлой машине с максимально доступной дальности | Малецепториум<br>Биокузня Левиафана (ур. 9) | 160 биом. |
| 9 | **Эмиссар Норн (Синапс)** | Удерживайте захваченную точку и обеспечьте синапс для подкреплений | Биокузня Левиафана | 200 биом. |
| 10 | **Серпоносный Иеродул** | Прорывайте фронт рядом с источником синапса | Биокузня Левиафана | 240 биом. |

[К списку фракций](#1-карта-решений) · [Противостояния](#противостояния)

<details>
<summary>Тактика, экономика и расчёты по файлам игры</summary>

**Экономика.** Штаб даёт 9B и 9I. Из начальных 100B можно потратить 50B на Infantry или Vehicles и оставить 50B для заказа Warrior после исследования. Обе очереди доступны без технологии. Возведение сразу обеих съест весь исходный запас. Стартовый Malanthrope совмещает ConsumeTile, основание города и синапс. Сравните немедленный доход с потерей полезной клетки и временем без прикрытия.

На уровень 3 CityPopulationLimit даёт штабу +2 к лимиту, а через Cities/Tyranids включает CityLoyalty с loyaltyPerCity add 3. В изоляции базовые −6 становятся −3. Housing требует другой технологии CityPopulationLimit1 на уровень 6. До неё следите за занятостью, особенно при постройке AdvancedInfantry и AdvancedVehicles. Каждое требует двух работников и 3I за ход.

**Синапс.** Malanthrope распространяет SynapseLink на клетки радиуса 1. Для союзных Tyranids ограничение moraleMax равно 0. У Termagant вне связи и без InstinctiveBehaviourOverride черта InstinctiveBehaviour ограничивает восстановление морали нулём и отнимает 1 морали за ход. Принудительного выбора цели в этой черте нет. Override даёт три хода для отдельного манёвра. Второй источник синапса — Prime уровень 1 за 80I или Warrior уровень 2 за 50B. SporeCloud у Malanthrope имеет enabled 0. Для прикрытия от стрельбы смотрите Venomthrope с аурой +0,17.

**Выбор адаптаций.** У Carnifex и Tyrannofex ранг 2 даёт три слота. BioAdaptationLimit уровень 8 добавляет один. Проверяйте три варианта при одинаковой сумме слотов.

- Для контакта AdrenalGlands (+1 движения), CorrosiveStrikes (Corrosion при атаке, дополнительно Lacerations в ближнем бою, обе на два хода) и AcidicCarapace (0,15 защиты вблизи и 0,20 возврата). ToxinSacs усиливает урон и атаки вблизи, FleshHooks меняет расход движения и число атак.
- Для стрелка SwollenBioChambers уровень 7 занимает два слота и добавляет 1 дальности. HunterWormHive за один даёт по +15% дальнего урона и атак. EnhancedSenses даёт +1 обзора и точности. У Tyrannofex переход с двух клеток на три может дать лишний залп до контакта.
- Для выживания Regeneration восстанавливает 2 HP за один слот, GreaterRegeneration — 5 HP и +20% к максимуму за два. VampiricSymbiote за два даёт 0,5 вампиризма и +2 точности вблизи. SporeburstCarapace проверяйте на группе, BroodleechHive оценивайте с потерей 25% максимальных HP.

Сюжетный Doom выдаётся в startRewards задания Tyranids/Story5 после Story4. Его выживание и посещение клетки входят в цели задания. В обычный заказ армии он не входит.

**Пик и ответ.** На уровень 4 Tervigon из Vehicles требует 160I и 80B. Для плотной обороны сравните восстановление заслона с минами Biovore. На уровень 5 Carnifex стоит 80B, P48, 4B в ход. Два таких монстра и один Tyrannofex обходятся в 160B и 8B за ход. Сравнение возможно только после открытия обоих путей. У Trygon и Tyrannofex позиция 8, но в requiredUpgrades перечислены раннее профильное здание и LateGameUnits уровень 9. Проверьте доступ отдельно с каждым требованием. Туннели через DeployBroodHive и Trygon сокращают путь ударной группы, но на выходе нужен свой синапс.

У Tunnel 24 HP и StranglethornCannon дальности 2. Защитите выход до переброски. Мина SporeMine с 1 HP и Suicider полезна, если вынуждает врага изменить маршрут или потратить атаку. Сравнивайте этот выигрыш с альтернативным действием Biovore или Harpy.

### Город и производство

**Старт** — 1 × Malanthrope, 3 × Termagant. Ресурсы — 25I 100B. Базовые бонусы штаба — 9I 9B 6 исслед. 17 лояльн. 6 лимита.

| Здание | T | Цена | Содержание | Работники / слоты | Базовый выход |
|---|---|---|---|---|---|
| биомасса | 0 | P24 30B | 1I | 1 / 1 | 6B |
| исследование | 0 | P24 30B | 1I | 1 / 1 | 6 исслед. |
| влияние | 0 | P24 30B | 1B | 1 / 1 | 6I |
| лояльность | 0 | P30 40B | 2I | 1 / 1 | 6 лояльн. |
| Infantry | 0 | P36 50B | 2I | 1 / 1 | P6 2I 2B |
| Vehicles | 0 | P36 50B | 2I | 1 / 1 | P6 2I 2B |
| Heroes | 1 | P36 50B | 2I | 1 / 1 | P6 2I 2B |
| Thropes | 2 | P36 50B | 2I | 1 / 1 | P6 2I 2 исслед. |
| AdvancedInfantry | 4 | P48 80B | 3I | 2 / 2 | P12 2I 4B 2 исслед. |
| строительство | 4 | P48 80B | 3I | 1 / 1 | P6 3I 3B |
| AdvancedVehicles | 5 | P48 80B | 3I | 2 / 2 | P12 2I 4B 2 исслед. |
| Housing (CityPopulationLimit1) | 6 | P30 40B | 2I | 0 / 1 | 6 лимита |
| LateGameUnits | 9 | P60 120B | 3I | 3 / 3 | P18 4I 8B |

Без обычной позиции исследования в этой цепочке — Aircraft.

### Два варианта развития

| Порог | Очереди и такты | Стройка · работники/слоты | Войска / за ход | Остаток за ход | Такты группы |
|---|---|---|---|---|---|
| уровень 2 | Infantry → Hormagaunt (4), Warrior (7)<br>Vehicles → Termagant (4) | P72 100B · 2/2 | P87 90B / 4.5B | +9I +6.5B | 11 |
| уровень 5 | Vehicles → HiveGuard (7)<br>Thropes → Venomthrope (7)<br>AdvancedVehicles → Carnifex (4) | P120 180B · 4/4 | P132 200B / 10B | +8I +3B | 7 |

**Порядок вложений.** Для защиты сначала Infantry, чтобы добавить Hormagaunt к трём Termagant. Для развития первыми поставьте биомасса и Vehicles. Один Warrior доступен в обеих очередях, поэтому в первую очередь займите ту, которая раньше освободится. У второй группы +3B в ход. Без накоплений даже замена одного Termagant за 20B займёт 7 ходов ожидания сырья, с одной биомасса — 3.

#### Выбор цели

| Профиль · дальность | П2 | П6 | П8 | П10 | Т6 | М10 | У10, % | П8/P42 |
|---|---|---|---|---|---|---|---|---|
| Hormagaunt · Б | 8,3 | 5,0 | 3,3 | 1,7 | 5,0 | 1,7 | 1,7 | 5,8 |
| Termagant · 2 | 6,2 | 3,8 | 2,5 | 1,2 | 3,8 | 1,2 | 1,3 | 4,4 |
| Warrior · 2 | 5,6 | 3,4 | 2,2 | 1,1 | 3,4 | 1,1 | 1,2 | 2,4 |
| HiveGuard · 2 | 4,0 | 6,0 | 8,0 | 6,0 | 10,0 | 6,0 | 6,2 | 8,0 |
| Exocrine · 2 | 6,0 | 9,0 | 10,0 | 8,0 | 12,0 | 8,0 | 8,3 | 7,8 |
| Tyrannofex · 2 | 4,0 | 6,0 | 8,0 | 13,3 | 20,0 | 13,3 | 13,9 | 5,6 |

**Конкуренция и баланс.** У Warrior меньше прямого результата по П8, чем у Termagant, при цене в 2,5 раза выше. Его вклад измеряйте сохранёнными действиями роя. К уровень 7 две группы HiveGuard за 120B дают 16 по П8 против 10 у Exocrine за те же 120B, но требуют двух клеток и P84 против P54. После открытия Tyrannofex его основной профиль выигрывает по М10. Сравните фокус до порога монстр с потерей одной из двух моделей HiveGuard.

[Расчёт и ограничения](#семь-контрольных-целей) · [Карта решений](#1-карта-решений)

</details>

<details>
<summary>Справочник для сверки с XML — названия, исследования, сроки и содержание</summary>

| Уровень | Название в игре | Код отряда | Здание → исследование | Цена / содержание | Такты · расходы за пять ходов |
|---|---|---|---|---|---|
| 0 | Гормагаунты | `Hormagaunt` | Infantry | P24 20B / 1B | 4 · 25B |
| 0 | Термаганты | `Termagant` | Vehicles | P24 20B / 1B | 4 · 25B |
| 1 | Гаргульи | `Gargoyle` | Heroes | P30 20B / 1B | 5 · 25B |
| 1 | Тиранид-прайм (Синапс) | `TyranidPrime` | Infantry → TyranidPrime | P36 80I 40B / 2B | 6 · 80I 50B |
| 2 | Малантроп (Синапс) | `Malanthrope` | Thropes | P36 40B / 2B | 6 · 50B |
| 2 | Тираноцит | `Tyrannocyte` | Heroes → Tyrannocyte | P36 40B / 2B | 6 · 50B |
| 2 | Воины-тираниды (Синапс) | `Warrior` | Infantry → Warrior, Vehicles → Warrior | P39 50B / 2.5B | 7/7 · 62.5B |
| 3 | Генокрады | `Genestealer` | Heroes → Genestealer | P36 40B / 2B | 6 · 50B |
| 3 | Стражи Улья | `HiveGuard` | Vehicles → HiveGuard | P42 60B / 3B | 7 · 75B |
| 3 | Равенеры | `Ravener` | Infantry → Ravener | P42 60B / 3B | 7 · 75B |
| 3 | Веномтропы | `Venomthrope` | Thropes → Venomthrope | P42 60B / 3B | 7 · 75B |
| 4 | Биовор | `Biovore` | AdvancedInfantry | P42 60B / 3B | 4 · 75B |
| 4 | Ликторы | `Lictor` | Heroes → Lictor | P42 60B / 3B | 7 · 75B |
| 4 | Тервигон (Синапс) | `Tervigon` | Vehicles → Tervigon | P48 160I 80B / 4B | 8 · 160I 100B |
| 4 | Зоантропы (Синапс) | `Zoanthrope` | Thropes → Zoanthrope | P48 80B / 4B | 8 · 100B |
| 5 | Карнифекс | `Carnifex` | AdvancedVehicles | P48 80B / 4B | 4 · 100B |
| 6 | Гаруспик | `Haruspex` | AdvancedInfantry → Haruspex | P48 80B / 4B | 4 · 100B |
| 7 | Экзокрин | `Exocrine` | AdvancedVehicles → Exocrine | P54 120B / 5B | 5 · 145B |
| 7 | Карга | `HiveCrone` | AdvancedVehicles → HiveCrone | P54 120B / 6B | 5 · 150B |
| 7 | Тиран Улья (Синапс) | `HiveTyrant` | AdvancedInfantry → HiveTyrant, AdvancedVehicles → HiveTyrant | P54 240I 120B / 3I 3B | 5/5 · 255I 135B |
| 7 | Малецептор (Синапс) | `Maleceptor` | AdvancedInfantry → Maleceptor | P54 120B / 6B | 5 · 150B |
| 8 | Гарпия | `Harpy` | AdvancedVehicles → Harpy | P48 80B / 4B | 4 · 100B |
| 8 | Тригон | `Trygon` | AdvancedVehicles → Trygon, LateGameUnits → Trygon (уровень 9) | P60 160B / 8B | 5/4 · 200B |
| 8 | Тиранофекс | `Tyrannofex` | AdvancedInfantry → Tyrannofex, LateGameUnits → Tyrannofex (уровень 9) | P60 160B / 8B | 5/4 · 200B |
| 9 | Эмиссар Норн (Синапс) | `NornEmissary` | LateGameUnits | P66 200B / 10B | 4 · 250B |
| 10 | Серпоносный Иеродул | `ScythedHierodule` | LateGameUnits → ScythedHierodule | P66 240B / 12B | 4 · 300B |

</details>

<details>
<summary>Технические профили — характеристики, оружие и способности</summary>

| Юнит | Число × HP · броня · мораль · ход | Точность Б/Д · атаки Б · сила | Оружие · дальность (атаки × урон / пробитие) | Действия · T / перезарядка |
|---|---|---|---|---|
| Hormagaunt | 10×2 · 2 · 4 · 3 | 6/6 · 2 · 1 | ScythingTalons | InstinctiveBehaviourOverride/3, SubterraneanAssault |
| Termagant | 10×2 · 2 · 4 · 3 | 6/6 · 1 · 1 | Fleshborer·2 (1×1.5/0) | InstinctiveBehaviourOverride/3, SubterraneanAssault |
| Gargoyle | 8×2 · 2 · 4 · 4 | 6/6 · 1 · 1 | BlindingVenom, Fleshborer·2 (1×1.5/0) | InstinctiveBehaviourOverride/3, SubterraneanAssault |
| TyranidPrime | 1×24 · 8 · 12 · 3 | 6/6 · 6 · 2 | DeathspitterPrime·2 (6×2/2), Boneswords | SynapseCreature, ShadowInTheWarp, SubterraneanAssault, ScourgeOfTheBrood/3, AdaptiveBiology, AlphaWarrior, ExploitWeaknesses/3 |
| Malanthrope | 1×16 · 4 · 12 · 3 | 6/6 · 2 · 2 | CloseCombatWeapon | foundCity, ClearTile/1, ConsumeTile, ToxicMiasma/5, GraspingTail/3, SynapseCreature, ShadowInTheWarp, SubterraneanAssault |
| Tyrannocyte | 1×24 · 6 · 6 · 3 | 4/4 · 3 · 2 | 5×BarbedStrangler·2 (1×1.5/1) | auraOfFear, hammerOfWrath·T10/3, SubterraneanAssault |
| Warrior | 3×8 · 6 · 12 · 3 | 6/6 · 3 · 1.5 | Devourer·2 (3×1.5/0), ScythingTalons | SynapseCreature, ShadowInTheWarp, SubterraneanAssault |
| Genestealer | 6×3 · 4 · 10 · 3 | 6/6 · 2 · 1.5 | RendingClaws | SubterraneanAssault |
| HiveGuard | 2×12 · 6 · 4 · 3 | 8/6 · 2 · 2 | ImpalerCannon·2 (2×6/4) | InstinctiveBehaviourOverride/3, SubterraneanAssault |
| Ravener | 3×9 · 4 · 4 · 4 | 6/6 · 2 · 1.5 | Deathspitter·2 (3×2/3), RendingClaws, ScythingTalons | InstinctiveBehaviourOverride/3, SubterraneanAssault |
| Venomthrope | 3×8 · 4 · 4 · 3 | 6/6 · 5 · 1 | LashWhips | ToxicMiasma/3, SporeCloud, InstinctiveBehaviourOverride/3, SubterraneanAssault |
| Biovore | 3×7 · 6 · 4 · 3 | 6/6 · 2 · 1.5 | SporeMineLauncher·3 (1×1.5/3) | SporeMine/2, InstinctiveBehaviourOverride/3, SubterraneanAssault |
| Lictor | 2×12 · 4 · 12 · 3 | 6/6 · 2.5 · 3 | ScythingTalons, RendingClaws | auraOfFear, scout/3, HuntersFromHyperspace/99, InstinctiveBehaviourOverride/3, SubterraneanAssault |
| Tervigon | 1×40 · 8 · 12 · 3 | 6/6 · 4 · 2 | CrushingClaws, DesiccatorLarvae·1 (1×0.5/0), 2×StingerSalvo·2 (4×2/2) | SynapseCreature, ShadowInTheWarp, auraOfFear, SubterraneanAssault, LivingIncubator/5–3, BroodmothersGuard/2, BroodProgenitor, MassIncubation/5 |
| Zoanthrope | 2×9 · 4 · 12 · 3 | 6/8 · 1 · 1.5 | CloseCombatWeapon | SynapseCreature, ShadowInTheWarp, SubterraneanAssault, WarpBlastBurst/2, WarpBlastLance/2, Paroxysm/2 |
| Carnifex | 1×40 · 6 · 6 · 3 | 6/6 · 2.5 · 8 | ScythingTalons, StranglethornCannon·2 (1.5×3/0) | auraOfFear, LivingBatteringRam/3, BioPlasma·уровень 9/1, InstinctiveBehaviourOverride/3, SubterraneanAssault |
| Haruspex | 1×28 · 8 · 6 · 3 | 6/6 · 3 · 3 | CrushingClaws, GraspingTongue·1 (1×3/6), ThresherScythe | auraOfFear, hammerOfWrath·T10/3, RapaciousHunger/3, InstinctiveBehaviourOverride/3, SubterraneanAssault |
| Exocrine | 1×35 · 6 · 6 · 3 | 6/6 · 2 · 3 | BioPlasmicCannon·2 (6×4/6), ScythingTalons, ThresherScythe | auraOfFear, hammerOfWrath·T10/3, InstinctiveBehaviourOverride/3, SubterraneanAssault |
| HiveCrone | 1×36 · 8 · 12 · 6 | 6/6 · 2 · 3 | DroolCannon·1 (1×3/2), ScythingTalons | auraOfFear, jink/3, hammerOfWrath·T10/3, InstinctiveBehaviourOverride/3, Tentaclids/3 |
| HiveTyrant | 1×30 · 8 · 12 · 4 | 6/6 · 3 · 3 | DesiccatorLarvae·1 (1×0.5/0), HeavyVenomCannon·2 (2×8/5), PrehensilePincer, RendingClaws | SynapseCreature, ShadowInTheWarp, IndescribableHorror, auraOfFear, jink/3, SubterraneanAssault, OverlordsFury/4, PsychicScream/5–3, Onslaught/6–4, HiveCommander/10 |
| Maleceptor | 1×36 · 6 · 12 · 3 | 6/6 · 2 · 3 | ScythingTalons | SynapseCreature, auraOfFear, ShadowInTheWarp, hammerOfWrath·T10/3, PsychicOverload/1, DiffusionField, SubterraneanAssault |
| Harpy | 1×36 · 8 · 10 · 5 | 6/6 · 2 · 2 | TwinLinkedHeavyVenomCannon·2 (1×8/2), ScythingTalons | auraOfFear, jink/3, hammerOfWrath·T10/3, InstinctiveBehaviourOverride/3, SporeMineCysts/3, SporeMine/3 |
| Trygon | 1×42 · 8 · 8 · 3 | 6/6 · 3 · 3 | BioElectricPulse·1 (6×2/1), 4×ScythingTalons | auraOfFear, hammerOfWrath·T10/3, ConstructTunnel/5, InstinctiveBehaviourOverride/3, SubterraneanAssault, BioPlasma·уровень 9/1 |
| Tyrannofex | 1×42 · 10 · 8 · 3 | 6/6 · 2 · 3 | RuptureCannon·2 (4×10/6), StingerSalvo·2 (4×2/2) | auraOfFear, hammerOfWrath·T10/3, InstinctiveBehaviourOverride/3, SubterraneanAssault |
| NornEmissary | 1×56 · 8 · 12 · 3 | 6/6 · 4 · 3 | ScythingTalons, RendingClaws | SynapseCreature, auraOfFear, ShadowInTheWarp, PsychicTendrilNeuroblast/2, PsychicTendrilNeurolance/2, SingularPurpose/10, SubterraneanAssault, hammerOfWrath·T10/3 |
| ScythedHierodule | 1×100 · 8 · 12 · 3 | 6/6 · 2 · 10 | 2×ScythingTalons, BioAcidSpray·1 (1×3/4) | auraOfFear, Agile/3, stomp/1, hammerOfWrath·T10/3, InstinctiveBehaviourOverride/3, SubterraneanAssault |

</details>

<details>
<summary>Технический справочник — черты и маркеры</summary>

| Юнит | Черты без requiredUpgrade в списке traits |
|---|---|
| Hormagaunt | BoundingLeap, Fleet, InstinctiveBehaviour, MoveThroughCover, ExplodedSporeburstCarapace, BioAdaptations (0) |
| Termagant | BioAdaptations (0), InstinctiveBehaviour, ExplodedSporeburstCarapace, MoveThroughCover |
| Gargoyle | Bulky, машина на антигравитационной подушке, InstinctiveBehaviour, ExplodedSporeburstCarapace, BioAdaptations (0) |
| TyranidPrime | Hero, VeryBulky, ExplodedSporeburstCarapace, BioAdaptations (1) |
| Malanthrope | Poisoned (4), MoveThroughCover, PreyAdaptation, VeryBulky, ExplodedSporeburstCarapace, BioAdaptations (0) |
| Tyrannocyte | Fearless, InstinctiveFire, монстр, MoveThroughCover, неутомимость, Transport, ExplodedSporeburstCarapace, BioAdaptations (0) |
| Warrior | VeryBulky, ExplodedSporeburstCarapace, BioAdaptations (1) |
| Genestealer | BioAdaptations (0), Fleet, Infiltrate, MoveThroughCover |
| HiveGuard | InstinctiveBehaviour, VeryBulky, ExplodedSporeburstCarapace, BioAdaptations (1) |
| Ravener | InstinctiveBehaviour, MoveThroughCover, VeryBulky, ExplodedSporeburstCarapace, BioAdaptations (1) |
| Venomthrope | InstinctiveBehaviour, Poisoned (4), MoveThroughCover, VeryBulky, ExplodedSporeburstCarapace, BioAdaptations (1) |
| Biovore | InstinctiveBehaviour, VeryBulky, ExplodedSporeburstCarapace, BioAdaptations (1) |
| Lictor | HitAndRun, Infiltrate, MoveThroughCover, Stealth, VeryBulky, ExplodedSporeburstCarapace, BioAdaptations (1) |
| Tervigon | MoveThroughCover, Hero, монстр, неутомимость, Smash, SynapticBacklash, ExplodedSporeburstCarapace, BioAdaptations (2) |
| Zoanthrope | Psyker, MoveThroughCover, VeryBulky, WarpField, ExplodedSporeburstCarapace, BioAdaptations (1) |
| Carnifex | Fearless, InstinctiveBehaviour, монстр, MoveThroughCover, неутомимость, Smash, ExplodedSporeburstCarapace, BioAdaptations (2) |
| Haruspex | Fearless, InstinctiveBehaviour, монстр, MoveThroughCover, неутомимость, Smash, Strikedown, ExplodedSporeburstCarapace, BioAdaptationVampiricSymbiote, BioAdaptations (2) |
| Exocrine | Fearless, InstinctiveBehaviour, монстр, MoveThroughCover, неутомимость, Smash, SymbioticTargeting, ExplodedSporeburstCarapace, BioAdaptations (2) |
| HiveCrone | Fearless, летательный аппарат, InstinctiveBehaviour, монстр, RakingStrike, неутомимость, Smash, ExplodedSporeburstCarapace, BioAdaptations (2) |
| HiveTyrant | летательный аппарат, Hero, монстр, Psyker, неутомимость, Smash, ExplodedSporeburstCarapace, BioAdaptations (2) |
| Maleceptor | Psyker, Fearless, MoveThroughCover, монстр, Smash, PsychicBarrier, ExplodedSporeburstCarapace, BioAdaptations (2) |
| Harpy | ExplodedSporeburstCarapace, BioAdaptations (2), Fearless, летательный аппарат, InstinctiveBehaviour, монстр, неутомимость, Smash |
| Trygon | Fearless, Fleet, InstinctiveBehaviour, монстр, MoveThroughCover, неутомимость, Smash, ExplodedSporeburstCarapace, BioAdaptations (2) |
| Tyrannofex | Fearless, InstinctiveBehaviour, монстр, MoveThroughCover, неутомимость, Smash, ExplodedSporeburstCarapace, BioAdaptations (2) |
| NornEmissary | Fearless, MoveThroughCover, Smash, Psyker, UnnaturalResilience, монстр, ExplodedSporeburstCarapace, BioAdaptations (2) |
| ScythedHierodule | InstinctiveBehaviour, Fearless, Gargantuan, монстр, MoveThroughCover, Smash, Strikedown, ExplodedSporeburstCarapace, BioAdaptations (2) |

</details>

## Демоны Хаоса

**На старте** — 1 × Культисты Хаоса, 1 × Космодесантники Хаоса, 1 × Бе'лакор.

Проверьте доход энергии до открытия второй очереди. Если противник рядом, гончие плоти могут обойти его пехоту и атаковать стрелков. Если можно удерживать дистанцию, поставьте розовых ужасов за первой линией.

**Вопрос для теста.** Как меняется расход энергии после найма второго героя и после его гибели?

| Уровень | Отряд | Как использовать | Где нанять | Цена |
|---|---|---|---|---|
| 0 | **Культисты Хаоса** | Сохраните культистов для основания города или поставьте укрепление у прохода | Культ Хаоса<br>Поляна Скорби (ур. 3) | 10 эн., 10 пищи |
| 0 | **Космодесантники Хаоса** | Держите центр до выбора метки | Культ Хаоса | 20 пищи, 20 руды |
| 1 | **Бе'лакор** | Ведите стартовую армию в бой. Заранее обеспечьте герою четыре единицы энергии в ход | Покои Владыки | без ресурсов |
| 1 | **Лорд Хаоса** | Ведите смертных в ближний бой | Покои Владыки | 30 пищи, 30 руды, 120 влияния |
| 1 | **Носорог Хаоса** | Подвезите пехоту к точке | Адский конструктор | 40 руды |
| 2 | **Кровавый вестник** | Атакуйте неповреждённый отряд рядом с герольдом Кхорна | Арсенал | 20 эн., 20 руды |
| 2 | **Синий ужас** | Поставьте перед более дорогими стрелками, чтобы задержать наступление | Палаты Магуса | 20 эн. |
| 2 | **Демонесса** | Обойдите линию к уязвимой пехоте | Хранилище душ | 20 эн., 20 влияния |
| 2 | **Темные последователи** | Поддерживайте группу смертных | Культ Хаоса | 20 эн., 20 пищи |
| 2 | **Возвышенный чумной зомби** | Удерживайте второстепенный проход | Чумная чаща | 15 эн., 15 пищи |
| 2 | **Гончие плоти** | Перехватывайте отступающих | Арсенал | 15 эн., 15 руды |
| 2 | **Розовый ужас** | Стреляйте с двух клеток. После разделения используйте синих ужасов для прикрытия | Палаты Магуса | 40 эн. |
| 2 | **Чумоноситель** | Займите проход и оставьте рядом отряд, который сможет вас лечить | Чумная чаща | 20 эн., 20 пищи |
| 2 | **Варп-кузнец** | Ремонтируйте машины за передовой | Покои Владыки | 30 эн., 30 руды, 120 влияния |
| 3 | **Повелитель крови** | Поддерживайте первый штурм Кхорна | Арсенал | 30 эн., 30 руды, 120 влияния |
| 3 | **Вестник перемен** | Сопровождайте стрелков Тзинча | Палаты Магуса | 60 эн., 120 влияния |
| 3 | **Разорители** | Ведите огонь с трёх клеток до появления артиллерии | Культ Хаоса | 30 пищи, 30 руды |
| 3 | **Адская пленительница** | Усиливайте отряды Слаанеш при обходе противника | Хранилище душ | 30 эн., 150 влияния |
| 3 | **Магистр Одержимости** | Поддерживайте демоническую группу | Покои Владыки | 30 эн., 30 пищи, 120 влияния |
| 3 | **Искатель** | Преследуйте раненую цель | Хранилище душ | 30 эн., 30 влияния |
| 3 | **Сопливый желчедуд** | Лечите чумоносителей, пока они удерживают проход | Чумная чаща | 30 эн., 30 пищи, 120 влияния |
| 4 | **Кровавый крушитель** | Прорвите первую линию и освободите путь кровавым вестникам | Арсенал | 30 эн., 30 руды |
| 4 | **Черепная пушка Кхорна** | Обстреливайте с четырёх клеток за заслоном | Адский конструктор + Кхорн | 60 руды |
| 4 | **Черепная пушка Нургла** | Обстреливайте с четырёх клеток скопления пехоты в укрытии | Адский конструктор + Нургл | 20 пищи, 40 руды |
| 4 | **Черепная пушка Слаанеш** | Поддерживайте ближний бой с двух клеток | Адский конструктор + Слаанеш | 40 руды, 20 влияния |
| 4 | **Черепная пушка Тзинча** | Стреляйте с трёх клеток. Сравните точность против наземной цели и самолёта | Адский конструктор + Тзинч | 20 эн., 40 руды |
| 5 | **Пламетчик** | Выжигайте сблизившуюся пехоту | Палаты Магуса | 80 эн. |
| 5 | **Бойцовый дьявол** | Прорвитесь к тяжёлым машинам | Адский конструктор | 80 руды |
| 5 | **Чумной трутень** | Удерживайте удалённый фланг | Чумная чаща | 40 эн., 40 пищи |
| 5 | **Крикун** | Обойдите заслон к одиночной цели | Палаты Магуса | 80 эн. |
| 5 | **Боевой пес-сталкер** | Чередуйте огонь и ближний бой | Адский конструктор | 80 руды |
| 6 | **Зверь Нургла** | Задержите сильный отряд на передовой | Чумная чаща | 40 эн., 40 пищи |
| 6 | **Горящая колесница** | Занимайте фланговую огневую позицию | Палаты Магуса | 100 эн. |
| 6 | **Отродья Тзинча** | После сближения примените боевой крик рядом с группой противников | Палаты Магуса | 60 эн., 40 пищи |
| 6 | **Отродья Кхорна** | Усиливайте удар по целям с полным здоровьем | Арсенал | 60 эн., 40 руды |
| 6 | **Отродья Нургла** | Связывайте противника перед лечением | Чумная чаща | 60 эн., 40 пищи |
| 6 | **Отродья Слаанеш** | Преследуйте после прорыва | Хранилище душ | 60 эн., 40 влияния |
| 7 | **Кровавый жаждущий** | Прыгните к основной цели и усильте атаку яростью | Арсенал | 60 эн., 60 руды, 240 влияния |
| 7 | **Великий нечистый** | Удерживайте центр и лечите соседей | Чумная чаща | 60 эн., 60 пищи, 240 влияния |
| 7 | **Хель-драконы** | Бейте по лёгким целям с воздуха | Адская Кузница | 60 эн., 60 руды |
| 7 | **Хранитель тайн** | Обойдите пехоту и атакуйте героев с фланга | Хранилище душ | 60 эн., 300 влияния |
| 7 | **Владыка перемен** | Прикрывайте подготовленную линию Тзинча | Палаты Магуса | 120 эн., 240 влияния |
| 8 | **Ленд-рейдер Хаоса** | Перевезите ударную группу под огнём | Адская Кузница | 160 руды |
| 8 | **Молотитель душ Кхорна** | Сблизьтесь под прикрытием автопушки | Адская Кузница + Кхорн | 120 руды |
| 8 | **Молотитель душ Нургла** | Обстреливайте противника, пока он подходит к вашим войскам | Адская Кузница + Нургл | 40 пищи, 80 руды |
| 8 | **Молотитель душ Слаанеш** | Поддерживайте подвижные отряды на фланге | Адская Кузница + Слаанеш | 80 руды, 40 влияния |
| 8 | **Молотитель душ Тзинча** | Поражайте броню с трёх клеток | Адская Кузница + Тзинч | 40 эн., 80 руды |
| 10 | **Владыка Черепов** | Ведите штурм укреплений, если хватает и руды, и энергии на содержание | Адская Кузница | 120 эн., 120 руды |

[К списку фракций](#1-карта-решений) · [Противостояния](#противостояния)

<details>
<summary>Тактика, экономика и расчёты по файлам игры</summary>

Внутренний ID — `Демоны Хаоса`. Эта фракция тратит энергию на армию, здания и своего стартового героя одновременно. Первую школу выбирайте под ресурс, который сможете поставлять каждый ход. Для второго бога заранее решите, нужен ли именно герой. Доступ к обычным войскам другой школы сам по себе не запускает соперничество героев.

### Старт и стоимость расширения

Be’lakor начинает с армией. В его профиле P60 и 4E содержания. Из базовых 6E штаба остаётся 2E до других статей. Одна очередь Cult потребляет эти 2E. В Cult сразу доступны и культист, и Marine. ChaosLord доступен через Heroes уровень 1. При недостатке энергии EnergyConversion уровень 1 позволяет обменять 25O или 25F на 20E без перезарядки. Обмен руды непосредственно задерживает строительство.

**Культист.** База foundCity — 80O и 80I. Ссылка скидки −50% ведёт на Космодесант Хаоса/ChaosRising, поэтому не закладывайте её в обычное развитие мод Chaos Demons без подтверждения выдачи. Пять вариантов CultistSacrifice удаляют отряд и накладывают общую черту на десять ходов. Для штаба это +33% роста. Новый культист стоит P24, 10E и 10F. Сравните с потерей работника от городского обряда. На уровень 3 RiteOfChaosUndivided за единицу населения даёт на десять ходов +33% производства четырём зданиям богов и модификатор энергии +33%. При недоукомплектованном городе измеряйте чистый выход.

**Первый заказ уровень 2.** Каждое здание стоит P36, 50O и 2E за ход. Кхорн даёт P8, остальные P6. Без модификаторов кровавый вестник потребует пять тактов вместо шести у Plaguebearer, демонесса или PinkHorror. Тзинч даёт 3E при собственном содержании 2E. Один PinkHorror потребляет 2E и уже перекрывает этот чистый прирост. У Нургл дополнительная пища поддерживает Plaguebearer, у Слаанеш влияние конкурирует между демонесса, героем и порталом.

### Метки, территория и соперники

Действие метки требует affiliate и Undivided, исключает Be’lakor, GreaterDaemon и укрепление. Допустимая группа — Демоны Хаоса либо Космодесант Хаоса/культист Хаоса при выполнении остальных условий. Метка снимает Undivided. Базовые компромиссы четырёх меток аналогичны CSM, но здесь используются собственные черты. Отдельно проверяйте врождённую принадлежность демона и дополнительные эффекты действия метки.

**Как положить территорию.** У действий Create нужен соответствующий признак бога и мораль выше 1. Сам по себе Undivided не удовлетворяет этому условию. У Be’lakor нет этих четырёх действий. На примере CreateKhorne дальность выбора центра 1, перезарядка 1, расход действия и движения 0, длительность 3. Для Кхорн расходуется O, Нургл — F, Тзинч — E, Слаанеш — I.

| Пример носителя | Цена | Область | Следствие |
|---|---|---|---|
| Отмеченный культист Хаоса, кровавый вестник | 2 | Только выбранная клетка | Дёшево усилить один участок |
| Bloodmaster, ChaosLord с меткой | 7 | Радиус 1 | При полном покрытии до 7 клеток |
| Bloodthirster | 14 | Радиус 2 | До 19 клеток, выгодно при плотном фронте |
| LordOfSkulls, CreateKhorneHero | 2O | Радиус 2 | Исключение T10, проверить стоимость и площадь отдельно |

Обычный CreateKhorne блокирует уже существующий обычный Кхорн и защищённые варианты Static, Renewed и City. Обычные поля других богов могут попадать под removeFeature. Запрет на выбор центра и фильтр каждой клетки области проверяются отдельно. На краю города полезная площадь будет меньше геометрической.

Штаб создаёт City соответствующего бога и CityInfluence на три хода. NoctilithCrown строится культистом с уровень 4 за 20E и 20O, создаёт Static и исключает клетки с City четырёх богов. Базовый радиус 1 дополняется кольцами 2 с WarpNexuses уровень 5 и 3 с WarpDominion уровень 8. **Тест** — обновление таймера, смена бога, пересечение двух источников и очистка после уничтожения.

| Поле | Бонус подходящему союзнику | Против врага | Соперник |
|---|---|---|---|
| Кхорн | +10% атак, +25% восстановления морали | +0,17 потерь морали, −10% атак | Слаанеш |
| Нургл | +1 брони, +0,1 healingRate | −1 брони, −0,1 healingRate | Тзинч |
| Тзинч | +0,17 защиты от стрельбы, +10% точности стрельбы | −17% точности, −0,17 защиты от стрельбы | Нургл |
| Слаанеш | +0,17 защиты вблизи, +10% урона | −1 движения, −10% урона | Кхорн |

**Три независимых фильтра.** В эффекты поля/Демоны Хаоса/WarpTerritory каждый тип поля подключает набор черт из черты/Демоны Хаоса/WarpTerritory.

1. Бонус требует allied и отсутствия осквернённое здание. В группе match="Any" есть соответствующая черта бога, тип Belakor, Undivided, фракции Демоны Хаоса и Космодесант Хаоса. Принадлежность к любой из этих двух фракций проходит эту группу даже при иной метке.
2. Базовый вражеский эффект требует enemy. С DaemonicTerror уровень 5 у врага добавляется периодический weaponDamage. У Осквернение реального пространства уровень 6 иной фильтр — союзник без осквернённое здание. Снижение на 25% прописано для содержания O, F, E и I. Распространять его на R и B нельзя.
3. В KhorneRival проверяется Слаанеш без условия enemy. Это +0,33 к потерям морали и −2 морали за ход. Аналогично для остальных пар. Союзная демонесса на поле Кхорн может одновременно получить прибавку атак и потерять мораль. Измерьте оба показателя. При падении морали до 1 прекращается доступ к созданию собственного поля.

### Школы и темп боя

Все восемь Loci имеют базовую цену 6I с масштабированием и перезарядку 3. LocusOfDamnation T10 добавляет отдельное применение к Undivided и уменьшает перезарядку на 2. Большинство дают черту на ход. FoetidRegeneration непосредственно восстанавливает HP.

| Школа | Последовательность | Ответ противника |
|---|---|---|
| Кхорн | Bloodcrusher открывает проход, кровавый вестник входит следом. DiabolicalPurpose уровень 5 даёт 0,2 вампиризма вблизи. UnstoppableFury уровень 8 даёт +50% атак вблизи против врага строго выше 50% HP | Отводить свежие цели от фронта, оставлять заслон ниже порога |
| Нургл | PoxesUncounted уровень 3 добавляет 1 движения, FoetidRegeneration уровень 3 лечит на 6. Вводите Beast и PlagueDrone, пока линия Plaguebearer держит проход | Добивать выбранную группу до лечения, обходить медленный центр |
| Слаанеш | После движения UnnaturalSwiftness уровень 4 даёт +17% точности, DelicateEvisceration уровень 6 добавляет 2 пробития. Seeker и демонесса заходят с двух направлений | Закрыть конечные клетки манёвра и вынудить бить по дешёвому заслону |
| Тзинч | PinkHorror ведёт огонь, SplitHorrors создаёт призванный синий ужас. Transmogrification уровень 7 даёт 0,2 вампиризма с радиусом 1. Conjuration уровень 9 даёт +2 точности неподвижным | Вынуждать менять позицию и разрывать плотную группу |

**Машины.** Для каждой из четырёх Skullcannon уровень 4 и четырёх SoulGrinder уровень 8 в produceUnit помимо общего исследования есть conditions/player/upgrade соответствующего бога. Одного общего исследования недостаточно. У SkullcannonKhorne дальность 4 против 3 у Тзинч со черта «Небесный огонь», Traktor и тяжёлое оружие. На дистанции 4 первый получает возможность безответного выстрела. У Plaguebombardment Нургла при малом прямом уроне есть Barrage, IgnoresCover, NoEscape, LargeBlast и Poisoned. Сравнивать надо также против многомодельной пехоты в укрытии. У SoulGrinderTzeentch Warpgaze пробивает 8 с трёх клеток, у Слаанеш на той же дистанции доступны Autocannon и Lascannon, при сближении добавляются два болтера. Для Нургл важны LargeBlast и Poisoned у PhlegmBombardment.

**Переброска.** WarpRift уровень 7 стоит 60I, перезарядка 5, создаёт объект и выдаёт Summon на три хода. У Владыка перемен и кровавый вестник для WarpRiftTeleport нужны WarpRift и один из WarpTravelFromNexuses или WarpTravelFromRifts. Собственная перезарядка 5. WarpSurge уровень 9 обнуляет расход действия и движения, не снимая перезарядку. Перед планированием второго фронта проверьте доступность входов и выхода на последнем ходу портала.

### Be’lakor и великие демоны

**Be’lakor.** База 24 HP, броня 6. MantleOfShadows задаёт минимум 0,25 в том же поле, где Daemon уже задаёт 0,33. DaemonicReinforcements выбирает одного из кровавый вестник, PinkHorror, демонесса и Plaguebearer, Summon действует три хода. ShadowPact лечит союзника на 6–10 в пределах двух клеток. Элитная ShadowLegion в радиусе 3 даёт союзникам мод Chaos Demons +1 текущего движения и на три хода +1 к максимуму с preventEnemyOverwatch. Это окно для совместного входа, перезарядка 10.

Шесть черт Belakor/Tier3, Tier4, Tier6, Tier7, Tier9, Tier10 срабатывают по спискам исследований match="Any". При выполнении всех шести условий суммарно +12 HP, +1 брони, +1 пробития вблизи и +1,5 урона вблизи. Отдельно BelakorAscension T10 добавляет 2 к броне, точности вблизи и обоим видам пробития. Получается 36 HP и броня 9 до уровня и предметов. Одна BelakorAscension сама по себе не входит в список Tier10.

**Кого брать на уровень 7.** Bloodthirster с 30 HP и бронёй 7 начинает контакт, GreatUncleanOne с 59 HP и бронёй 2 удерживает позицию, KeeperOfSecrets с движением 4 и ценой 300I выходит во фланг. Владыка перемен с 20 HP и бронёй 3 требует прикрытия. На уровень 9 у NurgleAscension2 +40% максимума и +4 HP за ход. Для трёх остальных усилений задано +20% strengthDamage и дополнительно у Кхорн +0,25 вампиризма, у Слаанеш +1 движения, у Тзинч минимум 1 защиты от witchfire. Не переносите strengthDamage на все профили стрельбы.

**Разница с ИИ.** Десять типов мод Chaos Demons используют Reinforcements_MT/MeleeHero, RangeHero или SupportHero. В perTurnModifiers проверяются aiControlled, уровень и отсутствие нужной черты. Уже при уровне выше 0 есть выдача Items/ArmaplasBracers (+1 брони). Выше 2 идут AxeOfBlindFury, EntropicLocum или ScrollsOfMagnus в зависимости от ветки. У Владыка перемен это RangeHero и EntropicLocum (+1 пробития). Сверяйте реальные черты после перехода хода. Одинаковое содержимое инвентаря не гарантирует равные характеристики.

**Lord of Change.** Элитная пассивная ScintillatingLegion имеет rank −1, rankMax 0 и область Tile радиуса 5. Черта даёт +0,17 защиты от стрельбы союзному носителю Тзинч. Щит ближнего боя выдаёт отдельное пассивное действие quantumShielding с перезарядкой 3, условием ScintillatingLegion и проверкой damagedThisTurn. Оно добавляет себе ScintillatingLegionShield с meleeDamageReduction add 0.50. У PinkHorror и космодесантник Хаоса мод Chaos Demons такое действие есть, у кровавый вестник его нет. Отсутствие duration в addTrait не доказывает постоянство эффекта. Сравните первый удар, следующий удар в тот же ход и следующий ход после выхода из ауры.

### Почему растёт содержание

DaemonicRivalry и DaemonHeroRivalry в корне каталога черт служат маркерами. Пассивное действие отряда добавляет себе скрытую черту из одноимённого подкаталога. Группы считаются отдельно. У великих демонов нужны маркер и GreaterDaemon, у герольдов — свой маркер без Undivided. Фильтр allied и радиус 100 требуют проверки союзника другого игрока.

| Счётчик | Носители | По каким ресурсам идёт надбавка |
|---|---|---|
| DaemonicRivalry | Bloodthirster, GreatUncleanOne, KeeperOfSecrets, Владыка перемен | E+O, E+F, E+I, только E соответственно |
| DaemonHeroRivalry | Bloodmaster, SloppityBilepiper, InfernalEnrapturess, Changecaster | Подфайлы руда, пища, влияние, энергия с теми же парами ресурсов |

**Расчёт для проверки.** У Владыка перемен на порогах count 1/2/3 радиуса 100 добавляется 24/30/30E. Дополнительные блоки с проверкой радиуса 0 на порогах 1/2/4 дают −24/−6/+30E. Если пороги накопительные и сам носитель учитывается в обоих радиусах, прогноз на одного носителя следующий. Для Bloodthirster и Bloodmaster каждая из двух надбавок вдвое меньше энергетической у Владыка перемен.

| Число в своей группе | Владыка перемен | Bloodthirster | Changecaster | Bloodmaster |
|---|---|---|---|---|
| 1 | 6E | 3E + 3O | 3E | 1,5E + 1,5O |
| 2 | 30E | 15E + 15O | 27E | 13,5E + 13,5O |
| 3 | 60E | 30E + 30O | 57E | 28,5E + 28,5O |
| 4 | 90E | 45E + 45O | 87E | 43,5E + 43,5O |

Ключевой риск — одинаковая абсолютная надбавка при разной базе. У великих демонов модель даёт ×5, ×10, ×15, у герольдов ×9, ×19, ×29. Пара Владыка перемен и Bloodthirster по этой модели требует уже 45E и 15O за ход, до Осквернение реального пространства. Уберите одного и проверьте пересчёт оставшегося. До такого опыта безопаснее планировать одного великого демона и одного герольда разных счётчиков.

У WarpRift 16 HP и EternityGate. У NoctilithCrown 24 HP, дальность 2, осквернённое здание и WarpRiftReady. призванный синий ужас из SplitHorrors имеет собственное действие SummonedBlueHorrorDuration. Проверяйте срок существования этой версии отдельно от нанятого синий ужас.

### Город и производство

**Старт** — 1 × культист Хаоса, 1 × космодесантник Хаоса, 1 × Belakor. Ресурсы — 25E 25F 50O 25I. Базовые бонусы штаба — 6E 6F 6O 6I 6 исслед. 17 лояльн. 6 лимита.

| Здание | T | Цена | Содержание | Работники / слоты | Базовый выход |
|---|---|---|---|---|---|
| пища | 0 | P24 30O | 1E | 1 / 1 | 6F |
| руда | 0 | P24 30O | 1E | 1 / 1 | 6O |
| энергия | 0 | P24 30O | 1O | 1 / 1 | 6E |
| исследование | 0 | P24 30O | 1E | 1 / 1 | 6 исслед. |
| влияние | 0 | P24 30O | 1E | 1 / 1 | 6I |
| Housing | 0 | P30 40O | 2E | 0 / 1 | 6 лимита |
| Cult | 0 | P36 50O | 2E | 1 / 1 | P6 2 лояльн. 2 лимита |
| Heroes | 1 | P36 50O | 2E | 1 / 1 | P6 2I 2 лояльн. |
| Vehicles | 1 | P36 50O | 2E | 1 / 1 | P6 2O 2I |
| Кхорн | 2 | P36 50O | 2E | 1 / 1 | P8 3O 1I |
| Слаанеш | 2 | P36 50O | 2E | 1 / 1 | P6 3I 1 лояльн. |
| Нургл | 2 | P36 50O | 2E | 1 / 1 | P6 3F 1I |
| Тзинч | 2 | P36 50O | 2E | 1 / 1 | P6 3E 1 исслед. |
| лояльность | 3 | P48 90O | 4E | 1 / 2 | P6 10 лояльн. |
| строительство | 4 | P48 80O | 3E | 1 / 1 | P6 4O 2I |
| AdvancedVehicles | 7 | P48 80O | 4E | 2 / 2 | P12 4O 2I 2 исслед. |

### Два варианта развития

| Порог | Очереди и такты | Стройка · работники/слоты | Войска / за ход | Остаток за ход | Такты группы |
|---|---|---|---|---|---|
| уровень 2 | Cult → космодесантник Хаоса (6)<br>Кхорн → кровавый вестник (5), FleshHound (4) | P72 100O · 2/2 | P102 35E 20F 55O / 1.75E 2F 1.75O | -6.75E +1F +11.25O +9I | 9 |
| уровень 4 | Тзинч → PinkHorror (6), PinkHorror (6)<br>Vehicles → черепная пушка Тзинча (7) | P72 100O · 2/2 | P114 100E 40O / 5E 2O | -7E +3F +10O +10I | 12 |

**Порядок вложений.** При близком фронте готовьте Кхорн и резерв энергии, при дальнем — Тзинч и энергия до второго PinkHorror. С одной энергия в обеих сметах остаётся дефицит. Две энергия стоят ещё 60O и P48, после них второй состав даёт +5E и +8O. Если запаса на стройку нет, один обмен 25F в 20E покроет только два полных хода дефицита 7E.

#### Выбор цели

| Профиль · дальность | П2 | П6 | П8 | П10 | Т6 | М10 | У10, % | П8/P42 |
|---|---|---|---|---|---|---|---|---|
| космодесантник Хаоса · 2 | 9,2 | 5,8 | 4,2 | 2,5 | 5,8 | 2,5 | 2,6 | 4,9 |
| кровавый вестник · Б | 10,7 | 7,1 | 5,3 | 3,6 | 7,1 | 3,6 | 3,7 | 6,2 |
| демонесса · Б | 10,7 | 7,1 | 5,3 | 3,6 | 7,1 | 3,6 | 3,7 | 6,2 |
| Plaguebearer · Б | 6,0 | 4,0 | 3,0 | 2,0 | 4,0 | 2,0 | 2,1 | 3,5 |
| PinkHorror · 2 | 8,0 | 12,0 | 10,2 | 7,9 | 12,5 | 7,9 | 8,3 | 11,9 |
| SkullcannonSlaanesh · 2 | 8,0 | 6,7 | 5,3 | 4,0 | 6,7 | 4,0 | 4,2 | 5,3 |

**Конкуренция и баланс.** До черт у кровавый вестник и демонесса одинаковый индекс. При ×1,25 атак у первого выходит 6,7 по П8, броня падает до 3. У второй движение растёт на 1, от исходных 16 HP остаётся 12. У Plaguebearer от 28 HP получается 35 ценой единицы движения. Выбирайте по контакту и времени удержания. У PinkHorror сильный залп с дистанции 2. Считайте действия после SplitHorrors и полученный в ближнем бою урон отдельно. На уровень 7 повторите сравнение с великим демоном одной школы до покупки второго.

[Расчёт и ограничения](#семь-контрольных-целей) · [Карта решений](#1-карта-решений)

</details>

<details>
<summary>Справочник для сверки с XML — названия, исследования, сроки и содержание</summary>

| Уровень | Название в игре | Код отряда | Здание → исследование | Цена / содержание | Такты · расходы за пять ходов |
|---|---|---|---|---|---|
| 0 | Культисты Хаоса | `культист Хаоса` | Cult, лояльность (уровень 3) | P24 10E 10F / 1F | 4/4 · 10E 15F |
| 0 | Космодесантники Хаоса | `космодесантник Хаоса` | Cult | P36 20F 20O / 2F | 6 · 30F 20O |
| 1 | Бе'лакор | `Belakor` | Heroes | P60 / 4E | 10 · 20E |
| 1 | Лорд Хаоса | `ChaosLord` | Heroes | P42 30F 30O 120I / 1.5F 1.5O | 7 · 37.5F 37.5O 120I |
| 1 | Носорог Хаоса | `ChaosRhino` | Vehicles | P30 40O / 2O | 5 · 50O |
| 2 | Кровавый вестник | `кровавый вестник` | Кхорн | P36 20E 20O / 1E 1O | 5 · 25E 25O |
| 2 | Синий ужас | `синий ужас` | Тзинч | P24 20E / 1E | 4 · 25E |
| 2 | Демонесса | `демонесса` | Слаанеш | P36 20E 20I / 1E 1I | 6 · 25E 25I |
| 2 | Темные последователи | `DarkDisciple` | Cult → DarkDisciple | P36 20E 20F / 0.75E 0.75F | 6 · 23.75E 23.75F |
| 2 | Возвышенный чумной зомби | `ExaltedPoxwalker` | Нургл → ExaltedPoxwalker | P30 15E 15F / 0.75E 0.75F | 5 · 18.75E 18.75F |
| 2 | Гончие плоти | `FleshHound` | Кхорн | P30 15E 15O / 0.75E 0.75O | 4 · 18.75E 18.75O |
| 2 | Розовый ужас | `PinkHorror` | Тзинч | P36 40E / 2E | 6 · 50E |
| 2 | Чумоноситель | `Plaguebearer` | Нургл | P36 20E 20F / 1E 1F | 6 · 25E 25F |
| 2 | Варп-кузнец | `Warpsmith` | Heroes → Warpsmith | P42 30E 30O 120I / 1.5E 1.5O | 7 · 37.5E 37.5O 120I |
| 3 | Повелитель крови | `Bloodmaster` | Кхорн → Heralds | P42 30E 30O 120I / 1.5E 1.5O | 6 · 37.5E 37.5O 120I |
| 3 | Вестник перемен | `Changecaster` | Тзинч → Heralds | P42 60E 120I / 3E | 7 · 75E 120I |
| 3 | Разорители | `разоритель` | Cult → разоритель | P42 30F 30O / 3F | 7 · 45F 30O |
| 3 | Адская пленительница | `InfernalEnrapturess` | Слаанеш → Heralds | P42 30E 150I / 1.5E 1.5I | 7 · 37.5E 157.5I |
| 3 | Магистр Одержимости | `MasterOfPossession` | Heroes → MasterOfPossession | P42 30E 30F 120I / 1.5E 1.5F | 7 · 37.5E 37.5F 120I |
| 3 | Искатель | `Seeker` | Слаанеш → Seeker | P42 30E 30I / 1.5E 1.5I | 7 · 37.5E 37.5I |
| 3 | Сопливый желчедуд | `SloppityBilepiper` | Нургл → Heralds | P42 30E 30F 120I / 1.5E 1.5F | 7 · 37.5E 37.5F 120I |
| 4 | Кровавый крушитель | `Bloodcrusher` | Кхорн → Bloodcrusher | P42 30E 30O / 1.5E 1.5O | 6 · 37.5E 37.5O |
| 4 | Черепная пушка Кхорна | `SkullcannonKhorne` | Vehicles → Skullcannon + Кхорн | P42 60O / 3O | 7 · 75O |
| 4 | Черепная пушка Нургла | `SkullcannonNurgle` | Vehicles → Skullcannon + Нургл | P42 20F 40O / 1F 2O | 7 · 25F 50O |
| 4 | Черепная пушка Слаанеш | `SkullcannonSlaanesh` | Vehicles → Skullcannon + Слаанеш | P42 40O 20I / 2O 1I | 7 · 50O 25I |
| 4 | Черепная пушка Тзинча | `черепная пушка Тзинча` | Vehicles → Skullcannon + Тзинч | P42 20E 40O / 1E 2O | 7 · 25E 50O |
| 5 | Пламетчик | `Flamer` | Тзинч → Flamer | P48 80E / 4E | 8 · 100E |
| 5 | Бойцовый дьявол | `Maulerfiend` | Vehicles → Maulerfiend | P48 80O / 4O | 8 · 100O |
| 5 | Чумной трутень | `PlagueDrone` | Нургл → PlagueDrone | P48 40E 40F / 2E 2F | 8 · 50E 50F |
| 5 | Крикун | `Screamer` | Тзинч → Screamer | P48 80E / 4E | 8 · 100E |
| 5 | Боевой пес-сталкер | `WarDogStalker` | Vehicles → WarDogStalker | P48 80O / 4O | 8 · 100O |
| 6 | Зверь Нургла | `BeastOfNurgle` | Нургл → BeastOfNurgle | P48 40E 40F / 2E 2F | 8 · 50E 50F |
| 6 | Горящая колесница | `BurningChariot` | Тзинч → BurningChariot | P54 100E / 5E | 9 · 125E |
| 6 | Отродья Тзинча | `Mutant` | Тзинч → Mutant | P54 60E 40F / 3E 2F | 9 · 75E 50F |
| 6 | Отродья Кхорна | `SpawnOfKhorne` | Кхорн → Mutant | P54 60E 40O / 3E 2O | 7 · 75E 50O |
| 6 | Отродья Нургла | `SpawnOfNurgle` | Нургл → Mutant | P54 60E 40F / 3E 2F | 9 · 75E 50F |
| 6 | Отродья Слаанеш | `SpawnOfSlaanesh` | Слаанеш → Mutant | P54 60E 40I / 3E 2I | 9 · 75E 50I |
| 7 | Кровавый жаждущий | `Bloodthirster` | Кхорн → Bloodthirster | P54 60E 60O 240I / 3E 3O | 7 · 75E 75O 240I |
| 7 | Великий нечистый | `GreatUncleanOne` | Нургл → GreatUncleanOne | P54 60E 60F 240I / 3E 3F | 9 · 75E 75F 240I |
| 7 | Хель-драконы | `Heldrake` | AdvancedVehicles | P54 60E 60O / 3E 3O | 5 · 75E 75O |
| 7 | Хранитель тайн | `KeeperOfSecrets` | Слаанеш → KeeperOfSecrets | P54 60E 300I / 3E 3I | 9 · 75E 315I |
| 7 | Владыка перемен | `Владыка перемен` | Тзинч → Владыка перемен | P54 120E 240I / 6E | 9 · 150E 240I |
| 8 | Ленд-рейдер Хаоса | `«Лэндрейдер»` | AdvancedVehicles → «Лэндрейдер» | P60 160O / 8O | 5 · 200O |
| 8 | Молотитель душ Кхорна | `SoulGrinderKhorne` | AdvancedVehicles → SoulGrinder + Кхорн | P54 120O / 8O | 5 · 160O |
| 8 | Молотитель душ Нургла | `SoulGrinderNurgle` | AdvancedVehicles → SoulGrinder + Нургл | P54 40F 80O / 2F 6O | 5 · 50F 110O |
| 8 | Молотитель душ Слаанеш | `SoulGrinderSlaanesh` | AdvancedVehicles → SoulGrinder + Слаанеш | P54 80O 40I / 6O 2I | 5 · 110O 50I |
| 8 | Молотитель душ Тзинча | `SoulGrinderTzeentch` | AdvancedVehicles → SoulGrinder + Тзинч | P54 40E 80O / 2E 6O | 5 · 50E 110O |
| 10 | Владыка Черепов | `LordOfSkulls` | AdvancedVehicles → LordOfSkulls | P66 120E 120O / 6E 6O | 6 · 150E 150O |

</details>

<details>
<summary>Технические профили — характеристики, оружие и способности</summary>

| Юнит | Число × HP · броня · мораль · ход | Точность Б/Д · атаки Б · сила | Оружие · дальность (атаки × урон / пробитие) | Действия · T / перезарядка |
|---|---|---|---|---|
| культист Хаоса | 10×2 · 2 · 4 · 3 | 8/4 · 1 · 1 | Autopistol·1 (1×1/0), CloseCombatWeapon | foundCity, ClearTile/1, CultistSacrificeUndivided, CultistSacrificeKhorne, CultistSacrificeNurgle, CultistSacrificeTzeentch, CultistSacrificeSlaanesh, constructNoctilithCrown·уровень 4/10 |
| космодесантник Хаоса | 5×3 · 8 · 8 · 3 | 8/8 · 1.5 · 1.5 | Boltgun·2 (2×1.5/1) | FragGrenade·уровень 2/10, KrakGrenade·уровень 2/10 |
| Belakor | 1×24 · 6 · 12 · 3 | 10/8 · 2 · 3 | BladeOfShadows | auraOfFear, jumpPack/3, AntiFlyer/1, HammerOfWrathUndivided·уровень 8/3, BetrayingShades/3, DaemonicReinforcements/5–3, ShadowPact/3, ShadowLegion/10 |
| ChaosLord | 1×18 · 8 · 12 · 3 | 12/10 · 3 · 2 | ThunderHammer, PlasmaPistol·1 (1×4/6) | ThunderHammer/3, WorthyOffering, DarkGlory, DreadMarshal/10, FragGrenade·уровень 2/10, KrakGrenade·уровень 2/10 |
| ChaosRhino | 1×20 · 6 · 10 · 4 | 6/8 · 0 · – | CombiBolter·2 (1×1.5/1), HavocLauncher·3 (2×1.5/1) | SelfRepair/1, createSmokeScreen·уровень 9/10 |
| кровавый вестник | 8×2 · 6 · 8 · 3 | 8/8 · 1 · 2 | Hellblade | HammerOfWrathKhorne·уровень 8/3 |
| синий ужас | 8×2 · 1 · 6 · 3 | 6/8 · 1.5 · 0.7 | CloseCombatWeapon | flameBreath/3, BrimstoneHorrorsOnDeath |
| демонесса | 8×2 · 4 · 8 · 3 | 8/8 · 2 · 1 | AlluringBlade | — |
| DarkDisciple | 7×2 · 4 · 6 · 3 | 6/6 · 1 · 1 | CloseCombatWeapon | DeferredAbsolution, DarkSorcery/2, Martyrdom/1 |
| ExaltedPoxwalker | 7×3.5 · 0 · 6 · 4 | 6/4 · 1.5 · 2 | CloseCombatWeapon | SkullsquirmBlight |
| FleshHound | 6×2.66667 · 4 · 4 · 5 | 6/6 · 2 · 1.25 | CloseCombatWeapon | HammerOfWrathKhorne·уровень 8/3 |
| PinkHorror | 4×2 · 3 · 8 · 3 | 6/8 · 1.5 · 0.666667 | CloseCombatWeapon, CoruscatingPinkFlames·2 (1.5×3.4/5) | SplitHorrors |
| Plaguebearer | 8×3.5 · 1 · 8 · 3 | 6/8 · 1 · 1.5 | Plaguesword | SkullsquirmBlight |
| Warpsmith | 1×18 · 10 · 12 · 3 | 8/12 · 4 · 1.5 | PowerAxe, BoltPistol·1 (1×1.5/1) | FragGrenade·уровень 2/10, KrakGrenade·уровень 2/10, MasterOfMechanisms/3, ShatterDefences/3–1, Mechatendrils/2, InfernalIndustry |
| Bloodmaster | 1×18 · 7 · 8 · 3 | 10/8 · 5 · 1.6 | BladeOfBlood | auraOfFear, HammerOfWrathKhorne·уровень 8/3, BloodDuel/5–3, AltarOfSlaughter/5–3, SkullsBegetBlood, TheBloodMustFlow/3 |
| Changecaster | 1×16 · 5 · 8 · 3 | 8/8 · 3 · 1.5 | CloseCombatWeapon, ArcaneFireball·2 (4×3/1) | auraOfFear, moltenBeam/3, WeaponCurse/3, SummonPinkHorrors/5–3, InfernalGateway/5 |
| разоритель | 3×4 · 8 · 8 · 3 | 8/8 · 1.5 · 1.5 | Autocannon·3 (2×4/2) | FragGrenade·уровень 2/10, KrakGrenade·уровень 2/10 |
| InfernalEnrapturess | 1×12 · 5 · 8 · 3 | 8/8 · 3 · 1.5 | ScreamingMelody·2 (4×2/2) | auraOfFear, SpellShreddingSymphony, MaestrosOfDiscordance, PainChorus/4–2, CentreOfAttention/5–3, DiscordantResilience |
| MasterOfPossession | 1×18 · 8 · 12 · 3 | 10/8 · 2 · 1.5 | MasterOfPossessionForceStave | auraOfFear, Sacrifice/1, WreathedInShades/5–3, Possession/5–1, Incursion/5, BindHorror/10 |
| Seeker | 5×6.66667 · 5 · 8 · 4 | 8/8 · 2 · 1 | AlluringBlade, LashingTounge | — |
| SloppityBilepiper | 1×16 · 3 · 8 · 3 | 8/8 · 1 · 1.5 | Marotter, VileLaugh·1 (1×1/0) | auraOfFear, RancidVisitations/5–3, RustFever/4–2, FleshyAbundanceHerald/3, GiftOfDisease |
| Bloodcrusher | 3×10 · 8 · 8 · 3 | 8/8 · 2 · 2 | Hellblade, BladedHorn | HammerOfWrathKhorne·уровень 8/3 |
| SkullcannonKhorne | 1×24 · 6 · 8 · 3 | 8/6 · 1 · 4 | BitingMaw, Skullcannon·4 (1.6×8/4) | HammerOfWrathKhorne·уровень 8/3, CursedRelicShotKhorne/1, CursedRelicShotTzeentch/1, CursedRelicShotSlaanesh/1, CursedRelicShotNurgle/1 |
| SkullcannonNurgle | 1×24 · 5 · 8 · 3 | 8/8 · 1 · 3 | BitingMaw, Plaguebombardment·4 (2×2/4) | HammerOfWrathNurgle·уровень 8/3, CursedRelicShotKhorne/1, CursedRelicShotTzeentch/1, CursedRelicShotSlaanesh/1, CursedRelicShotNurgle/1 |
| SkullcannonSlaanesh | 1×24 · 6 · 8 · 3 | 8/8 · 1 · 3 | BitingMaw, Warpbarrage·2 (6×2/4) | HammerOfWrathSlaanesh·уровень 8/3, CursedRelicShotKhorne/1, CursedRelicShotTzeentch/1, CursedRelicShotSlaanesh/1, CursedRelicShotNurgle/1 |
| черепная пушка Тзинча | 1×24 · 6 · 8 · 3 | 6/8 · 1 · 3 | BitingMaw, молниевое орудие·3 (2×8/4) | HammerOfWrathTzeentch·уровень 8/3, CursedRelicShotKhorne/1, CursedRelicShotTzeentch/1, CursedRelicShotSlaanesh/1, CursedRelicShotNurgle/1 |
| Flamer | 3×3 · 6 · 8 · 3 | 8/8 · 1 · 1.5 | FlickeringFlames·1 (2×2/2) | — |
| Maulerfiend | 1×36 · 5 · 10 · 4 | 10/6 · 1 · 3 | 2×PowerFist | auraOfFear, HammerOfWrathUndivided·уровень 8/3, HammerOfWrathKhorne·уровень 8/3, HammerOfWrathTzeentch·уровень 8/3, HammerOfWrathSlaanesh·уровень 8/3, HammerOfWrathNurgle·уровень 8/3, LasherTendrils |
| PlagueDrone | 3×12 · 2 · 8 · 3 | 8/8 · 1 · 1.5 | Plaguesword, CloseCombatWeapon, DeathsHead·1 (0×2/1) | — |
| Screamer | 5×2 · 6 · 8 · 4 | 8/8 · 1 · 1.5 | ScreamerBite | — |
| WarDogStalker | 1×48 · 8 · 10 · 3 | 8/8 · 1 · 4 | DaemonbreathSpear·2 (1×6/8), ReaperChaintalon, HeavyStubber·2 (3×1.5/0) | auraOfFear, HammerOfWrathUndivided·уровень 8/3, HammerOfWrathKhorne·уровень 8/3, HammerOfWrathTzeentch·уровень 8/3, HammerOfWrathSlaanesh·уровень 8/3, HammerOfWrathNurgle·уровень 8/3 |
| BeastOfNurgle | 1×36 · 2 · 8 · 3 | 8/6 · 2 · 6 | CloseCombatWeapon, VileVomit·1 (1×2/1) | auraOfFear |
| BurningChariot | 2×14 · 8 · 8 · 4 | 8/8 · 1 · 1.5 | 2×ScreamerBite, FireOfTzeentchBlue·2 (1×8/8) | AntiFlyer/1, cycleWeapon |
| Mutant | 4×9 · 7 · 6 · 3 | 6/8 · 0 · – | CloseCombatWeapon | flameBreath/3, DeathWail/5 |
| SpawnOfKhorne | 4×9 · 8 · 6 · 3 | 6/6 · 0 · – | CloseCombatWeapon | DeathWail/5, HammerOfWrathKhorne/3 |
| SpawnOfNurgle | 4×9 · 7 · 6 · 3 | 6/6 · 0 · – | SpawnPoisonedCloseCombatWeapon | DeathWail/5, SpawnSelfHeal/3 |
| SpawnOfSlaanesh | 4×9 · 7 · 6 · 3 | 6/6 · 0 · – | CloseCombatWeapon | DeathWail/5 |
| Bloodthirster | 1×30 · 7 · 12 · 3 | 12/10 · 2 · 1.8 | 2×AxeOfKhorne, HellfireBreath·1 (1×2/2) | auraOfFear, jumpPack/3, AntiFlyer/1, AxeThrow/3, RageUnchained/5, GloryOfBattle, BloodTide, BloodLegion, hammerOfWrath/3 |
| GreatUncleanOne | 1×59 · 2 · 12 · 3 | 10/6 · 3 · 4 | Bilesword, PutridVomit·1 (1×2/1) | auraOfFear, NurglesRot, ShrivellingPox/3, FleshyAbundance/3, CreepingBlight, PlagueLegion |
| Heldrake | 1×36 · 8 · 10 · 6 | 6/6 · 0 · – | Baleflamer·1 (3×3/4), MeteoricDescent | auraOfFear, jink/3, HammerOfWrathUndivided·уровень 8/3, HammerOfWrathKhorne·уровень 8/3, HammerOfWrathTzeentch·уровень 8/3, HammerOfWrathSlaanesh·уровень 8/3, HammerOfWrathNurgle·уровень 8/3 |
| KeeperOfSecrets | 1×40 · 3 · 12 · 4 | 12/12 · 2 · 1.5 | WitstealerSword, SnappingClaws | auraOfFear, DelightfulAgonies, CacophonicVoice/3, SoulGlutton, Phantasmagoria/3, LegionOfExcess |
| Владыка перемен | 1×20 · 3 · 12 · 4 | 8/12 · 3 · 3 | StaffOfTzeentch | auraOfFear, ArchitectOfDeception, jumpPack/3, AntiFlyer/1, moltenBeam/3, psychicMaelstrom/3, BoonOfChange/4–2, TreasonOfTzeentch/3–1, WarpDetonation/18–10, ScintillatingLegion |
| «Лэндрейдер» | 1×64 · 10 · 12 · 4 | 6/8 · 0 · – | 2×TwinLinkedLascannon·3 (1×8/6), TwinLinkedHeavyBolter·2 (3×2/2) | SmokeLauncherUndivided·уровень 9/10, SmokeLauncherKhorne·уровень 9/10, SmokeLauncherNurgle·уровень 9/10, SmokeLauncherSlaanesh·уровень 9/10, SmokeLauncherTzeentch·уровень 9/10, powerOfTheMachineSpirit/5 |
| SoulGrinderKhorne | 1×53 · 7 · 10 · 3 | 6/6 · 1 · 4 | 2×IronClaw, Warpsword, HadesAutocannon·2 (4×6/2) | auraOfFear, HammerOfWrathKhorne·уровень 8/3 |
| SoulGrinderNurgle | 1×53 · 6 · 10 · 3 | 6/6 · 1 · 4 | 2×IronClaw, PhlegmBombardment·3 (1×4/6) | auraOfFear, HammerOfWrathNurgle·уровень 8/3 |
| SoulGrinderSlaanesh | 1×53 · 7 · 10 · 3 | 6/6 · 1 · 4 | 2×IronClaw, SoulGrinderBoltgun·2 (2×1.5/1), Autocannon·3 (2×4/2), SoulGrinderStormBolter·2 (2×1.5/1), Lascannon·3 (1×8/6) | auraOfFear, HammerOfWrathSlaanesh·уровень 8/3 |
| SoulGrinderTzeentch | 1×53 · 7 · 10 · 3 | 6/6 · 1 · 4 | 2×IronClaw, Warpgaze·3 (1×12/8), Warpfire·1 (1×2/2), Warpfire·1 (1×2/2) | auraOfFear, HammerOfWrathTzeentch·уровень 8/3 |
| LordOfSkulls | 1×120 · 9 · 10 · 3 | 8/6 · 2 · 4 | GreaterCleaverOfKhorne, GorestormCannon·1 (1×2/8), HadesGatlingCannon·2 (12×2/4) | auraOfFear, hammerOfWrath/3, stomp/1, warpIn, warpOut |

</details>

<details>
<summary>Технический справочник — черты и маркеры</summary>

| Юнит | Черты без requiredUpgrade в списке traits |
|---|---|
| культист Хаоса | Undivided |
| космодесантник Хаоса | LeaderOfChaos, Undivided |
| Belakor | Daemon, MantleOfShadows, Undivided, Fearless, Hero, монстр, MoveThroughCover, Tier3, Tier4, Tier6, Tier7, Tier9, Tier10, Unique, AdjacentFlyer, WarpRift, Psyker |
| ChaosLord | Fearless, Hero, UnholyHalo, Undivided, MeleeHero |
| ChaosRhino | Tank, Transport, техника, Undivided |
| кровавый вестник | Daemon, Кхорн, WarpRift, ContemptForSorcery |
| синий ужас | Daemon, Тзинч, SoulBlaze, WarpRift, BrimstoneHorrorsOnDeath |
| демонесса | MoveThroughCover, Daemon, Fleet, Слаанеш, HarbringerOfLust, WarpRift |
| DarkDisciple | Тзинч, DarkDisciple, LeaderInRange, SoulBlaze |
| ExaltedPoxwalker | UnendingHorde, LeaderInRange, Нургл, Regeneration |
| FleshHound | Daemon, Кхорн, WarpRift, Infiltrate, MoveThroughCover, BrassCollars |
| PinkHorror | Daemon, Тзинч, SoulBlaze, WarpRift, SplitHorrors |
| Plaguebearer | Daemon, Нургл, Regeneration, WarpRift |
| Warpsmith | Hero, Undivided, LeaderOfChaos |
| Bloodmaster | DaemonHeroRivalry, Daemon, Hero, Кхорн, WarpRift, ContemptForSorcery, MeleeHero |
| Changecaster | DaemonHeroRivalry, Daemon, Hero, Psyker, Тзинч, SoulBlaze, WarpRift, SupportHero |
| разоритель | Undivided |
| InfernalEnrapturess | MoveThroughCover, DaemonHeroRivalry, Daemon, Hero, Psyker, Слаанеш, HarbringerOfLust, WarpRift, RangeHero |
| MasterOfPossession | Daemon, Hero, Psyker, Undivided, MeleeHero |
| Seeker | MoveThroughCover, Daemon, Fleet, монстр, Слаанеш, HarbringerOfLust, WarpRift |
| SloppityBilepiper | DaemonHeroRivalry, Daemon, Hero, Psyker, Нургл, Regeneration, WarpRift, SupportHero, GiftOfNurgle |
| Bloodcrusher | Fleet, FuriousCharge, Daemon, монстр, Кхорн, WarpRift, ContemptForSorcery |
| SkullcannonKhorne | Daemon, техника, OpenTopped, Кхорн, WarpRift, ContemptForSorcery |
| SkullcannonNurgle | Daemon, техника, OpenTopped, Нургл, WarpRift, Regeneration |
| SkullcannonSlaanesh | Daemon, техника, Fleet, OpenTopped, Слаанеш, WarpRift, HarbringerOfLust |
| черепная пушка Тзинча | Daemon, техника, OpenTopped, Тзинч, WarpRift, SoulBlaze |
| Flamer | Daemon, машина на антигравитационной подушке, Тзинч, SoulBlaze, WarpRift |
| Maulerfiend | Daemon, Fleet, ItWillNotDie, MoveThroughCover, SiegeCrawler, техника, Walker, Undivided |
| PlagueDrone | машина на антигравитационной подушке, Fleet, Daemon, монстр, Нургл, Regeneration, WarpRift |
| Screamer | Daemon, летательный аппарат, Fleet, монстр, Тзинч, SoulBlaze, WarpRift |
| WarDogStalker | техника, Walker, Undivided |
| BeastOfNurgle | Daemon, монстр, MoveThroughCover, Smash, GrotesqueRegeneration, Нургл, Regeneration, WarpRift, GiftOfNurgle |
| BurningChariot | Daemon, монстр, машина на антигравитационной подушке, Fleet, Тзинч, WarpRift, SoulBlaze |
| Mutant | Daemon, VeryBulky, Тзинч, SoulBlaze, WarpRift |
| SpawnOfKhorne | Daemon, VeryBulky, Кхорн, WarpRift |
| SpawnOfNurgle | Daemon, VeryBulky, Regeneration, Нургл, WarpRift |
| SpawnOfSlaanesh | Daemon, VeryBulky, MoveThroughCover, Слаанеш, WarpRift |
| Bloodthirster | DaemonicRivalry, Daemon, GreaterDaemon, Fearless, Unique, монстр, MoveThroughCover, Smash, Hero, Fleet, ContemptForSorcery, Кхорн, WarpRift, AdjacentFlyer, MeleeHero |
| GreatUncleanOne | DaemonicRivalry, Daemon, GreaterDaemon, Fearless, Unique, монстр, MoveThroughCover, Psyker, Smash, Hero, Нургл, Regeneration, WarpRift, MeleeHero |
| Heldrake | Daemon, летательный аппарат, ItWillNotDie, техника, Undivided |
| KeeperOfSecrets | DaemonicRivalry, Daemon, GreaterDaemon, Fearless, Unique, монстр, MoveThroughCover, Smash, Hero, Fleet, Слаанеш, HarbringerOfLust, WarpRift, MeleeHero |
| Владыка перемен | DaemonicRivalry, Daemon, GreaterDaemon, Fearless, Unique, монстр, MoveThroughCover, Psyker, Smash, Hero, Тзинч, SoulBlaze, WarpRift, RangeHero, WitchfireWard |
| «Лэндрейдер» | AssaultVehicle, Tank, Transport, техника, Undivided |
| SoulGrinderKhorne | Daemon, Fearless, техника, Walker, MoveThroughCover, Smash, Кхорн, WarpRift, ContemptForSorcery |
| SoulGrinderNurgle | Daemon, техника, Walker, MoveThroughCover, Нургл, WarpRift, Regeneration |
| SoulGrinderSlaanesh | Daemon, техника, Walker, Слаанеш, WarpRift, HarbringerOfLust |
| SoulGrinderTzeentch | Daemon, техника, Walker, MoveThroughCover, Psyker, Тзинч, WarpRift, SoulBlaze |
| LordOfSkulls | Daemon, Unique, ItWillNotDie, MoveThroughCover, Rage, Strikedown, SuperHeavy, техника, Кхорн, ContemptForSorcery |

</details>

## Противостояния

Все 66 пар без зеркал. Найдите более раннюю фракцию по [порядку глав](#1-карта-решений), затем соперника в её таблице. Уровень — контрольный этап для обеих сторон при уже открытых нужных ветках. Это сценарии для проверки, без прогноза победителя. Для каждого сначала сыграйте столкновение готовых групп, затем проверьте, успевают ли они реально встретиться в таком составе. Если ответ опоздал, запишите, кто держал точку и сколько ходов, прежде чем сравнивать потери.

### Космодесант и соперники

| Соперник | Уровень | Угроза | Ответ | Что измерить |
|---|---|---|---|---|
| [Астра Милитарум](#астра-милитарум) | 4 | «Василиск» обстреливает подход с четырёх клеток | Скауты ищут обход, штурмовики прыгают за спины гвардейцев | Залпы до первого удара по орудию |
| [Адептус Механикус](#адептус-механикус) | 5 | Кастелян прикрывает инфокузнеца | Изничтожители стреляют по роботу, инженер отходит | Успел ли инженер отремонтировать робота |
| [Космодесант Хаоса](#космодесант-хаоса) | 4 | Шумодесантники обстреливают пехоту в укрытии | Скауты находят стрелков для «Вихря» | Сколько бойцов подошло на две клетки |
| [Друкхари](#друкхари) | 4 | Бичеватели прыгают к «Секачу» | Пехота занимает соседние клетки и прикрывает отход машины | Число атак по машине |
| [Эльдары](#эльдары) | 4 | Жнецы обстреливают заступников издалека | Штурмовики заходят с фланга за укрытием | Сколько залпов осталось без ответа |
| [Некроны](#некроны) | 5 | Бессмертные сменяют раненых воинов | Изничтожители добивают одну группу до смены | Отряды, потерянные за два цикла лечения |
| [Орки](#орки) | 5 | Фура везёт меганобов к точке | Опустошители бьют по фуре, пехота отступает | Путь от высадки до точки |
| [Сёстры битвы](#сёстры-битвы) | 3 | Воздаятельницы ждут тяжёлую пехоту | Скауты находят засаду, пехота меняет маршрут | Сколько залпов потеряно при смене позиции |
| [Тау](#тау) | 4 | Следопыты отмечают заступников для «Кризиса» | «Вихрь» вынуждает следопытов отойти | Доля атак по отмеченной цели |
| [Тираниды](#тираниды) | 5 | Карнифекс наступает за мелкими существами | Заступники убирают заслон, изничтожители бьют по монстру | Упало ли здоровье ниже 20 до сближения |
| [Демоны Хаоса](#демоны-хаоса) | 2 | Гончие обходят пехоту к апотекарию | Одно отделение остаётся с лекарем | Сколько раз он успел вылечить бойцов |

### Астра Милитарум и соперники

| Соперник | Уровень | Угроза | Ответ | Что измерить |
|---|---|---|---|---|
| [Адептус Механикус](#адептус-механикус) | 4 | Железоходы стреляют с трёх клеток | Гвардейцы окапываются перед противотанковым орудием | Кто первым потерял бойца и кто удержал проход |
| [Космодесант Хаоса](#космодесант-хаоса) | 4 | «Носорог» подвозит берсерков | Ракетчики остаются на месте, гвардейцы закрывают проход | Сколько берсерков атакует после высадки |
| [Друкхари](#друкхари) | 4 | Бичеватели охотятся за «Химерой» | Вперёд выходит пехота, машина отходит | Изменение урона при смене цели |
| [Эльдары](#эльдары) | 5 | Огненные драконы идут к «Леман Руссу» | Гвардейцы перекрывают подходы, танк стреляет издалека | Выстрелы драконов до отхода |
| [Некроны](#некроны) | 3 | Реаниматор поддерживает воинов | Ракетчики под приказом бьют по одному отряду | Потери до реанимации |
| [Орки](#орки) | 4 | Мотоциклисты обходят охрану «Василиска» | Вторая группа гвардейцев остаётся у орудия | Пропущенные залпы и стоимость охраны |
| [Сёстры битвы](#сёстры-битвы) | 3 | Тяжёлые болтеры косят гвардейцев | «Химера» идёт первой, отпрыски обходят стрелков | Когда сёстрам понадобились мультимельты |
| [Тау](#тау) | 4 | «Кризис» идёт к скоплению пехоты | Батарея остаётся в трёх клетках, пехота расходится | Сколько бойцов задел огнемёт |
| [Тираниды](#тираниды) | 4 | Гаргульи атакуют артиллерию | Часть гвардейцев прикрывает орудие, остальные атакуют воинов-тиранидов | Перерывы в стрельбе и работе синапса |
| [Демоны Хаоса](#демоны-хаоса) | 4 | Пушка Нургла обстреливает окопы | «Василиск» отвечает с четырёх клеток, пехота расходится | Потери за выстрел с обеих сторон |

### Адептус Механикус и соперники

| Соперник | Уровень | Угроза | Ответ | Что измерить |
|---|---|---|---|---|
| [Космодесант Хаоса](#космодесант-хаоса) | 5 | Катафроны-прорывники целятся в «Носорог» | Вместо машины вперёд выходят шумодесантники | Урон до и после смены цели |
| [Друкхари](#друкхари) | 4 | Бичеватели угрожают синдерфангу | Скитарии закрывают путь, железоходы прикрывают отход | Ущерб машине и цена потерь друкхари |
| [Эльдары](#эльдары) | 5 | «Волновой змей» подвозит призрачные клинки | Катафроны стреляют по машине, скитарии отступают | Удары по машине до высадки |
| [Некроны](#некроны) | 5 | Бессмертные выбивают авангард | Кастелян под действием гимна идёт первым, железоходы стреляют издали | Пропущенные залпы бессмертных |
| [Орки](#орки) | 5 | Танкобои охотятся на «Онагр» | Перед машиной встают катафроны | Сколько раз сработал бонус против машин |
| [Сёстры битвы](#сёстры-битвы) | 5 | Воздаятельницы ждут кастеляна | Железоходы вынуждают сестёр сдвинуться до выхода робота | Урон после движения и с места |
| [Тау](#тау) | 4 | Следопыты отмечают синдерфанг | Железоходы стреляют по следопытам | Атаки по метке до гибели следопытов |
| [Тираниды](#тираниды) | 5 | Карнифекс принимает огонь катафронов | Вместо второй группы прорывников выходит синдерфанг | Когда здоровье упало ниже 20 |
| [Демоны Хаоса](#демоны-хаоса) | 4 | Гончие бегут к инфокузнецу | Драгун перекрывает фланг, инженер отходит | Пропущенные ремонты |

### Космодесант Хаоса и соперники

| Соперник | Уровень | Угроза | Ответ | Что измерить |
|---|---|---|---|---|
| [Друкхари](#друкхари) | 3 | Разорители простреливают подход к вратам | Транспорт «Яд» доставляет ведьм в обход | Уцелевшие стрелки после обхода |
| [Эльдары](#эльдары) | 4 | Жнецы меняют позицию под огнём разорителей | Разорители стоят на месте, берсерки перекрывают обход | Атаки без штрафа за движение |
| [Некроны](#некроны) | 5 | Шумодесантники пытаются уничтожить бессмертных за ход | Реаниматор отходит за воинов | Потерянные отряды до лечения |
| [Орки](#орки) | 4 | Парни прикрывают понторезов | Разорители отходят за культистов на три клетки | Число атак со штрафом за движение |
| [Сёстры битвы](#сёстры-битвы) | 4 | Берсерки атакуют воздаятельниц | «Испепелитель» прикрывает стрелков, репентии контратакуют | Уцелевшие после первого обмена ударами |
| [Тау](#тау) | 4 | «Невидимка» встречает «Носорог» | Пехота высаживается заранее под прикрытием разорителей | Выигрыш во времени и цена машины |
| [Тираниды](#тираниды) | 4 | Шумодесантники бьют по воинам-тиранидам | Гормагаунты обходят стрелков, зоантропы поддерживают синапс | Действия роя после гибели воинов |
| [Демоны Хаоса](#демоны-хаоса) | 3 | Кровавые вестники наступают вместе с героем | Культисты задерживают атаку под огнём разорителей | Потери до первого удара |

### Друкхари и соперники

| Соперник | Уровень | Угроза | Ответ | Что измерить |
|---|---|---|---|---|
| [Эльдары](#эльдары) | 4 | Баньши опережают кабалитов у врат | Транспорт «Яд» перебрасывает отряд к соседнему выходу | Ходы владения вратами и расход влияния |
| [Некроны](#некроны) | 4 | Бичеватели прыгают к ковчегу духов | Реаниматор занимает место машины впереди | Урон по машине и по монстру |
| [Орки](#орки) | 4 | Понторезы держат дистанцию в две клетки | Ведьмы на транспорте обходят парней | Запас движения и урон понторезов |
| [Сёстры битвы](#сёстры-битвы) | 3 | Тяжёлые болтеры встречают ведьм | «Яд» принимает первый удар, кабалиты добивают стрелков | Потери до сближения |
| [Тау](#тау) | 4 | «Кризис» защищает следопытов огнемётом | Кабалиты атакуют с двух сторон, транспорт увозит раненых | Потери от огнемёта и доступ к следопытам |
| [Тираниды](#тираниды) | 5 | Карнифекс идёт на бичевателей | Друкхари обходят монстра и атакуют источник синапса | Убийства за налёт и потерянные клетки |
| [Демоны Хаоса](#демоны-хаоса) | 2 | Гончие преследуют кабалитов | «Яд» преграждает путь, ведьмы контратакуют | Смогли ли кабалиты отойти без потерь |

### Эльдары и соперники

| Соперник | Уровень | Угроза | Ответ | Что измерить |
|---|---|---|---|---|
| [Некроны](#некроны) | 6 | Огненная призма стреляет с трёх клеток | Ковчег «Судный день» отвечает из-за спин воинов | Выстрелы до смены позиции |
| [Орки](#орки) | 5 | Фура идёт к жнецам | Драконы атакуют транспорт, жнецы отходят | Сколько меганобов дошло до жнецов |
| [Сёстры битвы](#сёстры-битвы) | 5 | «Волновой змей» подвозит призрачные клинки | Воздаятельницы бьют по машине, репентии ждут высадки | Потери при высадке и контроль точки через ход |
| [Тау](#тау) | 4 | «Невидимка» перекрывает подход | Баньши атакуют вблизи под прикрытием жнецов | Потери от стрельбы и в ближнем бою |
| [Тираниды](#тираниды) | 5 | Карнифекс теснит стражников | Стражники отходят, драконы стреляют в упор | Здоровье монстра при первой атаке |
| [Демоны Хаоса](#демоны-хаоса) | 4 | Розовые ужасы удерживают проход | Баньши вступают в бой под прикрытием жнецов | Потери с учётом синих ужасов |

### Некроны и соперники

| Соперник | Уровень | Угроза | Ответ | Что измерить |
|---|---|---|---|---|
| [Орки](#орки) | 5 | Понторезы пытаются добить воинов до лечения | Бессмертные принимают первый залп, реаниматор остаётся сзади | Потери отрядов и доход влияния |
| [Сёстры битвы](#сёстры-битвы) | 5 | Воздаятельницы целятся в ковчег духов | Вперёд выходят бессмертные | Какая часть урона превышает здоровье бойца |
| [Тау](#тау) | 4 | Следопыты готовят атаку на реаниматора | Уничтожители стреляют по следопытам, воины прикрывают отход | Восстановленное здоровье за два хода |
| [Тираниды](#тираниды) | 5 | Карнифекс штурмует проход | Уничтожители бьют по нему, бессмертные по мелким существам | Здоровье монстра перед ударом |
| [Демоны Хаоса](#демоны-хаоса) | 7 | Великий нечистый удерживает центр | Ковчег прикрывает воинов, которые идут ко второй точке | Сумма ходов владения обеими точками |

### Орки и соперники

| Соперник | Уровень | Угроза | Ответ | Что измерить |
|---|---|---|---|---|
| [Сёстры битвы](#сёстры-битвы) | 5 | Меганобы идут за парнями | Тяжёлые болтеры бьют по парням, мультимельты по меганобам | Потери на каждого дошедшего меганоба |
| [Тау](#тау) | 4 | Мотоциклисты обходят следопытов | Команда прорыва закрывает подступ, воины Огня отмечают цель | Добрались ли орки до стрелков |
| [Тираниды](#тираниды) | 4 | Рой втягивает парней в долгий бой | Понторезы целятся в воинов-тиранидов, термаганты расходятся | Доход влияния и биомасса на замену потерь |
| [Демоны Хаоса](#демоны-хаоса) | 4 | Понторезы держат проход | Пушка Нургла вынуждает их двигаться, гончие обходят | Залпы с бонусом точности и расход влияния |

### Сёстры битвы и соперники

| Соперник | Уровень | Угроза | Ответ | Что измерить |
|---|---|---|---|---|
| [Тау](#тау) | 4 | «Кризис» сближается с сёстрами | Воздаятельницы остаются за «Испепелителем» | Залпы до первого удара огнемётом |
| [Тираниды](#тираниды) | 5 | Гормагаунты прикрывают карнифекса | Тяжёлые болтеры бьют по рою, мультимельты ждут монстра | Здоровье монстра к началу ближнего боя |
| [Демоны Хаоса](#демоны-хаоса) | 4 | Розовые ужасы разделяются под огнём | Сёстры сравнивают добивание с обходом серафимами | Число атак до освобождения прохода |

### Тау и соперники

| Соперник | Уровень | Угроза | Ответ | Что измерить |
|---|---|---|---|---|
| [Тираниды](#тираниды) | 4 | Стражи Улья стреляют из-за роя | Следопыты отмечают стражей, «Кризис» перехватывает гормагаунтов | Ход гибели первого стража и доступ к стрелкам |
| [Демоны Хаоса](#демоны-хаоса) | 4 | Пушка Тзинча целится в «Кризис» | Тау поочерёдно выставляют воинов Огня и боевой костюм | Точность по обеим целям при равной дистанции |

### Тираниды и соперники

| Соперник | Уровень | Угроза | Ответ | Что измерить |
|---|---|---|---|---|
| [Демоны Хаоса](#демоны-хаоса) | 5 | Гончие обходят рой и атакуют воинов-тиранидов | Зоантропы поддерживают синапс, стражи Улья бьют по гончим | Пропущенные действия после гибели воинов |

## 2. Расчёты и термины для тестов

**Три решения перед первой партией**

1. Запишите ход первого полноценного залпа нового отряда. Технология, постройка, обучение и путь до фронта занимают разное время. Особенно показательны боевой костюм «Кризис» на уровень 4, меганоб на уровень 5 и терминатор на уровень 7.
2. При оценке живучести разделяйте броню, защитные черты и сохранение огневой мощи. Общая черта Hero в AIO лишилась ванильного снижения урона. Техника и монстры получают разные штрафы точности. Важно, сколько ответных атак отряд успевает провести.
3. Для демонов снимайте баланс ресурсов перед появлением второго героя и после него. Штрафы реализованы через скрытые черты. Отдельно проверяйте конкуренцию богов на территории и защиту Тзинча.

Далее идут методика расчётов, характеристики и сведения для проверки баланса. Внутренние имена в этих разделах сохранены, чтобы их можно было сопоставить с файлами мода. В списках отрядов выше используются названия из русской версии игры.

**Данные** — значения XML и прямые ссылки между объектами. **Роль в бою**, планы и оценки — выводы из этих данных. **Тест** обозначает вопрос к движку или гипотезу о балансе. У каждой фракции после списка найма раскрывается таблица боевых профилей и список врождённых черт. В техническом списке указано последнее звено ID и явный ранг в скобках. Наличие маркера не означает, что выполнены все условия его эффекта.

- **уровень 0** означает отсутствие прямого требования исследования. T в таблице найма — минимальный по обычным маршрутам максимум двух позиций, для здания и для его действия найма. Это ориентир по дереву. Стартовый отряд может появиться раньше. Повторный найм уникального героя зависит от ограничения Unique. DLC, задания, зависимости исследований и настройки партии проверяются отдельно.
- После стрелки дано исследование в действии найма. Совпадающее с требованием одноимённого здания имя не повторяется. В скобках у более позднего пути указан его T. В таблице зданий в скобках показан отличающийся ID исследования. строительство уровень 4 относится к постройке дополнительной очереди.
- **P** — объём работы очереди в цене и базовая производительность в выходе здания. **R** — реквизиции, **E** — энергия, **F** — пища, **O** — руда, **I** — влияние, **B** — биомасса. В цене справа от косой черты стоит содержание за ход. Выход зданий валовой. Лимит населения не заполняет рабочие места автоматически.
- В профиле **5×3 · 8 · 8 · 3** означает пять моделей по 3 HP, броню 8, мораль 8 и движение 3 до черт. Б/Д — точность ближнего и дальнего боя, далее базовые meleeAttacks и strengthDamage. **Boltgun·2 (2×1.5/1)** — дальность 2, две атаки по 1,5 с пробитием 1 из файла оружия. Это параметры одного экземпляра до точности, численности, эффектов и ограничений цели. Отсутствие цифр означает, что компактная запись неприменима или поля не заданы явно.
- **CrackShot·уровень 4/4** — исследование на уровень 4, базовая перезарядка 4. Знак вопроса у требования означает отсутствие обычной позиции. В списке соседствуют активные, пассивные и ранговые действия. Часть зависит от конкретного режима, метки, уровня или слота. Прочерк означает отсутствие записи в выборке. Стоимости способностей приведены до масштабирования и скидок.

## 3. Доходы, расходы и бой

### Когда расширяться

У всех 11 штабов AIO лояльность выросла с +6 до +17. В мод Chaos Demons тоже +17. Исследования у штабов AIO остались +6. База штрафа в `шаблоны игры/настройки городов.xml` равна −6 за следующий город. По ванильной подсказке `Attributes/LoyaltyHint` положительный пункт даёт +1% выхода, отрицательный отнимает 2%, нижняя граница −50%.

| Городов | Только штаб и штраф в ванили | Только штаб и штраф в AIO | Изменение AIO при добавлении города |
|---|---|---|---|
| 1 | +6 → +6% | +17 → +17% | — |
| 2 | 0 → 0% | +11 → +11% | −6 процентных пунктов |
| 3 | −6 → −12% | +5 → +5% | −6 пунктов |
| 4 | −12 → −24% | −1 → −2% | −7 пунктов |

**Расчёт.** При суммарном базовом выходе старых городов 100 единиц одного ресурса переход с двух на три отнимает 6 единиц за ход. Новому городу нужно больше 6 / 1,05 ≈ 5,71 базовой единицы для компенсации по этому ресурсу. Расходы на основателя, защиту и содержание увеличат срок окупаемости. Подставляйте фактическую лояльность каждого города с населением, особенностями фракции и сложностью. У Space Marines один заряд deployCity, у Тау важны повторы зданий, у Tyranids меняется сам штраф.

**Производство.** При постоянных P6 отряд P42 занимает семь тактов, при P12 — четыре с округлением вверх. Переход на P12 может потребовать P48 строительства, двух рабочих и двух слотов. Если очередь простаивает из-за сырья, ускорение само по себе ничего не даёт. В журнале разделяйте ожидание ресурса, свободной очереди и доставку.

### Цена следующего города

Базовые расходы действия, без цены самого основателя и потери его помощи на фронте. Изменения от числа городов, скорости и технологий сверять в интерфейсе. Время замены — первый прямой T повторного найма.

| Фракция | Источник | Расходы | Что ограничивает экспансию |
|---|---|---|---|
| Space Marines | deployCity | Один заряд | Экономическая зона крепостей |
| Astra Militarum | TechpriestEnginseer уровень 3 | 20F 20O 40I | Потеря ремонта и возможности ставить укрепления |
| Adeptus Mechanicus | CyberneticaDatasmith уровень 5 | 15E 15F 15O 40I | Долгий путь к замене стартового инженера |
| Chaos Space Marines | культист Хаоса уровень 0 | 40F 40O 80I | ChaosRising уровень 3 уменьшает три статьи на 50% |
| Drukhari и Eldar | RaiderFortress и WebwayRedoubt | 30F 30O 60I | Свои WebwayGate удаляются при основании, включено costScalesWithCities |
| Necrons | CanoptekSpyder или Reanimator уровень 3 | 15E 15O 30I | Обязательная клетка NecronTomb |
| Orks | Mek уровень 2 | 15E 15F 15O 40I | Соперничество с содержанием армии за I |
| Sisters of Battle | Hospitaller или TechpriestEnginseerSisterOfBattle уровень 3 | 20R 20E 40I | Выбор между лечением, ремонтом и ростом |
| Тау | BuilderDrone уровень 3 | 15E 15F 15O 40I | Расход сразу четырёх ресурсов |
| Tyranids | Malanthrope уровень 2 | 30B 30I | Восполнение носителя синапса |
| Chaos Daemons | культист Хаоса уровень 0 | 80O 80I | Два здания богов вместе стоят 100O |

### Что меняет исход размена

| Активная черта | Настройка | Практический вывод |
|---|---|---|
| Hero | У AIO только `duplicateTypeCost mul="1.0"`. Ванильный блок `heroDamageReduction add="0.5"` отсутствует | Проверять личную защиту героя, стоимость второго экземпляра снимать в интерфейсе |
| техника | При HP строго ниже 0,33 доли максимума `accuracy mul="-0.33"` | Перевести под порог до ответного огня. При ровно трети условие ещё ложно |
| монстр | Ниже 0,5 HP `accuracy mul="-0.5"` | У Carnifex с базовыми 40 HP граница проходит между 20 и 19 HP |
| техника | В этом файле только ограничение перевозки | У ParagonWarsuit нельзя выводить штраф техника из внешнего вида |
| Daemon, Демоны Хаоса/GreaterDaemon | Нижние границы одного поля invulnerableDamageReduction равны 0,33 и 0,50 | При обеих чертах сильнейшая граница 0,50. Складывать их до 0,83 оснований нет |

По Attributes/AccuracyDescription один пункт точности соответствует примерно 8,3 процентного пункта попадания. Ниже 66% морали Shaken даёт −17% точности и +17% получаемого урона, ниже 33% Broken задаёт −33% и +33%. По LevelDescription каждый уровень после первого добавляет 5% HP и урона, 10% морали. Это отдельные причины уравнивать опыт и мораль контрольных групп.

**Чувствительность к пробитию.** Для оценки только брони возьмём долю проходящего урона ≈ 1 − min(10, max(0, броня − пробитие)) / 12 по округлённым значениям подсказок. У терминатор 20 суммарных HP и броня 10. Условный запас до других защит равен 120 при пробитии 0, 40 при 4 и 24 при 8. У TerminatorArmour отдельно задан минимум 0,33 неуязвимости. Такая оценка не учитывает потери моделей, избыточный урон, укрытие, мораль и точность. Её нельзя превращать в рейтинг силы.

### Как сравнивать заказы

В таблице найма **такты** — округлённое вверх отношение цены P к производству указанного здания, в порядке путей слева. **За 5 ходов** — цена отряда плюс пять списаний его содержания. Отсчёт с выпуска. Например, у Tactical получается 40R + 5 × 2R = 50R. Если до первой атаки пять ходов пути, этот бюджет уже потрачен. Для замеченного противника сравнивайте время его подхода с суммой ожидания технологии, стройки, найма и пути. Параллельные работы учитывайте по самой длинной ветке. Если ответ опаздывает, берите доступный заслон.

**Два состава в каждой главе** — независимые заказы сверх стартовых войск. В строке приведены минимальный общий T, последовательность внутри каждой очереди и такты в скобках. Время группы — максимум сумм по очередям при одновременном запуске готовых зданий. Стоимость каждой новой очереди учтена один раз. После цены стройки указаны работники и слоты дополнительных очередей. Пример для одного строительство P6 без запаса производства и без переноса остатка. Постройка P36 займёт 6 тактов. Если она открывает заказ P42 при P6, первая замена выйдет через 13 тактов, при готовом здании через 7.

**Остаток за ход** = выход штаб, одного строительство и перечисленных производственных зданий минус их содержание, стартовая армия и новый состав. Считаем, что все живы, город уже основан, все места заняты и второй город не заложен. Это единая смета для сравнения. Отдельно добавьте местность, лояльность, расход населения, прочие постройки, действия, черты, задания и скидки. Если основатель израсходован, верните его содержание. Баланс после выпуска не гарантирует, что хватит запаса оплатить заказы. Для расчёта ожидания делите недостачу на фактический чистый доход до покупки и округляйте вверх. При нулевом или отрицательном доходе сначала меняйте хозяйство.

### Семь контрольных целей

Это условные цели для выбора профиля атаки. Обозначение П8 означает пехоту с бронёй 8. Числа в шести столбцах от П2 до М10 — условная оценка снятых HP за одну атаку. Для укрепления дана доля его HP в процентах.

| П2 | П6 | П8 | П10 | Т6 | М10 | У10 |
|---|---|---|---|---|---|---|
| Рой 10×2 | Линия 5×3 | Тяжёлая пехота 5×4 | Элита 3×8 | техника 1×24 | Монстр 1×48 без техника | укрепление 1×96 |

Расчёт для полного отряда без движения. Берём один профиль из таблицы вооружения, для Б — ближний бой, для цифры — стрельбу на указанной дальности. У боевой костюм «Кризис» взят MissilePod, у Tyrannofex только RuptureCannon, у остальных первый подходящий профиль. Множитель перед названием оружия в подробной таблице — XML count. Для ближнего боя в выборке взяты meleeAttacks и сила с прямой прибавкой оружия. Два одинаковых оружия посчитаны дважды как проверяемое допущение.

1. Расчётное число попаданий = число бойцов × count × атаки × min(1, точность / 12).
2. На попадание берём меньшую из двух величин — HP одной свежей модели и урон с поправкой на броню из предыдущего раздела. Умножаем на число попаданий и ограничиваем общим запасом HP цели. **П8/P42** — оценка по П8 × 42 / P заказа до округления. Большая величина выгоднее по загрузке очереди при одинаковой скорости.
3. Включены TwinLinked (+2 точности), Tesla (×1,5 атак), Haywire (+3 урона и минимум 100 пробития только для Т6 и У10). Остальные черты, метки богов, сменные режимы, ауры, защита кроме брони, площадь, ответный огонь и добивание повреждённых моделей исключены. Так отделяем профиль от способностей. В частности, проверьте нижнюю границу урона Gauss на толстых целях и фактическую обработку дробных атак Tesla.
4. Пример для Retributor против П8 — 4 × 1 × 8/12 × min(4, 6) ≈ 10,7. У Heavy Bolter при той же цене 4 × 3 × 8/12 × 2 × (1 − 6/12) = 8. Против П2 у первого теряется четыре единицы на попадание. Результат меняется на 5,3 против 16.

**Граница вывода.** Это индекс для сопоставления, без вероятностного расчёта потерь. Если цель ещё вне дальности, вклад за ход равен нулю. тяжёлое оружие после движения даёт −50% точности при отсутствии летательный аппарат, укрепление, неутомимость, медленное, но уверенное наступление и техника. Например, при движении разоритель оценка по П8 падает с 8 до 4, у тёмный жнец есть медленное, но уверенное наступление. Для проверки реальной ценности повторите бой на три хода и отдельно отметьте моменты потери каждой модели.

## Сравнения и протокол тестов

### Когда отложить последний заказ

Сравнение поздних заказов при **одной готовой очереди каждого указанного типа**. Такты для серии включают округление каждого заказа отдельно. HP здесь базовые, до черт и опыта. Для обоих вариантов в бюджет включены наём и пять ходов содержания каждого отряда. Сроки исследования в сравнение не входят. Если более ранний состав уже воюет, отдельно считайте его накопленные потери и захваченные ресурсы.

| Фракция | Последний заказ против альтернативы | Такты | Вывод для партии |
|---|---|---|---|
| Space Marines | Thunderhawk против двух Stormraven, 200R 200E против 150R 150E за пять ходов | 7 против 10 | Две машины дают 72 HP против 40 и два маршрута. Первый Stormraven готов через 5. Проверяйте Thunderhawk там, где важен один плотный рейс и огонь с трёх клеток |
| Astra Militarum | Baneblade против трёх Leman Russ, по 300O | 6 против 12 | 110 HP и броня 9 на одной клетке против 126 HP и брони 8 на трёх. Для удержания двух проходов начинайте выпуск Russ раньше. Для единственного пролома проверьте ремонт Baneblade до следующего залпа |
| Adeptus Mechanicus | KnightCrusader против двух ArmigerHelverin, по 150E 150O | 6 против 10 | 72 HP против 112, броня 8 против 6. При высоком пробитии ценность разницы брони падает. Рыцаря проверяйте в узком проходе с выходом на stomp |
| Chaos Space Marines | GreaterBrassScorpion против двух Forgefiend и Maulerfiend, по 300O | 6 против 12 | Первого Forgefiend можно поставить за 4 такта. Если заслон уже развалился, ждать единую машину опасно. Если проход узок, проверить, сколько ходов Scorpion совмещает огонь и давление в контакте |
| Drukhari | Tantalus уровень 9 против двух Ravager, по 200O | 5 против 8 | 60 HP против 48. Для боя с двух клеток сравнить две PulseDisintegrator с шестью DisintegratorCannon. Повторить с грузом и на одной клетке дистанции, отдельно проверить десять SplinterRifleArray |
| Eldar | Scorpion против трёх FirePrism, по 300O | 6 против 12 | 92 HP против 108. У Scorpion второй путь через AdvancedInfantry, который оставляет очередь техники свободной. У призм сравните LinkedFire с независимым огнём на разных участках |
| Necrons | Seraptek против двух Obelisk, по 200E 200O | 6 против 10 | 72 HP против 128 при меньшей броне у Seraptek. Его преимущество проверяйте по тяжёлой цели с трёх клеток. Для пассивного занятия двух точек сначала испытайте пару без объединения |
| Orks | GargantuanSquiggoth против трёх меганоб, 150F 100O 50I против 135F 90O 45I | 5 против 12 | Доплата за 120 HP вместо 72 и перевозку. Броня 6 вместо 10, есть порог монстра. Если невозможно подойти без потери половины HP, проверяйте разнесённые группы |
| Sisters of Battle | CerastusKnightLancer против двух ParagonWarsuit, по 300R | 6 против 10 | Разные очереди. У рыцаря 72 HP и дальность 3 у копья. У пары 64 HP, броня 10 и четыре модели. Если AdvancedVehicles занята, две группы можно выпустить без остановки техники |
| Тау | TigerShark против двух RVarnaBattlesuit, 240E 160O против 200E 200O | 6 против 10 | При равной цене найма за пять ходов авиация переносит 40 единиц расходов с руды на энергию. Берите её для переброски. В позиционном бою сравните 72 HP с 96 и проверьте ответное ПВО |
| Tyranids | ScythedHierodule против трёх Carnifex, по 300B | 4 против 12 | Разные очереди. LateGameUnits даёт P18. При наличии 240B выгодно быстро занять одну клетку со 100 HP. При нехватке биомассы первый Carnifex за 80B готов за те же 4 такта |
| Chaos Daemons | LordOfSkulls против двух Heldrake, по 150E 150O | 6 против 10 | 120 HP против 72 до черт. При разнесённых целях два летуна позволяют атаковать независимо. У LordOfSkulls отдельно проверить доступность warpIn и warpOut и защиту при подходе под огнём |

### Какие решения проверять первыми

**Гипотезы о силе.** Признак перекоса — повторяемый выигрыш в выполнении задачи при сопоставимом бюджете с учётом срока выхода и доступного ответа. Отдельно проверяйте армию, которая уже стоит на карте, и путь к этой армии с первого хода.

| Выбор | Основание для подозрения | Контроль и условие пересмотра |
|---|---|---|
| боевой костюм «Кризис» уровень 4 против ранней пехоты | 24 HP, броня 8, ракеты с двух клеток, огнемёт в упор | Развести уровень 4 и уровень 5 с дронами. Если преимущество появляется только с дроном, сначала проверять его |
| меганоб уровень 5 против FlashGitz | При той же цене найма и P42 получает броню 10, но меньше суммарных HP и дальность 1 | Считать ходы до контакта, потери на подходе и содержание транспорта. На открытой карте лишний залп FlashGitz может решить бой |
| терминатор против повторного набора Tactical | При одинаковом расходе 40R нужны дополнительно 40E, ещё 12 единиц работы и поздняя очередь. У обоих базовая дальность 2 и сходная запись стрелкового оружия | Сравнить удержание точки против пробития 1 и 8, затем учесть стоимость десанта. Проверить вклад PowerFist отдельно |
| Immortal против двух Warrior | Больше брони при том же расходе E. Меньше клеток для полного залпа | Сравнить в проходе и на открытой местности, учитывать лечение каждой группы |
| Carnifex против Tyrannofex | Два тела по 40 HP против одного с бронёй 10 и RuptureCannon | Сравнить общий урон за три хода до контакта и после него. Отмечать время ниже половины HP |
| ParagonWarsuit против трёх BattleSister | Одинаковые 120R и 6R за ход. P54 против P108. Две модели против пятнадцати | Проверить урон по броне и удержание трёх точек. Записать, сколько моделей теряется за один удар |
| GreatUncleanOne уровень 9 против тяжёлой машины | 59 × 1,4 = 82,6 HP до округления, дополнительное восстановление 4 и минимум неуязвимости 0,50 | Сравнить фокус и распределённый урон. Проверить, нужен ли второй великий демон для удержания второй точки |

**Узкие применения.** Дорогая лояльность у CSM и мод Chaos Demons занимает два слота и требует 4E за ход, зато даёт +10 лояльности и очередь культистов. При положительной лояльности сравните с ресурсным зданием. При отрицательной пересчитайте выгоду по всем работающим зданиям. Для орудийная установка «Тайдволл» измеряйте число выстрелов до ухода фронта. Для ранней специализации на ПВО отдельно фиксируйте, была ли у противника вообще доступна авиация. Нулевой результат в одной из этих ситуаций не доказывает бесполезность объекта.

### Когда пересматривать баланс

**Первая серия.** Приоритет внутри фракции у NoiseMarine против разоритель и Rubric, Trueborn против Ravager, Pathfinder против двух костюмов, FlashGitz против Tankbusta. Здесь есть риск, что дорогая специализация проиграет более универсальному заказу даже на своей целевой группе. Начните со спокойной позиции, затем повторите после движения, с одной потерянной моделью у многомодельных отрядов и с учётом цены первой очереди. Меняйте только один фактор за повтор.

**Правило отбора для следующей итерации.** Предлагаемый минимум для предварительного сигнала — три разных карты (открытая местность, проход, обход через укрытие), на каждой по две партии со сменой сторон. Сравнить контроль центральной точки за пять ходов после первого контакта, потерянные P и ресурсы по отдельности, ход прибытия замены. Сохранять и неистраченный остаток бюджета. Не приравнивать 1E к 1I. Внутри одной фракции дайте обоим вариантам одинаковый запас по каждому ресурсу, между фракциями фиксируйте одинаковые настройки и время развития.

- Если кандидат в пяти из шести партий удерживает точку дольше при не большей потере P и успевает раньше штатного ответа, повторите серию на новых картах с заранее подготовленным ответом. Шесть партий годятся только для отбора гипотез.
- Если преимущество исчезло при готовом ответе, проверяйте очереди, стоимость технологии и время доставки. Если оно осталось только под одной аурой или с дроном, изолируйте усиление. Если сохраняется без поддержки, сравните базовый профиль и цену найма.
- Для подозрительно слабого заказа сначала создайте благоприятную задачу. Примеры — Scourge против техника у ворот, Breacher Тау у края прохода, FireDragon после доставки. Повторите с ближайшим конкурентом. Если выигрыш в своей задаче обходится дороже следующего пополнения и не меняет контроль точки, разберите стоимость и доступность этой роли.

### Что нельзя установить по файлам

Для проверки механики используйте сохранение до действия, одинаковые уровни и предметы, фиксированные технологии, мораль, укрытие, ориентацию фронта и состояние движения. Для сравнения стратегий берите одинаковые семена и меняйте стороны. Отключите посторонние моды, зафиксируйте DLC, скорость, сложность, задания, размер карты и плотность нейтралов. На разных сложностях в WorldParameters есть разные модификаторы лояльности и уровня.

| Приоритет | Опыт | Что записать |
|---|---|---|
| P0 | Пушка Тзинча с небесным огнём и отдельная система наведения на авиацию. Стреляйте по наземной цели, затем по самолёту, боевому костюму, антигравитационной машине и летающему мотоциклу с двух клеток | Сравните точность с базовым значением. Отдельно запишите попадания по каждому виду цели, без движения и смены режима оружия |
| P0 | Демоны Хаоса. Нанимайте от одного до четырёх Великих демонов, затем повторите опыт с герольдами. Проводите опыт вне территории бога и без скидок. После каждого найма убирайте последний отряд | Записывайте содержание каждого отряда и общий расход энергии. Проверяйте перерасчёт на следующий ход, присутствие союзника поблизости и сочетание разных типов демонов |
| P0 | Поле Кхорна. Поставьте кровавого вестника, союзную и вражескую демонессу, союзного космодесантника Хаоса, отряд третьей фракции и осквернённое здание. Повторите на поле короны | Записывайте число атак, мораль до и после хода, доступность создания поля и содержание до и после осквернения реального пространства |
| P0 | Владыка перемен до и после изучения защитной ауры. Проверьте расстояния в пять и шесть клеток, два попадания подряд, смену хода, выход из области действия и гибель источника ауры | Отдельно запишите виды защиты, значок щита, перезарядку, полученный урон и длительность эффекта. Сначала проведите опыт вне территории Тзинча |
| P0 | Божественная защита сестёр битвы до применения и после движения. Проверьте стрельбу, ближний бой и вражеские способности | Запишите пределы защиты, точность и движение, доступность собственных действий и сброс эффекта в начале следующего хода |
| P0 | Тау. Установите маскировку и трассирующие боеприпасы на боевой костюм «Кризис», затем добавьте улучшенное наведение. Повторите с одним маркерным маяком и двумя залпами подряд | Запишите занятые слоты, доступность повторного действия, свечение цели и метку после каждого попадания. Повторите опыт с сетевым маркерным маяком |
| P1 | Сравнить техника, техника, монстр на соседних значениях HP у порога. Сравнить героя без предметов и с личной защитой | Точность, модели, броня, все виды защиты и урон. Разделить падение точности и потерю модели |
| P1 | Space Marines и Astra. Высадка у маяка и вдали. Приказ до движения, после и на границе радиуса | Очки действия и движение, число получателей и фактическая цена при двух размерах армии |
| P1 | AdMech и Eldar. PowerSurge на пустой клетке, штабе и двух работающих зданиях. Отдельно два FirePrism рядом и врозь | Производство и доход каждый ход, завершённые заказы, стоимость связанного выстрела в действиях и урон по двум типам целей |
| P1 | CSM и Drukhari. Проверить метку, врождённую метку, Fearless, Infiltrate. Высадить стрелков и бойцов ближнего боя из Raider | Доступность каждой иконы, фактически полученная черта, сохранение движения, доступ к TwinLinked и срок |
| P1 | Necrons и Orks. Ремонт до и после выстрела на уровень 2, уровень 7, уровень 9. У орков сравнить бой без убийства, добивание и три хода без боя | Очки действия, восстановленные модели, расходы I, доход I и O, ранг Waaagh, лояльность |
| P1 | Tyranids. Переход через границу синапса с Override и без. Проверить доступ Trygon и Tyrannofex с профильной веткой на уровень 8 и после уровень 9 | Мораль, доступность действий, требуемые технологии, дальность до и после адаптации |
| P2 | Три варианта расширения на одной карте. Повторить с ИИ на каждой стороне | Ход города, чистый прирост ресурсов, занятость, первый выход на фронт, применение доступных способностей ИИ |

**Карточка партии.** Заполнять отдельно для каждой стороны. Для случайных эффектов хранить число наблюдений и разброс. Одинаковая последовательность из одного сохранения может воспроизводить один и тот же случайный исход.

| Версия и настройки | Сторона, карта, ход | Изменённый фактор | До | После действия | Через ход | Итог боя и цена замены |
|---|---|---|---|---|---|---|
| SHA, моды, DLC, скорость, сложность | Фракция, игрок/ИИ, семя, позиция | Один эффект или вариант развития | Ресурсы, действия, HP, модели, мораль | Получатели, урон, расход, статусы | Содержание, лечение, остаток эффекта | Контроль точки, потери, ход прибытия замены |

## Источники и границы анализа

[Правила проекта](../Documentation/README.md) · [Загрузка слоёв и расширений](../Documentation/ENGINE.md). Пути ниже даны относительно World в базе и Data/World в модах. Полный файл старшего слоя заменяет младший. Расширения дополняют его. В выбранных каталогах World учтено наличие 34 файлов .xml.ext, патчей .xml.patch нет. Расширения касаются общих определений, включая оружие. В профилях приведены базовые числа, без симуляции десериализации движком.

1. В Factions/&lt;ID&gt;.xml взять startingUnits и ресурсы. Для AIO внутреннее имя фракции берите из пути к XML, например SpaceMarines для Космодесанта или SistersOfBattle для Сестёр битвы. Для демонов использовать Демоны Хаоса. Проверить Cities/&lt;ID&gt;.xml и постройки/&lt;ID&gt;/штаб.xml.
2. Из постройки/&lt;ID&gt;/строительство.xml пройти по constructBuilding к действиям produceUnit. Сопоставить requiredUpgrade с исследования/&lt;ID&gt; и position, проверить enabled, visible и дочерние условия. В сводке **160** записей строительства с обычной позицией или без требования, **347** путей найма, **329** пар «фракция и тип отряда». Сюда входят 281 позиция AIO и 48 мод Chaos Demons. Один тип может иметь несколько очередей. Для KastelanRobot нужен путь отряды/Neutral/KastelanRobot.xml.
3. В отряды искать group, безусловные базовые modifiers, weapons, actions и traits. Для отсутствующих полей использованы стандартные значения шаблоны игры/настройки типов отрядов.xml. В оружие сверять target, modifiers, traits и настройки экземпляра. Показаны слоты без явного enabled="0". В бою профили могут быть взаимоисключающими. Отключённые действия, обычное перемещение, базовая атака и часть общих действий не перечисляются. У мод Chaos Demons создание полей, перенос, щит и соперничество описаны в тексте.
4. После действия идти по полному имени addTrait или addFeature. Например, у воин Огня это черты/Тау/отмеченная цель.xml, у Владыка перемен — черты/Демоны Хаоса/DaemonicRivalry/Владыка перемен.xml. Для поля Кхорн путь проходит через эффекты поля/Демоны Хаоса/WarpTerritory/Кхорн.xml к трём одноимённым и связанным чертам.
5. Для локализации проверять Core/Languages/English и Russian, включая вложенные ссылки. В мод Chaos Demons отряды.xml для каждого языка найдены целевые ключи 79 прямых ссылок вида отряды/… в строках Демоны Хаоса. В частности, «Лэндрейдер» ведёт к Космодесант Хаоса/«Лэндрейдер» Хаоса, а призванный синий ужас к Демоны Хаоса/синий ужас. Отображение в клиенте и полнота перевода остальных категорий требуют отдельной проверки.

**Граница охвата.** Таблицы посвящены обычному найму. Отсутствие в них не означает удаление из игры. У TempestusAquilon, KnightDestrier, ChaosBiker, SwoopingHawk, OphydianDestroyer, Stompa, DeathCultAssassin и Neurolictor обычный маршрут из строительство в этом срезе не найден. Не включайте их в гарантированный план теста. Проверяйте отдельно задания, события и внешние пакеты. Суффикс 1 сам по себе ничего не говорит о доступности, что видно на Wyche1, KrootHound1 и CanoptekScarab1.
