# Documentation changes

2026-12-10 | Rebuilt for Gladius 1.19.0 from the shipped `Documents/English/Modding` guide and reference plus 1.19.0 patch notes. Preserved repository scope and verification workflow. Grouped the supplied catalog by tag context and signature. Previous guidance and observations remain in Git history.

2026-12-10 | Made official developer docs an authoritative source alongside game code. Removed the mandatory vanilla-example check.

2026-12-18 | Documented separate unit map overlay icons (`Video/Textures/Icons/Overlay/Units/<Faction>/<UnitId>.dds`, 30x30 DXT5 with mipmaps) required in addition to regular `Icons/Units` textures and root `<unit icon>`; missing overlays show `?` above active units on the map even when production icons work.
