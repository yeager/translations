# PrusaSlicer på svenska – från termlista till körbar katalog

PrusaSlicer är ett program för 3D-utskrift. Det omvandlar en 3D-modell till lager och verktygsbanor som skrivaren kan följa, och låter användaren ställa in bland annat skrivare, filament, stödmaterial och utskriftskvalitet. Därför behöver översättningen vara konsekvent både i menyerna och i de många tekniska inställningarna.

Arbetet började med PrusaSlicers aktuella PO-mall. Den svenska katalogen omfattar **2 890 av 2 890 strängar**. Jag granskade översättningarna mot sammanhanget i programmet och byggde en termlista för återkommande 3D-utskriftstermer. Exempel är *G-code* → **G-kod**, *nozzle* → **munstycke**, *bed* → **bädd**, *wipe tower* → **rensningstorn** och *infill* → **utfyllnad**. Termer valdes efter vad inställningen faktiskt gör, inte genom ordagrann översättning.

Katalogen kontrollerades med `msgfmt`, platshållargranskning, `l10n-lint`, svlang och svensk stavningskontroll. PO-filen kompilerar och innehåller inga tomma eller fuzzy strängar. Verktygens varningar granskades som granskningsunderlag; tekniska produktnamn och variabler räknades inte automatiskt som stavfel.

Bidraget är inskickat som [PR #16399](https://github.com/prusa3d/PrusaSlicer/pull/16399). Det lägger till språket `sv` och lämnar PrusaSlicers separata wxWidgets-katalog orörd. PR:en är fortfarande öppen, så den svenska katalogen ingår ännu inte i den vanliga Flathub-installationen.

Jag installerade PrusaSlicer 2.9.7 lokalt och testade den kompilerade svenska katalogen. Testet visade också varför en korrekt PO-fil inte alltid räcker för att hela programfönstret ska bli svenskt: `LC_ALL=C.UTF-8` åsidosätter den svenska systemlokalen, och delar av första startguiden är webbinnehåll som inte finns i PO-mallen. När appen kördes med svensk locale lästes katalogen `sv/PrusaSlicer.mo` och svenska texter visades i gränssnittet. En del menyer och guidetext återstår dock på engelska och behöver hanteras separat.

Det här är alltså ett komplett översättningsunderlag för de 2 890 strängar som finns i den aktuella mallen, men inte ett påstående om att varje skärm i den installerade appen redan är helt lokaliserad. Nästa steg är att få PR:en granskad och att reda ut de återstående engelska delarna i startflödet och wxWidgets-integrationen.

Källa: [PrusaSlicer på GitHub](https://github.com/prusa3d/PrusaSlicer).
