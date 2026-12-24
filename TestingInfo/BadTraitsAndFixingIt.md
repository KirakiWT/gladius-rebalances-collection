# Аудит лишних трейтов и морали

Сравнение Faction Reworks (+ Chaos Demons) с ванильными файлами репозитория. Только статический разбор: игра не запускалась. Ничего не исправлено, отметьте, что убрать.

Названия даны как в русской локализации, в скобках системное имя. Если перевода нет, оставлено только системное имя.

Границы: считались постоянные трейты юнитов и оружия, записанного в самом юните. Оружие из предметов и эффекты движка могли не учитываться.

## 1. Трейты, которые вероятно ничего не дают

Безжалостный (`Relentless`) и Медленный и целеустремленный (`SlowAndPurposeful`) читаются только трейтами оружия Тяжёлый (`HeavyWeapon`) и Артиллерия (`Ordnance`). Без такого оружия они бесполезны, но занимают строку в карточке.

| Что | Юниты | Предложение |
|---|---|---|
| Безжалостный (`Relentless`) без тяжёлого/артиллерийского оружия, добавлен модом (30) | список 1.1 ниже | **исправлено** (убран) |
| то же, есть и в ванили (2) | список 1.2 ниже | **исправлено** (убран) |
| Безжалостный (`Relentless`) на технике (штраф и так не действует на Техника (`Vehicle`)) | БСК XV104 Быстрина (`Tau/RiptideBattlesuit`), БСК XV107 Р'Варна (`Tau/RVarnaBattlesuit`), Команда в АСК KV128 Нагон (`Tau/Stormsurge`) | убрать |
| Медленный и целеустремленный (`SlowAndPurposeful`) без такого оружия | Меганоб (`Orks/Meganob`) | проверить |
| Разгром (`Smash`) без оружия ближнего боя в файле юнита | Мятежные псайкеры (`Neutral/Pariah`), Тиранофекс (`Tyranids/Tyrannofex`) | проверить |
| Дубль трейта Скиммер (`Skimmer`) | «Репульсор Палач» примарисов (`SpaceMarines/PrimarisRepulsorExecutioner`) | убрать один |
| `armourbane` с маленькой буквы, такого файла трейта нет | Психнойены (`Neutral/Psychneuein`) | проверить имя |

### 1.1. «Безжалостный» добавлен модом и ничего не даёт — исправлено

- **Космодесант Хаоса** (`ChaosSpaceMarines/…`): Терминаторы Хаоса (`ChaosTerminator`), Князь демонов (`DaemonPrince`)
- **Друкари** (`Drukhari/…`): Кронос (`Cronos`), Разбойники (`Reaver`), Талос (`Talos`)
- **Эльдар** (`Eldar/…`): Провидец Оседлавший ветер (`FarseerSkyrunner`), Сияющие Копья (`ShiningSpear`)
- **Некроны** (`Necrons/…`): Каноптековый реаниматор (`CanoptekReanimator`), Трансцендентный К'тан (`TranscendentCtan`)
- **Нейтралы** (`Neutral/…`): Катачанский дьявол (`CatachanDevil`)
- **Орки** (`Orks/…`): Смертолёт (`Deffkopta`)
- **Космодесант** (`SpaceMarines/…`): Штурмовые терминаторы (`AssaultTerminator`), Скауты-мотоциклисты (`ScoutBiker`), Терминаторы (`Terminator`)
- **Тау** (`Tau/…`): Командующий (`Commander`), Команда в БСК XV8 «Кризис» (`CrisisBattlesuit`), Дроны-стрелки MV1 (`GunDrone`), Дроны-разведчики MB3 (`ReconDrone`), Экранированные ракетные дроны MV84 (`ShieldedMissileDrone`), Команда в БСК XV25 Невидимка (`StealthBattlesuit`)
- **Тираниды** (`Tyranids/…`): Карнифекс (`Carnifex`), Экзокрин (`Exocrine`), Гарпия (`Harpy`), Гаруспик (`Haruspex`), Карга (`HiveCrone`), Тиран Улья (Синапс) (`HiveTyrant`), Тервигон (Синапс) (`Tervigon`), Тригон (`Trygon`), Тираноцит (`Tyrannocyte`), Тиранофекс (`Tyrannofex`)

### 1.2. То же, но трейт есть и в ванили — исправлено

- **Адептус Механикус** (`AdeptusMechanicus/…`): Катафроны-уничтожители (`KataphronDestroyer`)
- **Тау** (`Tau/…`): Команда в БСК XV95 Фантом (`GhostkeelBattlesuit`)

## 2. Подозрительные трейты, меняющие механику

| Юниты | Что не так | Предложение |
|---|---|---|
| Понторезы (`Orks/FlashGitz`), Танкобои (`Orks/Tankbusta`) | Тяжёлый (`HeavyWeapon`) стоит на самом юните, а это трейт оружия: штраф -50% точности после движения действует на все атаки, включая ближний бой | убрать с юнита, при нужде повесить на оружие |
| Банки-убийцы (`Orks/KillaKan`), Шагоход «Парагон» (`SistersOfBattle/ParagonWarsuit`) | трейт «Техника» (`Vehicle`) заменён на одноимённый `Vehicle1`: нет штрафа точности при низком здоровье и на них не действует противотехническое оружие | вернуть `Vehicle`, если это не задумано |
| Сикарийские разведчики (`AdeptusMechanicus/SicarianInfiltrator`) | чужой трейт Боевой фокус (`Eldar/BattleFocus`) (действие не тратит движение) | убрать или сделать свой трейт |
| Воющие Баньши (`Eldar/HowlingBanshee`) | чужой трейт Уворотливость (`Drukhari/Dodge`) (-33% урона в ближнем бою) | переименовать в свой или убрать |
| Скауты (`SpaceMarines/Scout`) | чужой трейт Пристрели и сматывайся (`AstraMilitarum/ShootSharpAndScarper`) | то же |
| **Нейтралы:** Чумоброды (`Neutral/Poxwalker`), Гибриды-неофиты (`NeophyteHybrid`), Дикие гончие круутов (`KrootHound`), Дикие веспиды (`VespidStingwing`) | трейты игровых фракций (Знак Нургла (`MarkOfNurgle`), Лесной охотник (`ForestStalker`), Наниты в радиусе (`NanitesInRange`)) | проверить, нужны ли нейтралам |
| Трансцендентный К'тан (`Necrons/TranscendentCtan`) | убраны Монструозное создание (`MonstrousCreature`) и Некродермис К'Тан (`CtanNecrodermis`), добавлен трейт Безжалостный (`Relentless`) | проверить, задумано ли |

`AstraMilitarum/BlocksConstruction` на чужих постройках выглядит как намеренное техническое использование и в список не включён.

## 3. Мораль

`moraleLossFactor` складывается: Бесстрашие (`Fearless`) -0.67, Фанатик (`Zealot`) -0.67, Упрямый (`Stubborn`), И они не будут знать страха (`AndTheyShallKnowNoFear`), Стойкость (`Steadfast`) по -0.33. Сумма -1.0 и ниже должна означать полный иммунитет к потере морали.

### Базовая мораль, изменённая модом
| Юниты | Ваниль → мод |
|---|---|
| **Адептус Механикус:** Железоходы-баллистарии (`IronstriderBallistarius`), Скорпиус Дюноходец (`SkorpiusDunerider`), Сидонский драгун (`SydonianDragoon`) | 10 → 8 |
| **Астра Милитарум:** Аттиланские объездчики (`AttilanRoughRider`), Аквилоны Темпестус (`TempestusAquilon`), Отпрыски Темпестус (`TempestusScion`) | 6 → 8 |
| **Космодесант Хаоса:** Шумодесантники (`NoiseMarine`) | 8 → 10 |
| **Некроны:** Смертоуказатели (`Deathmark`), Освежёванные (`FlayedOne`), Могильный клинок (`TombBlade`), Воины Некронов (`Warrior`) | 12 → 10 |
| **Нейтралы:** Владыка Черепов (`LordOfSkulls`) | 10 → 12 |
| **Адепта Сороритас:** Каратели (`Castigator`), Экзорцист (`Exorcist`), Испепелитель (`Immolator`), Умертвитель (`Mortifier`), Зефирим (`Zephyrim`) | 10 → 8 |

### Трейты и навыки
| Где | Изменение | Замечание |
|---|---|---|
| Эфирный (`Tau/Ethereal`) | Упрямый (`Stubborn`) + добавленный трейт Бесстрашие (`Fearless`) = -1.0 | вероятно полный иммунитет; убрать один |
| Чемпион Хаоса поблизости (`ChaosSpaceMarines/LeaderInRange`), Друкари: Могильный лотос (`GraveLotus`), Гипекс (`Hypex`), Болеприноситель (`Painbringer`), Стойкость (`Steadfast`), Приказ: долг и честь! (`DutyAndHonour!`) | новые источники -0.25…-0.33 | проверить, не складываются ли с Бесстрашие (`Fearless`)/Фанатик (`Zealot`) |
| **Космодесант Хаоса:** Берсерки Кхорна (`KhorneBerzerker`), Чумные десантники (`PlagueMarine`), Рубриканты (`RubricMarine`), Отродье Хаоса (`ChaosSpawn`) | убран трейт Бесстрашие (`Fearless`) | Берсерки без бесстрашия выглядят странно |
| Боль приносит силу (`PowerFromPain`) (Друкари), Пробуждение Кхейна (`KhaineAwakened`) (Эльдар) | убрано -0.67 потери морали | проверить описания |
| Доблестные защитники человечества (`SpaceMarines/ValiantDefendersOfMankind`) | новый: +33% макс. морали | поверх И они не будут знать страха (`AndTheyShallKnowNoFear`) |
| Последний бой (`LastStand`) | убрано +10% макс. морали | |
| Сестра-настоятельница 1 / 2 (`SistersOfBattle/SisterSuperior`) + Сестра-настоятельница 2 / 2 (`SisterSuperior2`) | было +2 за одну технологию, стало +1 и +1 | у техники с базой 8 вместо 10 мораль ниже ванильной, пока не изучены обе технологии |
| Космический ужас (`Necrons/CosmicTerror+`) | новый: -4 морали | |
| Слом самообладания (`Tau/BreakComposure`) | -2…-6 → -1…-3 | |
| Заклинание железной души (`AdeptusMechanicus/IncantationOfTheIronSoul`) | -5…-50% → -3…-30% потери морали | |
| Ртутный трон (`ChaosSpaceMarines/QuicksilverThrone`) | +33% потери морали | трейт нигде не подключён |
| Криптек (`Necrons/Cryptek`) | снятие морали -4…-12 → -4…-6 | |
| Лорд-комиссар (`AstraMilitarum/LordCommissar`) | +3…+9 → +3 | |
| Канонисса (`SistersOfBattle/Canoness`), Провидец Оседлавший ветер (`Eldar/FarseerSkyrunner`) | убрано восстановление морали | проверить, заменено ли чем-то |
| Гемункул (`Drukhari/Haemonculus`), Суккуб (`Succubus`); Вестница Слаанеш (`SlaaneshHerald`), Адская пленительница (`InfernalEnrapturess`); Шейпер крутов (`Tau/KrootShaper`); Осколок Мепет'рана, Обманщик (`Necrons/Deceiver+`) | новые эффекты на мораль | проверить общий баланс |

## 4. Мусор в файлах (на игру, вероятно, не влияет)

- Дубли: `Traits/X.xml` и `Traits/SpaceMarines/X.xml` для: Базовая доктрина: штурмовая доктрина (`AssaultDoctrine`), Продвинутая доктрина: стремительный удар (`BolterDrill`), Последний бой (`LastStand`), `LastStandDoctrine`, Продвинутая доктрина: бронированный кулак (`MachineEmpathy`), Базовая доктрина: тактическая доктрина (`TacticalDoctrine`), Продвинутая доктрина: доктрина стойкой обороны (`TheFleshIsWeak`) (у `MachineEmpathy` также варианты 1 и 2). Часть копий различается, поэтому перед удалением нужно выбрать рабочую.
- Трейты, на которые не нашлось ни одной ссылки по имени (60), кандидаты на удаление после ручной проверки: Противопехотное оружие (`AdeptusMechanicus/AntiInfantryandMonsterAdmech`), Мощное противопехотное оружие (`AdeptusMechanicus/AntiInfantryandMonsterAdmechHigh`), Мощное противотанковое оружие (`AdeptusMechanicus/AntiTankAdmechHigh`), Улучшенное обслуживание техники (`AdeptusMechanicus/VehicleDefensivUpgrade`), Экспертное обслуживание техники (`AdeptusMechanicus/VehicleDefensivUpgrade2`), Улучшенная подготовка техники (`AdeptusMechanicus/VehicleOffensivUpgrade`), Экспертная подготовка техники (`AdeptusMechanicus/VehicleOffensivUpgrade2`), Героическая доктрина (`AstraMilitarum/HeroesProductionEdict`), Имперское командование (`AstraMilitarum/ImperialCommand`), Больше солдат! (`AstraMilitarum/MoreSoldiers!Guard`), Бомба (`Bomb1`), `ChaosDaemons_MT/Belakor/BetrayingShades/Tier10`, `ChaosDaemons_MT/Belakor/BetrayingShades/Tier3`, `ChaosDaemons_MT/Belakor/BetrayingShades/Tier4`, `ChaosDaemons_MT/Belakor/BetrayingShades/Tier7`, Первый принц Хаоса (`ChaosDaemons_MT/Belakor/Death`), Жертвование культистов (`ChaosDaemons_MT/CultistSacrifice/CultistSacrifice`), Жертвование культистов (`ChaosDaemons_MT/CultistSacrifice/Khorne`), Жертвование культистов (`ChaosDaemons_MT/CultistSacrifice/Nurgle`), Жертвование культистов (`ChaosDaemons_MT/CultistSacrifice/Slaanesh`), Жертвование культистов (`ChaosDaemons_MT/CultistSacrifice/Tzeentch`), Дисциплина (`ChaosDaemons_MT/Discipline`), Грозный маршал (`ChaosDaemons_MT/DreadMarshalKhorne`), Грозный маршал (`ChaosDaemons_MT/DreadMarshalNurgle`), Грозный маршал (`ChaosDaemons_MT/DreadMarshalSlaanesh`), Грозный маршал (`ChaosDaemons_MT/DreadMarshalTzeentch`), Грозный маршал (`ChaosDaemons_MT/DreadMarshalUndivided`), Ужас квестора (`ChaosDaemons_MT/QuestorDread`), Теневой легион (`ChaosDaemons_MT/ShadowLegion/Khorne`), Теневой легион (`ChaosDaemons_MT/ShadowLegion/Nurgle`), Теневой легион (`ChaosDaemons_MT/ShadowLegion/Slaanesh`), Теневой легион (`ChaosDaemons_MT/ShadowLegion/Tzeentch`), Теневой легион (`ChaosDaemons_MT/ShadowLegion/Undivided`), `ChaosDaemons_MT/SkullFeast`, `ChaosDaemons_MT/WarpTerritory/CityMarkOrder`, Ртутный трон (`ChaosSpaceMarines/QuicksilverThrone`), `Eldar/AsuryaniArchitects`, Герой (`Hero1`), `LastStandDoctrine`, Охотник на броню (`Necrons/ArmourHunter`), `Necrons/MultiThreatEliminator2`, `Necrons/SupportingFire`, Мерцающий легион: Щит (`Neutral/ScintillatingLegionShield`), Бесконечная орда (`Orks/EndlessHorde`), `Reinforcements_MT/TransportAIBuff`, `SistersOfBattle/InfantryOffensivUpgrade`, Арсенал мучеников (`SistersOfBattle/MartyredArsenal`), `SistersOfBattle/MiraculousIntervention1`, `SistersOfBattle/WondrousProduction`, Против крупных целей (`SpaceMarines/AgainstBigTargets`), Сбор (`SpaceMarines/Gathering`), Сбор (`SpaceMarines/Gathering2`), Сбор (`SpaceMarines/Gathering3`), Сбор (`SpaceMarines/Gathering4`), `SpaceMarines/MachineEmpathy1`, `SpaceMarines/MachineEmpathy2`, Воля Эфирного (`Tau/EtherealWill`), Улучшенная подготовка пехоты (`Tau/InfantryUpgrade`), Для Высшего Блага (`Tau/TheGreaterGood`), Улучшенная подготовка техники (`Tau/VehicleUpgrade`).
