# Указатель образцов: задача → где смотреть

> Сгенерировано `Documentation/tools/build_catalogs.py` (2026-11-30, HEAD `fe7850c`). Вручную не править. Пояснения — в `tools/gloss.json`. Правила — `../DOC_RULES.md`.

Строки проверены при сборке. Номер строки может сместиться после правок файла — искать по ключевой строке. Образцами правильности считаются только `V` и `A`; `D` и `S` показывают состояние модов, но не доказывают конструкцию.

| Нужно | Образец |
|---|---|
| Аура вокруг носителя: юниты в радиусе получают трейт (пассивка) | `V:Units/Tyranids/Zoanthrope.xml:88` |
| Область «без центральной клетки» (`excludeRadius="0"`) | `V:Units/Tyranids/Zoanthrope.xml:109` |
| Цикл `removeFeature` → `addFeature` на клетке (обновление Feature) | `V:Units/Tyranids/Malanthrope.xml:154` |
| Призыв юнита случайным выбором + временный трейт-призыв | `V:Units/ChaosSpaceMarines/MasterOfPossession.xml:263` |
| Трейт-призыв, который удаляет юнита при снятии | `V:Traits/Summon.xml:15` |
| Запуск способности эффектом `processUse` | `V:Traits/ChaosSpaceMarines/Possession.xml:33` |
| Пассивка с `perTurnProcessUseConditions` и `cooldown` | `A:Units/ChaosSpaceMarines/KhorneBerzerker.xml:122` |
| Условие `unitsInRange` (соседи) | `V:Traits/Tyranids/InstinctiveFire.xml:7` |
| Условие `unitsInRange` с большим радиусом (`range="999"`, `count="0"`) | `V:Traits/Tyranids/SynapticBacklash.xml:24` |
| Трейт по рангам (`rankMax`, `addMin/addMax`) | `V:Traits/SistersOfBattle/SaintlyBlessings.xml:12` |
| Способность с рангом (`rank`, `rankMax`) — выдаёт трейт союзникам | `V:Units/SistersOfBattle/SaintCelestine.xml:253` |
| Периодический трейт (`perTurnModifiers endure="0"`) | `V:Traits/Tau/AutomatedRepairSystem.xml:3` |
| Трейт со складыванием (`stacking="1"`) | `V:Traits/AdeptusMechanicus/RadSaturation.xml:4` |
| Дальний телепорт `daJump` | `V:Units/Orks/Weirdboy.xml:183` |
| Прыжок `jumpPack` с `endTargets` | `V:Units/ChaosSpaceMarines/WarpTalon.xml:97` |
| Производство юнита и технология-условие в здании | `V:Buildings/Tau/Aircraft.xml:36` |
| Технология (upgrade): позиция, иконка, требования | `V:Upgrades/Tau/Ethereal.xml:3` |
| Юнит целиком: модель, оружие, модификаторы, действия, трейты | `V:Units/Tau/Ethereal.xml:2` |
| Оружие: эффекты, цель, трейты | `V:Weapons/Boltgun.xml:17` |
| Feature с областью и модификаторами | `A:Features/FermentationPool.xml:10` |
| Фракция: ресурсы, музыка, стартовые юниты | `V:Factions/Tau.xml:2` |
| Расширение базового файла `.xml.ext` (трейт) | `D:Traits/ChaosSpaceMarines/PrinceOfChaos.xml.ext:2` |
| Расширение базового файла `.xml.ext` (оружие, добавление трейта) | `D:Weapons/HeavyStubber.xml.ext:3` |
| Расширение списка стаи нейтралов `.xml.ext` | `S:Blueprints/WorldGenerator/Wildlife.xml.ext:3` |
| Значения юнита по умолчанию (`defaultModifiers`) | `V:Blueprints/UnitTypeManager.xml:3` |

Обозначения: `V` — `ORIGINAL VANILLA FILES/World/`; `A` — `Faction Reworks All-In-One Fixed + Eradication Integrated/Data/World/`; `D` — `Chaos Demons Faction Rework [FRAIO Integration]/Data/World/`; `S` — `Faction Reworks - Suppressive Neutrals Addon/Data/World/`.
