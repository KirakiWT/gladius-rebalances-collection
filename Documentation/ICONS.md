# ICONS — interface textures

- UI textures: `DDS DXT5 (BC3)` with alpha, no mip chain; size from neighboring elements of the same type and display place.
- Unit menu icon: `Data/Video/Textures/Icons/Units/`; map marker: `Data/Video/Textures/Icons/Overlay/Units/` with the same relative name. Check headers and paths against a pair of DDS of the same type (menu and map) in A [S].
- Match neighboring icons with a bold white silhouette and a few broad cutouts. For unit portraits, default to facing right and round off the bust with clearance around the silhouette.
- Keep the model’s defining features. Show a mount or signature equipment when it helps convey the unit’s role at button size.
- Compare silhouette and outline with neighboring icons at display scale (production button about `40–42 px`): smooth a stepped outline of the menu icon via alpha; narrow the translucent edge of an over-soft outline on the map.
- In game check every place of use: production button, research with a shared icon, active-unit marker on the map. Record results in XML_Reference/TESTED.md.
