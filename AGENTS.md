# Gladius Project Instructions

## Project scope
- Read Documentation/README.md before working.
- Treat project documentation as the source of package ownership and workflow rules.
- Read additional documentation only when relevant.
- Use Faction Reworks All-In-One Fixed + Eradication Integrated for vanilla faction changes.
- Use Chaos Demons Faction Rework [FRAIO Integration] for Chaos Daemons.
- Do not modify vanilla reference files or legacy packages unless requested.

## Investigation
- Identify exact internal XML identifiers.
- Search active packages first.
- Restrict searches to relevant XML directories.
- Exclude localization and assets unless relevant.
- Consult official documentation and shipped XML before reverse engineering engine behavior.
- Do not repeatedly parse Gladius.pdb.
- Reuse cached symbol indexes and existing analysis tools when available.
- Restrict disassembly to relevant addresses and code ranges.

## Validation
- Parse changed XML files.
- Verify references, localization keys and patch matches.
- Review the final Git diff.
- Distinguish documented, inferred and runtime-confirmed behavior.
- XML parsing alone does not establish correct gameplay behavior.

## Implementation and delivery
- Preserve intended gameplay mechanics.
- Do not deploy intermediate implementations.
- Follow project documentation for verification and delivery.
- Do not deploy outside the repository or push changes without authorization.
- Report actual verification results and remaining uncertainty.