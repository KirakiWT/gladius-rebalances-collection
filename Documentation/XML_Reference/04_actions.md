# 04. Действия (`<actions>`)

Блок `actions` есть у юнитов (739 файлов), зданий (157), городов, фракций, предметов. Тег — тип действия, например `attack`, `produceUnit`, `genericUnitAbility`. Тип определяет логику (она в движке), атрибуты и блоки — параметры. 300 типов перечислены в `10_actions_catalog.md`.

## Где встречаются типы действий (по образцам V/A/D)

Тип действия допустим там, где для него есть образец. Обозначение в скобках — источники. Для `unit` список слишком длинный: см. `10_actions_catalog.md`.

- **Здание (`building`)**: `produceUnit` (VAD), `constructBuilding` (VAD), `acquireTile` (VAD), `clearTile` (VAD), `rapidRise` (VA), `reclaimUnit` (VA), `constructFeature` (VA).
- **Город (`city`)**: `tactic` (VA), `asuryaniArrivals` (VA), `riteOfChange` (VD), `riteOfPestilence` (VD), `riteOfBlood` (VD), `riteOfUnholyPleasure` (VD), `transcendentBliss` (V).
- **Фракция (`faction`)**: `installSupportSystem` (VA), `doctrina` (VAD), `tactic` (VA), `genericPlayerAbility` (VAD), `soulHunger` (VA), `litanyOfTheElectromancer` (VA), `canticle` (V), `activateWebwayGate` (VA), `webwayRedoubt` (VA), `orbitalScan` (VA), `powerSurge` (VA), `markOfNurgle` (VAD), `markOfKhorne` (VAD), `markOfSlaanesh` (VAD), `markOfTzeentch` (VAD), `purchaseOre` (VA), `purchaseEnergy` (VA), `deployCity` (VA), `deployFortress` (VA), `deployAquilaMacroCannon` (VA), `orbitalBombardment` (VA), `iconOfVengeance` (VA), `iconOfWrath` (VA), `iconOfDespair` (VA), `iconOfExcess` (VA), `iconOfFlame` (VA), `archonsInspection` (VA), `webwayArtillery` (VA), `convertWildlife` (VA), `forTheGreaterGood` (VA), `purchaseResearch` (VA), `purchaseFood` (VA), `purchasePopulation` (VA), `subvertCity` (V).
- **Предмет (`item`, только V)**: `genericUnitAbility` (V), `poweredBolas` (V), `blindGrenade` (V), `forbiddenKnowledge` (V), `blightGrenade` (V), `combatStimulant` (V), `dimensionalKey` (V), `jokaeroDigitalWeapon` (V), `uncreatorGauntlet` (V), `stunGrenade` (V), `laurelsOfCommand` (V), `mediPack` (V), `faolchusWing` (V), `temporaryShield` (V).

Вывод по образцам: `genericUnitAbility` в зданиях, городах и фракциях ни в V, ни в A не встречается; в `building`/`city`/`faction` стоят свои типы. Использование `genericUnitAbility` вне юнита и предмета — «нет образца» (см. `../AI_RULES.md`, п. 3). Фракционные знаки (`markOf…`) и обряды (`riteOf…`) имеют образцы в V.

## Служебные действия юнита

`attack`, `move`, `die`, `idle` присутствуют у каждого юнита и задают анимации и звуки через `<model><action …/></model>` (образец `V:Units/Tau/Ethereal.xml`). Пути анимаций и звуков брать только из существующих образцов; ресурсы в `Video` не создавать и не править.

## Общие атрибуты способностей

По данным `10_actions_catalog.md`: `name` (ключ локализации), `icon`, `cooldown`, `consumedActionPoints`, `consumedMovement`, `requiredActionPoints`, `requiredMovement`, `requiredUpgrade`, `passive`, `rank`/`rankMax`, `elite`, `enabled`, `visible`, `useConditionsForVisiblity` (так, с опечаткой, в самих данных), `weaponSlotName`, `psychicPower`.

## Пассивные способности

`passive="1"` — применяется без нажатия кнопки. Образец ауры: `V:Units/Tyranids/Zoanthrope.xml:88` — `genericUnitAbility passive="1"` → `beginTargets/selfTarget/areas/area` → модификатор `addTrait`.

Условия запуска пассивки по ходу задаются блоком `perTurnProcessUseConditions` (образец `A:Units/ChaosSpaceMarines/KhorneBerzerker.xml:122`, носитель — `quantumShielding`). Тест пользователя в игре:
- пассивка в конце хода с `cooldown="1"` срабатывала раз в два хода;
- без `cooldown` она срабатывала лишь при перемещении;
- попытки `cooldown add=-1` и условия `notMovedThisTurn` проблему не решили.
См. `14_tested_patterns.md`.

## Перезарядка

`cooldown="N"`, а также `sharedCooldowns` — общая перезарядка нескольких способностей (дочерние `<action>`), условия `cooldownAction`/`noCooldownAction` (см. `03`). Эффект `cooldown` (`add`/`mul`/`max`) меняет перезарядку.

## Порядок объявления

В `unit` блок `<actions>` идёт после `<modifiers>`, `<strategyModifiers>` и модели. Порядок способностей внутри `actions` влияет на порядок кнопок; для способностей с рангами при повышении уровня порядок относительно служебных `shop`/`levelUp` проверялся лишь на уровне предположения (не подтверждено игрой).

## Движковые типы и ограничения

- `jumpPack`, `daJump`, `webwayTravel`, `dimensionalCorridor`, `warpJumpGenerator` — встроенная логика перемещений. Пользовательский фильтр цели у `warpJumpGenerator` не ограничивал выбор клеток; `dimensionalCorridor` отработал при метке назначения трейтом (опыт пользователя).
- `useWeapon` выбирает цель-юнита, на пустую клетку не наводится (опыт пользователя).
- `shop`, `levelUp` — служебные действия героя; их содержимое определяет игра.
- Если нужного поведения нет ни у одного типа действия с образцом — это «нет образца»: сообщить, не придумывать тег (см. `../AI_RULES.md`).
