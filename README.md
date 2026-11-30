# Warhammer 40,000: Gladius — Faction Rebalance Collection

This repository contains the integrated faction reworks (AIO), the Chaos Daemons Rework add-on for AIO, and vanilla game files for comparison. The XML in each package records its implementation.

## Repository map

| Directory or file | Role |
|---|---|
| [Faction Reworks All-In-One Fixed + Eradication Integrated](./Faction%20Reworks%20All-In-One%20Fixed%20%2B%20Eradication%20Integrated/) | **Main baseline package.** The integrated mod. Its Data tree contains the current game definitions and supporting package data. Use its XML as the baseline when comparing faction mechanics and balance. |
| [Chaos Demons Faction Rework [FRAIO Integration]](./Chaos%20Demons%20Faction%20Rework%20%5BFRAIO%20Integration%5D/) | **Active Chaos Daemons add-on.** Requires AIO and adds a separate playable faction. |
| [Chaos Demons Faction [FRAIO Integration]](./Chaos%20Demons%20Faction%20%5BFRAIO%20Integration%5D/) | Legacy Chaos Daemons package. |
| [Faction Reworks - Suppressive Neutrals Addon](./Faction%20Reworks%20-%20Suppressive%20Neutrals%20Addon/) and [NeutralsPackReference](./NeutralsPackReference/) | Neutral unit add-on and reference files. |
| [ORIGINAL VANILLA FILES](./ORIGINAL%20VANILLA%20FILES/) | **Reference only.** Original game Core and World data for comparisons. These files are not a mod package and should not replace modded files. |
| Fallen Battle Sisters for Chaos | Outside the scope of the faction rebalance collection; ignored by this project documentation. |
| [Documentation](./Documentation/) | Project map, modding workflow, XML reference, and documentation tools. |

## Chaos Daemons: current XML data

A few values from the Rework package:

- The faction definition marks Chaos Daemons as playable and assigns DLC gate Supplement3.
- The faction definition sets starting resources to 25 Energy, 25 Food, 25 Influence, and 50 Ore.
- Its starting units are one Chaos Cultist, one Chaos Space Marine, and Be'lakor.
- The Chaos Daemons Headquarters building adds 17 Loyalty and 6 each of Energy, Food, Influence, Ore, Research, and Population Limit.

See the [faction definition](./Chaos%20Demons%20Faction%20Rework%20%5BFRAIO%20Integration%5D/Data/World/Factions/ChaosDaemons_MT.xml) and the [Headquarters definition](./Chaos%20Demons%20Faction%20Rework%20%5BFRAIO%20Integration%5D/Data/World/Buildings/ChaosDaemons_MT/Headquarters.xml) for the current values.

The Rework package's `SteamID.txt` records Workshop item **3846439337**. [Steam Workshop](https://steamcommunity.com/sharedfiles/filedetails/?id=3846439337)

## How the packages relate

- The AIO folder is the required integrated foundation and main comparison point.
- Chaos Daemons is maintained as a separate faction add-on with its own XML definitions and faction-specific balance data; it relies on the AIO environment and is not a standalone package.
- ORIGINAL VANILLA FILES is used only to check what the original game files contain.
- Chaos Space Marines in AIO and Chaos Daemons in the separate package are different factions; do not treat their names or XML as interchangeable.

## Documentation and verification

- [Documentation](./Documentation/README.md) is the entry point for the project map, workflow, and XML examples.
- [PROJECT_CONTEXT.md](./PROJECT_CONTEXT.md) records the earlier Chaos Daemons package as of 21 November 2026.
- [AIO Necron XML reference](./Faction%20Reworks%20All-In-One%20Fixed%20%2B%20Eradication%20Integrated/design_document.txt) records a small selection of Necron implementation details checked against the AIO XML.

When documenting a mechanic, inspect its current XML in the relevant package. Documentation maintenance covers the reference files and the tools in `Documentation/tools/`. Do not use old investigation notes, chat logs, proposed changes, or historical design text as proof of current implementation. XML declarations record configuration. Test in-game when the effect depends on undocumented engine semantics.

## Feedback

For a useful issue report, identify the package, faction, affected XML file, and the observed in-game behaviour.

---

*Warhammer 40,000, Gladius – Relics of War, and related names and assets belong to their respective rights holders. This is an unofficial community project and is not affiliated with or endorsed by Games Workshop or the game's developers.*
