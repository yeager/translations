# Nextcloud `mail_roundcube` – svensk radgranskning

Granskningen slutfördes 2026-12-14 med Transifex API och en ny fullständig live-avstämning.

- 127/127 aktuella rader har individuella beslut och verifierad API-readback.
- 44 befintliga översättningar korrigerades; alla ändringar skickades till Transifex.
- 0 tomma mål, saknade ID:n, källavvikelser, målskillnader eller platshållarfel.
- Samtliga 127 former finns i den sammanfogade Nextcloud-TMX-filen i roten av `yeager/swedish-tm`.
- Transifex svarade fortsatt `reviewed=false` för de 127 raderna; granskningen har inte ändrat reviewerflaggor.

## Underlag

- `mail_roundcube-live-before-review.json`: fullständig API-snapshot före ändringarna.
- `mail_roundcube-live-final.json`: färsk API-readback efter granskningen.
- `mail_roundcube-reviewed.json`: käll-ID, källtext, mål före/efter och beslut för varje rad.
- `mail_roundcube-reviewed.sv.po`: granskad PO-export.
- `mail_roundcube-final-reconciliation.json`: maskinläsbar slutavstämning.
- `sv-transifex-nextcloud.tmx` på `yeager/swedish-tm/main`: sammanfogad TM, commit `50f1298d`.

## Verktyg och QA

- `swedish-tm`: befintliga Nextcloud-termer kontrollerades. Exakta tidigare poster stöder bland annat `serverkomponent` för `backend driver`.
- `swedish-foss-terminology`: den publicerade termbanken kontrollerades. Den innehåller flera historiska varianter för *plugin*; projektets föredragna term här är **insticksmodul**, enligt användarens instruktion.
- `svlang 0.3.4`: naturlighetspoäng 7,5/10. Längdvarningar gäller källtextens långa tekniska hjälptexter; `identifiera` bedömdes korrekt i arkivkontexten. Skrivregelkontrollen flaggar den avsiktliga punkten före filändelseplatshållaren `.%3$s`.
- Hunspell 1.7.3 med `sv_SE`: okända former är produkt-/protokollnamn, kodidentifierare och tekniska sammansättningar; full rålista finns i `hunspell-sv-unknown-final.txt`.
- `l10n-lint 1.23.35`: 127 poster kontrollerade, 0 fel. Den enda varningen gäller den nödvändiga konstruktionen `filer av typen .%3$s`; informationsnotisen om citattecken runt inställningsnyckeln är avsiktlig.
- `msgfmt --check`: 127 översatta meddelanden, inga PO-strukturfel.

Nästa resurs i Nextclouds API-ordning är `maps`.
