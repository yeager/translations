# Cinecred Swedish terminology audit — 2026-12-22

Used the local `swedish-tm` files, GNOME/FOSS terminology data, the project’s 66-entry TBX glossary, and the current Cinecred guide. TM matches were treated as suggestions and checked against Cinecred usage.

- **Frame Rate → Bildfrekvens**: accepted; matches Blender/ GNOME FOSS usage.
- **Tracking → Spårning**: rejected as a Blender motion/camera-context match. Cinecred’s glossary defines typographic spacing between letters; used **teckenavstånd**.
- **Leading → Inledande**: rejected as contextually wrong. Cinecred’s glossary defines vertical spacing between text lines; used **radavstånd**.
- **Gamut → Färgomfång**: accepted from FOSS usage and the Cinecred color-management context.
- **Spine → textkolumn**: earlier draft rejected after reading Cinecred’s spreadsheet guide. It describes a vertical cyan line used as the layout axis; used **referenslinje** throughout the glossary, spreadsheet help, and UI.
- Used **kalkylblad**, **upplösning**, and **överlägg** consistently. General FOSS TBX plugin matches were not used because Cinecred does not expose a plugin concept here.

Context source: https://cinecred.com/guide/credits-spreadsheet/#spine-position
