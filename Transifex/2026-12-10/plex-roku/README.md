# Plex Roku: svensk komplettering

- Datum: 2026-12-10
- Transifex-resurs: `o:plex-1:p:plex-roku:r:stringsjson`
- Genomgång: alla 34 nytillkomna tomma poster granskades rad för rad och kompletterades. Deras ID:n överlappar inte de 1 155 posterna i arkivet från 7 december.
- Uppladdning: Transifex API accepterade 34 uppdateringar (HTTP 200). Efterföljande API-läsning bekräftade exakt måltext för samtliga 34. Resursen har nu 1 176/1 176 översatta strängar och inga tomma svenska mål.
- Granskarstatus: ingen granskarflagga ändrades.
- Referenser i översättningen: två exakta träffar i den befintliga Transifex-ordlistan (`Manual` och `My Account`); Plex Roku-TM gav inga exakta träffar för dessa nya källsträngar.
- Kontroller: `l10n-lint` 0 fel/0 varningar; `svlang skrivregler` inga träffar; `svlang svengelska` inga träffar; Hunspell inga okända ord; `msgfmt --check` godkänd, 34 meddelanden. Platshållarna `{0}` bevarades.
- Kontext: Plex beskriver inställningarna `Plex users & critics`, `Plex users only` och `Critics only` som val för vilka recensioner som visas ([Plex-forumets lanseringsinlägg](https://forums.plex.tv/t/introducing-reviews-for-movies-shows/891373)).

Filer: `reviewed-34.json`, `api-readback.json`, `delta.json`, `plex-roku.sv.po`, `plex-roku-reviewed-34.tmx`, verktygsutdata och API-kvitto.
