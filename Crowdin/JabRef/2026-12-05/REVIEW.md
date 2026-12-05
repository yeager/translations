# JabRef — svensk Crowdin-granskning

Datum: 2026-12-05 · Projekt 294858 · språk `sv-SE`.

## Utfört

- Hämtade projektets engelska källfiler och svenska properties-filer lokalt.
- Granskade och skickade **150 nya förslag** i flera batcher: gränssnitt, PDF/XMP-metadata, importformat, filhantering, bibliotek och statusmeddelanden. Kontrollerade varje förslag via Crowdin Cloud API.
- Valde även kontextpassande exakta träffar ur lokal svensk TM; återanvände inte fuzzy-träffar utan granskning.
- QA-kontrollerade variabler, kommandoflaggor, symboler och skiljetecken. Körde `l10n-lint` och `hunspell -d sv_SE`; stavningsnotiser kvarstår främst för produktnamn/formatnamn som BibTeX, XMP och Grobid.
- Skickade rättelser till två felaktiga LaTeX-beskrivningar och till PDF(s)-strängen. Crowdin tillät inte godkännande av de två LaTeX-rättelserna (API 403), så exporten visar fortfarande de äldre godkända texterna.

## Aktuell status

- Projektfilerna innehåller 6 032 källsträngar. Exporten omfattar 1 899 enheter: 1 598 `final` och 301 `translated`. 4 133 källsträngar saknas i aktuell export eftersom oöversatta strängar utelämnas.
- `l10n-lint`: 2 fel och 19 varningar. De två felen gäller de äldre godkända `\superscript{}`-översättningarna; korrigerade förslag finns, men kan inte godkännas med aktuell Crowdin-behörighet.
- Förslag kan behöva godkännas av en projektkorrekturläsare.

## Arkiv

Käll- och svenska properties-exporter, XLIFF före/efter, samtliga batchar, QA, lint och manifest sparas i samma katalog.
