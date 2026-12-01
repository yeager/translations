# Verktygskontroller – batch 0301

- svlang skrivregler --enable-interpunktion: inga skrivregelfel.
- svlang svengelska: inga svengelska träffar.
- Hunspell-SV: båda svenska ordböckerna accepterar samtliga föreslagna översättningar efter att spritskaka och dess böjningsformer lades till. Verktygets unittest-svit passerar 22/22.
- Platshållare: samtliga 120 EN/SV-par har identiska {…}-platshållare.
- swedish-foss-terminology: MQTT topic → MQTT-ämne redan fanns. Kontextposter har lagts till för fläktoscillation → svängning, Drop cookies → Spritskakor och Choux buns → Petit-chouer. CSV/TBX validerade; ingen release har gjorts.
- swedish-tm: kanonisk HA Core-TMX uppdaterad i repo-roten; XML, proveniens och platshållare validerade. 23 TMX-filer i roten; inga i undermappar.
