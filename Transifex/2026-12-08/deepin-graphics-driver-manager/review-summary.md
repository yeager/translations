# Deepin Graphics Driver Manager – svensk radgranskning

- API-snapshot: 54 strängar i fyra resurser; alla 54 svenska värden var tomma. Projektet har `archived=true`.
- Alla 54 strängar har radgranskats och fått svensk text lokalt. Samtliga 43 rader i det äldre förslaget återfanns med samma Transifex-ID och oförändrade källtexter; dessa förslag återanvändes och språkgranskades. Ytterligare 11 rader täcktes nu.
- Översättningarna finns i `deepin-graphics-driver-manager-reviewed.sv.po`; 54 kontextbevarande poster finns i `deepin-graphics-driver-manager-reviewed.sv.tmx`.
- Transifex-skrivning gjordes inte eftersom projektet är arkiverat. Servern har därför fortfarande 54 tomma poster och 0 granskade flaggor. Katalogen är lokalt granskad men opublicerad.
- `%1` och `%2`-platshållare verifierades mot källtexten.
- `msgfmt --check --check-format`: godkänd, 54 poster.
- `l10n-lint`: 0 fel och 0 varningar.
- `svlang skrivregler`: inga fynd. `svlang svengelska`: inga anglicismer.
- Hunspell flaggade bara produktnamn/egennamn: Bumblebee, PRIME och Deepin.
- swedish-tm gav exakta källmatchningar för 18 av 46 unika texter; swedish-foss-terminology gav exakta poster för 19 av 46. Kontext avgjorde tvetydiga korta UI-verb.

## Kontext

Projektets källkod finns i [linuxdeepin/deepin-graphics-driver-manager](https://github.com/linuxdeepin/deepin-graphics-driver-manager). Bumblebee och PRIME är namn på lösningar för hybridgrafik; se även [Debians NVIDIA Optimus-dokumentation](https://wiki.debian.org/NVIDIA%20Optimus).
