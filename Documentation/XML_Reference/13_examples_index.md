# Указатель образцов: задача → где смотреть

> Сгенерировано `Documentation/tools/build_catalogs.py` (2026-12-01, HEAD `323f454`). Вручную не править. Пояснения — в `tools/gloss.json`. Правила — `../DOC_RULES.md`.

Путь и номер строки могут измениться после правок. Ищите пример по фрагменту из колонки «Что искать». Образцами правильности считаются только `V` и `A`; `D` и `S` показывают состояние модов, но не доказывают конструкцию.

| Нужно | Что искать | Образец |
|---|---|---|
| Аура вокруг носителя: юниты в радиусе получают трейт (пассивка) | `name="Tyranids/SynapseCreature"` | `V:Units/Tyranids/Zoanthrope.xml:88` |
| Область «без центральной клетки» (`excludeRadius="0"`) | `excludeRadius="0"` | `V:Units/Tyranids/Zoanthrope.xml:109` |
| Цикл `removeFeature` → `addFeature` на клетке (обновление Feature) | `<removeFeature` | `V:Units/Tyranids/Malanthrope.xml:154` |
| Призыв юнита случайным выбором + временный трейт-призыв | `<randomEffects` | `V:Units/ChaosSpaceMarines/MasterOfPossession.xml:263` |
| Трейт-призыв, который удаляет юнита при снятии | `onTraitRemovedModifiers` | `V:Traits/Summon.xml:15` |
| Запуск способности эффектом `processUse` | `processUse` | `V:Traits/ChaosSpaceMarines/Possession.xml:33` |
| Пассивка с `perTurnProcessUseConditions` и `cooldown` | `name="ChaosSpaceMarines/BloodRage"` | `A:Units/ChaosSpaceMarines/KhorneBerzerker.xml:122` |
| Условие `unitsInRange` (соседи) | `<unitsInRange` | `V:Traits/Tyranids/InstinctiveFire.xml:7` |
| Условие `unitsInRange` с большим радиусом (`range="999"`, `count="0"`) | `<unitsInRange` | `V:Traits/Tyranids/SynapticBacklash.xml:24` |
| Трейт по рангам (`rankMax`, `addMin/addMax`) | `addMin` | `V:Traits/SistersOfBattle/SaintlyBlessings.xml:12` |
| Способность с рангом (`rank`, `rankMax`) — выдаёт трейт союзникам | `name="SistersOfBattle/SaintlyBlessings"` | `V:Units/SistersOfBattle/SaintCelestine.xml:253` |
| Периодический трейт (`perTurnModifiers endure="0"`) | `perTurnModifiers` | `V:Traits/Tau/AutomatedRepairSystem.xml:3` |
| Трейт со складыванием (`stacking="1"`) | `stacking` | `V:Traits/AdeptusMechanicus/RadSaturation.xml:4` |
| Дальний телепорт `daJump` | `<daJump` | `V:Units/Orks/Weirdboy.xml:183` |
| Прыжок `jumpPack` с `endTargets` | `<jumpPack` | `V:Units/ChaosSpaceMarines/WarpTalon.xml:97` |
| Производство юнита и технология-условие в здании | `<produceUnit` | `V:Buildings/Tau/Aircraft.xml:36` |
| Технология (upgrade): позиция, иконка, требования | `<requiredUpgrades` | `V:Upgrades/Tau/Ethereal.xml:3` |
| Юнит целиком: модель, оружие, модификаторы, действия, трейты | `<unit` | `V:Units/Tau/Ethereal.xml:2` |
| Оружие: эффекты, цель, трейты | `<target` | `V:Weapons/Boltgun.xml:17` |
| Feature с областью и модификаторами | `<areas` | `A:Features/FermentationPool.xml:10` |
| Фракция: ресурсы, музыка, стартовые юниты | `<faction` | `V:Factions/Tau.xml:2` |
| Расширение базового файла `.xml.ext` (трейт) | `<trait` | `D:Traits/ChaosSpaceMarines/PrinceOfChaos.xml.ext:2` |
| Расширение базового файла `.xml.ext` (оружие, добавление трейта) | `<trait` | `D:Weapons/HeavyStubber.xml.ext:3` |
| Расширение списка стаи нейтралов `.xml.ext` | `<pack` | `S:Blueprints/WorldGenerator/Wildlife.xml.ext:3` |
| Значения юнита по умолчанию (`defaultModifiers`) | `<defaultModifiers` | `V:Blueprints/UnitTypeManager.xml:3` |

Обозначения: `V` — `ORIGINAL VANILLA FILES/World/`; `A` — `Faction Reworks All-In-One Fixed + Eradication Integrated/Data/World/`; `D` — `Chaos Demons Faction Rework [FRAIO Integration]/Data/World/`; `S` — `Faction Reworks - Suppressive Neutrals Addon/Data/World/`.
