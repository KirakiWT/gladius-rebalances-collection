# Аудит лишних трейтов и морали

Сравнение Faction Reworks (+ Chaos Demons) с ванильными файлами репозитория. Только статический разбор: игра не запускалась. Ничего не исправлено, отметьте, что убрать.

Границы: считались постоянные трейты юнитов и оружия, записанного в самом юните. Оружие из предметов и эффекты движка могли не учитываться.

## 1. Трейты, которые вероятно ничего не дают

`Relentless` и `SlowAndPurposeful` читаются только трейтами оружия `HeavyWeapon` и `Ordnance`. Без такого оружия они бесполезны, но занимают строку в карточке.

| Что | Юниты | Предложение |
|---|---|---|
| `Relentless` без тяжёлого/артиллерийского оружия, добавлен модом (30) | ChaosSpaceMarines/ChaosTerminator, ChaosSpaceMarines/DaemonPrince, Drukhari/Cronos, Drukhari/Reaver, Drukhari/Talos, Eldar/FarseerSkyrunner, Eldar/ShiningSpear, Necrons/CanoptekReanimator, Necrons/TranscendentCtan, Neutral/CatachanDevil, Orks/Deffkopta, SpaceMarines/AssaultTerminator, SpaceMarines/ScoutBiker, SpaceMarines/Terminator, Tau/Commander, Tau/CrisisBattlesuit, Tau/GunDrone, Tau/ReconDrone, Tau/ShieldedMissileDrone, Tau/StealthBattlesuit, Tyranids/Carnifex, Tyranids/Exocrine, Tyranids/Harpy, Tyranids/Haruspex, Tyranids/HiveCrone, Tyranids/HiveTyrant, Tyranids/Tervigon, Tyranids/Trygon, Tyranids/Tyrannocyte, Tyranids/Tyrannofex | убрать после проверки оружия из предметов |
| то же, есть и в ванили (2) | AdeptusMechanicus/KataphronDestroyer, Tau/GhostkeelBattlesuit | на ваш выбор |
| `Relentless` на технике (штраф и так не действует на `Vehicle`) | Tau/RiptideBattlesuit, Tau/RVarnaBattlesuit, Tau/Stormsurge | убрать |
| `SlowAndPurposeful` без такого оружия | Orks/Meganob | проверить |
| `Smash` без оружия ближнего боя в файле юнита | Neutral/Pariah, Tyranids/Tyrannofex | проверить |
| Дубль `Skimmer` | SpaceMarines/PrimarisRepulsorExecutioner | убрать один |
| `armourbane` с маленькой буквы, такого файла трейта нет | Neutral/Psychneuein | проверить имя |

## 2. Подозрительные трейты, меняющие механику

| Юниты | Что не так | Предложение |
|---|---|---|
| Orks/FlashGitz, Orks/Tankbusta | `HeavyWeapon` стоит на самом юните, а это трейт оружия: штраф -50% точности после движения действует на все атаки, включая ближний бой | убрать с юнита, при нужде повесить на оружие |
| Orks/KillaKan, SistersOfBattle/ParagonWarsuit | `Vehicle` заменён на `Vehicle1`: нет штрафа точности при низком здоровье и на них не действует противотехническое оружие | вернуть `Vehicle`, если это не задумано |
| AdMech/SicarianInfiltrator | чужой `Eldar/BattleFocus` (действие не тратит движение) | убрать или сделать свой трейт |
| Eldar/HowlingBanshee | чужой `Drukhari/Dodge` (-33% урона в ближнем бою) | переименовать в свой или убрать |
| SpaceMarines/Scout | чужой `AstraMilitarum/ShootSharpAndScarper` | то же |
| Neutral/Poxwalker, NeophyteHybrid, KrootHound, VespidStingwing | трейты игровых фракций (`MarkOfNurgle`, `ForestStalker`, `NanitesInRange`) | проверить, нужны ли нейтралам |
| Necrons/TranscendentCtan | убраны `MonstrousCreature` и `CtanNecrodermis`, добавлен `Relentless` | проверить, задумано ли |

`AstraMilitarum/BlocksConstruction` на чужих постройках выглядит как намеренное техническое использование и в список не включён.

## 3. Мораль

`moraleLossFactor` складывается: `Fearless` -0.67, `Zealot` -0.67, `Stubborn`, `AndTheyShallKnowNoFear`, `Steadfast` по -0.33. Сумма -1.0 и ниже должна означать полный иммунитет к потере морали.

### Базовая мораль, изменённая модом
| Юниты | Ваниль → мод |
|---|---|
| AdeptusMechanicus: IronstriderBallistarius, SkorpiusDunerider, SydonianDragoon | 10 → 8 |
| AstraMilitarum: AttilanRoughRider, TempestusAquilon, TempestusScion | 6 → 8 |
| ChaosSpaceMarines: NoiseMarine | 8 → 10 |
| Necrons: Deathmark, FlayedOne, TombBlade, Warrior | 12 → 10 |
| Neutral: LordOfSkulls | 10 → 12 |
| SistersOfBattle: Castigator, Exorcist, Immolator, Mortifier, Zephyrim | 10 → 8 |

### Трейты и навыки
| Где | Изменение | Замечание |
|---|---|---|
| Tau/Ethereal | `Stubborn` + добавленный `Fearless` = -1.0 | вероятно полный иммунитет; убрать один |
| `ChaosSpaceMarines/LeaderInRange`, Drukhari `GraveLotus`/`Hypex`/`Painbringer`, `Steadfast`, `DutyAndHonour!` | новые источники -0.25…-0.33 | проверить, не складываются ли с `Fearless`/`Zealot` |
| CSM: KhorneBerzerker, PlagueMarine, RubricMarine, ChaosSpawn | убран `Fearless` | Берсерки без бесстрашия выглядят странно |
| Drukhari `PowerFromPain`, Eldar `KhaineAwakened` | убрано -0.67 потери морали | проверить описания |
| `SpaceMarines/ValiantDefendersOfMankind` | новый: +33% макс. морали | поверх `AndTheyShallKnowNoFear` |
| `LastStand` | убрано +10% макс. морали | |
| `SistersOfBattle/SisterSuperior` + `SisterSuperior2` | было +2 за одну технологию, стало +1 и +1 | у техники с базой 8 вместо 10 мораль ниже ванильной, пока не изучены обе технологии |
| `Necrons/CosmicTerror+` | новый: -4 морали | |
| `Tau/BreakComposure` | -2…-6 → -1…-3 | |
| `AdeptusMechanicus/IncantationOfTheIronSoul` | -5…-50% → -3…-30% потери морали | |
| `ChaosSpaceMarines/QuicksilverThrone` | +33% потери морали | трейт нигде не подключён |
| Necrons/Cryptek | снятие морали -4…-12 → -4…-6 | |
| AstraMilitarum/LordCommissar | +3…+9 → +3 | |
| SistersOfBattle/Canoness, Eldar/FarseerSkyrunner | убрано восстановление морали | проверить, заменено ли чем-то |
| Drukhari/Haemonculus, Succubus; Chaos Daemons SlaaneshHerald, InfernalEnrapturess; Tau/KrootShaper; Necrons/Deceiver+ | новые эффекты на мораль | проверить общий баланс |

## 4. Мусор в файлах (на игру, вероятно, не влияет)

- Дубли: `Traits/X.xml` и `Traits/SpaceMarines/X.xml` для AssaultDoctrine, BolterDrill, LastStand, LastStandDoctrine, MachineEmpathy (+1, +2), TacticalDoctrine, TheFleshIsWeak. Часть копий различается, поэтому перед удалением нужно выбрать рабочую.
- Трейты, на которые не нашлось ни одной ссылки по имени (60), кандидаты на удаление после ручной проверки: `AdeptusMechanicus/AntiInfantryandMonsterAdmech`, `AdeptusMechanicus/AntiInfantryandMonsterAdmechHigh`, `AdeptusMechanicus/AntiTankAdmechHigh`, `AdeptusMechanicus/VehicleDefensivUpgrade`, `AdeptusMechanicus/VehicleDefensivUpgrade2`, `AdeptusMechanicus/VehicleOffensivUpgrade`, `AdeptusMechanicus/VehicleOffensivUpgrade2`, `AstraMilitarum/HeroesProductionEdict`, `AstraMilitarum/ImperialCommand`, `AstraMilitarum/MoreSoldiers!Guard`, `Bomb1`, `ChaosDaemons_MT/Belakor/BetrayingShades/Tier10`, `ChaosDaemons_MT/Belakor/BetrayingShades/Tier3`, `ChaosDaemons_MT/Belakor/BetrayingShades/Tier4`, `ChaosDaemons_MT/Belakor/BetrayingShades/Tier7`, `ChaosDaemons_MT/Belakor/Death`, `ChaosDaemons_MT/CultistSacrifice/CultistSacrifice`, `ChaosDaemons_MT/CultistSacrifice/Khorne`, `ChaosDaemons_MT/CultistSacrifice/Nurgle`, `ChaosDaemons_MT/CultistSacrifice/Slaanesh`, `ChaosDaemons_MT/CultistSacrifice/Tzeentch`, `ChaosDaemons_MT/Discipline`, `ChaosDaemons_MT/DreadMarshalKhorne`, `ChaosDaemons_MT/DreadMarshalNurgle`, `ChaosDaemons_MT/DreadMarshalSlaanesh`, `ChaosDaemons_MT/DreadMarshalTzeentch`, `ChaosDaemons_MT/DreadMarshalUndivided`, `ChaosDaemons_MT/QuestorDread`, `ChaosDaemons_MT/ShadowLegion/Khorne`, `ChaosDaemons_MT/ShadowLegion/Nurgle`, `ChaosDaemons_MT/ShadowLegion/Slaanesh`, `ChaosDaemons_MT/ShadowLegion/Tzeentch`, `ChaosDaemons_MT/ShadowLegion/Undivided`, `ChaosDaemons_MT/SkullFeast`, `ChaosDaemons_MT/WarpTerritory/CityMarkOrder`, `ChaosSpaceMarines/QuicksilverThrone`, `Eldar/AsuryaniArchitects`, `Hero1`, `LastStandDoctrine`, `Necrons/ArmourHunter`, `Necrons/MultiThreatEliminator2`, `Necrons/SupportingFire`, `Neutral/ScintillatingLegionShield`, `Orks/EndlessHorde`, `Reinforcements_MT/TransportAIBuff`, `SistersOfBattle/InfantryOffensivUpgrade`, `SistersOfBattle/MartyredArsenal`, `SistersOfBattle/MiraculousIntervention1`, `SistersOfBattle/WondrousProduction`, `SpaceMarines/AgainstBigTargets`, `SpaceMarines/Gathering`, `SpaceMarines/Gathering2`, `SpaceMarines/Gathering3`, `SpaceMarines/Gathering4`, `SpaceMarines/MachineEmpathy1`, `SpaceMarines/MachineEmpathy2`, `Tau/EtherealWill`, `Tau/InfantryUpgrade`, `Tau/TheGreaterGood`, `Tau/VehicleUpgrade`.
