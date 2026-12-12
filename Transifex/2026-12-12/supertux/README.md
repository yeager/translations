# SuperTux svensk granskning — 2026-12-12

SuperTux kvalificerar enligt 24-månadersgränsen: version **v0.7.0.1** släpptes 2026-11-22.

## Aktuell Transifex-status

- De 25 resurserna innehåller 2 418 svenska strängar. Inga tomma måltexter, nya käll-ID:n eller borttagna ID:n hittades jämfört med granskningen 2026-12-08.
- Jämförelse med de faktiska granskade målen från 2026-12-08 visar **12** liveöversättningar med avvikande måltext. Alla 12 har radgranskats mot aktuell källa: 11 liveformuleringar behölls och InfoBlock-raden förbättrades.
- Fem strängar normaliserades från `igloo` till den rekommenderade svenska stavningen `iglo`, med formerna `iglon` och `iglor`. Alla fem ändringar lästes tillbaka exakt från Transifex.
- QA för de aktuella raderna: `msgfmt --check` godkänd; `l10n-lint` utan problem; `svlang` utan anglicismer eller skrivregelfel. Hunspell-SV:s återstående träffar var egennamn och ovanliga/tekniska former; `biomet` är korrekt bestämd form av `biom`.
- `sv-transifex-supertux.tmx` i `yeager/swedish-tm` uppdaterades med de 16 unika raderna (12 avvikande liveposter och 4 ytterligare igloformer). TMX innehåller 2 418 poster totalt.

## Transifex granskningsflaggor

Kontot har översättarroll i SuperTux. En tidigare begäran om att sätta `reviewed=true` avslogs med HTTP 403. De granskade måltexterna är sparade och API-återlästa; Transifex granskningsflaggor kan därför stå kvar som `false`.

## Korrigering av tidigare statusräkning

En tidigare README-siffra på 147 jämförde livevärden med en snapshot från före granskningen 2026-12-08 och beskrev felaktigt dessa som ändringar efter granskningen. Den siffran är inte en giltig efterhandsjämförelse. Korrekt jämförelse mot de 210 granskade måltexterna i den sparade 2026-12-08-proposalen visar 12 avvikande liveöversättningar. Radkvitto och exakta måltexter finns i [`live-drift-review.json`](live-drift-review.json).
