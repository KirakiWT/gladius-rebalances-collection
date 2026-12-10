# Actions

Tags select registered action implementations. Actions can be standalone blueprints or children of `actions`. Common Action/UnitAction fields are omitted. See the [guide](../ENGINE.md) for action wiring.

Each group lists tags with the same fields. `—` = no extra fields. `*` = developer reference lists no shipped example. Documented tags can be used without a shipped example. For details, see the official reference. Types: `bool`, `str`, `int`, `num`, `xml` (structured child).

`beginOnDisappear:bool`

acquireTile, activate, activateWebwayGate, aegisHarness*, aggressionOverride, agile, ammoRunt, ancientEvil,
archonsInspection, armoriumCherub*, attack, auraOfDiscipline, auraOfFear, awakenTheMachine, beaconOfFaith,
bigBoss, blessingsOfTheOmnissiah, blightGrenade, blindGrenade, bloodDancer, bloodyCrusade, bolsterDefences,
bondingKnifeRitual, boonOfMutation, breakComposure, bringItDown, bustHeads, calmOfTides, canticlesOfWrath,
catalyst, catechismOfRepugnance, channelMentalEmissions, chronometron, clearTile, clearTileUnitAbility,
clusterMines, combatDrugs, combatStimulant, command, constructGaussPylon, constructImperialStrongpoint,
constructNoctilithCrown, constructTidewallGunrig, constructVoidShieldGenerator, consumeTile, controlEdict,
createSmokeScreen, crucibleOfMalediction, crystalTargetingMatrix, cultistSacrifice, cyborkImplants,
daemonforge, dataBlessedAutosermon, deathBeforeDisgrace, deedsOfGlory, defensiveProtocols,
destructionProtocols, destructorRenewer, die, diffusionField, dispenseChaff, divineGuidance, dogmaAstrates,
doksTools, dominate, doom, dynasty, electroShocked, emboldenHorrify, endlessCrusade, enfeeble, enrichedRounds,
enslavement, ereWeGo, experimentalProcedure, exploitWeaknesses, extraBitz, fabricatorClawArray, faolchusWing,
flankSpeed, forbiddenKnowledge, forceDomeGenerator*, forTheGreaterGood, fullThrottle, galvanicField,
genericPlayerAbility, genericUnitAbility, giftOfContagion, grabbinKlaw, graspingTail, gravityWaveProjector,
gunnersKillOnSight, hallucination, hammerhand, hammerOfWrath, healingSurge, healingTears, hiveCommander,
holophotonCountermeasures, ichorBlood, iconOfDespair, iconOfExcess, iconOfFlame, iconOfVengeance, iconOfWrath,
idle, incursion, infernalFusillade, infernalPower, installSupportSystem, instinctiveBehaviourOverride,
ironWill, jetCharge, jink, jokaeroDigitalWeapon, jumpPack, kauyon, khainesMight, laurelsOfCommand,
leadTheRighteous, levelUp, levitate, lightOfTheEmperor, linkedFire, litanyOfTheElectromancer, livingIncubator,
markerlight, markOfKhorne, markOfNurgle, markOfSlaanesh, markOfTzeentch, massIncubation, masterOfMachines,
masterOfMechanisms, mediPack, meksTools, mindControl, mindshackleScarabs, mindWar, miraculousIntervention,
misfortune, montka, move, narthecium, necrodermisRepair, noEscape, novaBoost, novaElectromagneticShockwave,
novaFire, novaShield, objurationMechanicum, onslaught, orationOfRestoration, orbitalBombardment, orbitalScan,
orbitalStrike, paroxysm, poweredBolas, powerOfTheMachineSpirit, powerSurge, projectShield, prophetOfTheWaaagh,
protectJinx, psychicScream, pulseAccelerator, purchasePopulation, quantumShielding, rapaciousHunger,
rapidRise, razeBuilding*, reaper, reclaimUnit, repair, reprogramKastelanRobot, resurrectionOrb,
returnToTheShadows, righteousJudgement, rinyon, ritesOfWar, royalGuard, rushProduction*, sacredHealing,
sacrifice, scarabHive, sciersGaze, scourgeOfTheBrood, scout, scryerskull, senseOfStone, setRallyPoint,
shatterDefences, shockwave, shop, shrouding, signum, singularPurpose, skip*, sleep*, solaceInAnguish,
solarPulse, soulHarvest, spaceSlip, splinteredGenius, sporeMine, stealthField, stormOfFire, strikeAndShroud,
stunGrenade, subvertCity, summaryExecution, supersonic, taleOfTheFaithful, taleOfTheStoic, taleOfTheWarrior,
techAdept, telekineDome, temporaryShield, theBoundCoalescent, theEmperorsDeliverance, theEmperorsVengeance,
theHorror, thePassion, turboBoost, uncreatorGauntlet, vectorDancer, vectoredAfterburners, vectoredEngines,
verseOfHolyPiety, virtueOfIntolerance, warHymn, warpath, warpIn, warpOut, warShout, webwayArtillery,
whirlingDeath, willOfAsuryan, wrathOfMars, zephyrsGrace

`actorModifiers:xml, beginOnDisappear:bool, cityModifiers:xml, playerModifiers:xml, strategyModifiers:xml, unitModifiers:xml, weaponModifiers:xml`

asuryaniArrivals, canticle, doctrina, purchaseEnergy, purchaseFood, purchaseOre, purchaseResearch, rite*,
riteOfBlood, riteOfChange, riteOfPestilence, riteOfUnholyPleasure, soulHunger, tactic, transcendentBliss

`beginOnDisappear:bool, weaponSlotName:str`

attackSquig, burnaBomb, destroyerBlades, eldritchStorm, exaltedStrike, flameBreath, frazzle,
heavyBombClusters, lifeLeech, mechatendrils, moltenBeam, powerStrike, preciseShot, psychicMaelstrom,
rollOverThem, seismicAssault, sensoryOverload*, serpentShield, skyOfFallingStars, stomp, throwGrenade,
toggleWeapon*, transdimensionalThunderbolt, useWeapon, voidStrike

`beginUnitModifiers:xml, building:str, descriptionName:str, endUnitModifiers:xml, requiringCompletion:bool`

constructBuilding

`beginUnitModifiers:xml, descriptionName:str, duration:num, endUnitModifiers:xml, feature:str, requiringCompletion:bool`

constructFeature

`beginUnitModifiers:xml, descriptionName:str, endUnitModifiers:xml, requiringCompletion:bool, unit:str`

constructFortification*, produceUnit

`action:str, beginOnDisappear:bool`

constructPlayerAction*

`beginUnitModifiers:xml, count:int, description:str, descriptionName:str, endUnitModifiers:xml, requiringCompletion:bool`

convertWildlife

`beginOnDisappear:bool, weaponSlotNames:str`

cycleWeapon, cycleWeaponOnUse

`beginOnDisappear:bool, radius:int, range:int`

daJump, dimensionalCorridor, dimensionalKey, fadeAway, gateOfInfinity, huntersFromHyperspace,
orbitalDeployment, subterraneanAssault, teleport*, warpJumpGenerator, webwayTravel

`beginOnDisappear:bool, unit:str`

deployAquilaMacroCannon, deployUnit*

`beginOnDisappear:bool, minCityDistance:int`

deployCity, webwayRedoubt

`beginUnitModifiers:xml, descriptionName:str, endUnitModifiers:xml, requiringCompletion:bool, unitType:str`

deployFortress

`beginOnDisappear:bool, unitType:str`

deployGravInhibitorDrone, deployGunDrone, deployInterceptorDrone, deployMarkerDrone,
deployPulseAcceleratorDrone, deployReconDrone, deployShieldDrone, deployShieldedMissileDrone,
deployStealthDrone

`beginUnitModifiers:xml, descriptionName:str, endUnitModifiers:xml, minCityDistance:int, requiringCompletion:bool`

foundCity

`beginOnDisappear:bool, countMax:int, unit:str`

spawnUnits
