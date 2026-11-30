# Discourse Core `release` — batch 074

Granskad 2026-11-30 mot Crowdin projekt 4, gren 244, fil 248. Före arbetet hämtades 30 aktuella källtexter, kontexter och svenska måltexter via API; alla var oöversatta. `swedish-tm` gav inga exakta källträffar och inga automatiska förslag användes.

## Resultat

- 30 beskrivningar av webbplatsinställningar för e-post, inloggning, ämneslänkar, märken, Onebox, emoji, metadata och statistik översattes.
- Alla 30 översättningar lästes tillbaka från Crowdin och verifierades. HTML-taggar, länkadresser och deras attribut, `/categories`, tekniska e-posthuvuden, `(tm)`, `--`, `@` och produktnamn kontrollerades.
- Filens 2 310 godkännanden var oförändrade. Inget förslag godkändes.
- Core `release`: 13 368 → 13 398 av 21 503 fraser översatta; 6 339 godkända före och efter. Ord: 80 623 → 81 521 av 145 569. QA: 651 → 667 misslyckade kontroller; 12 734 → 12 748 passerade.

## Terminologi och validering

`topic` översattes med `ämne`, `post` med `inlägg`, `Badge(s)` med `utmärkelse(r)` enligt befintliga live-termer, och `rendered` med `renderas`. `Onebox`/`oneboxing`, `Client ID`, `Discord Client Secret Key`, `POP3`, `CDCK, Inc.`, Discourse Meta och alla HTML-attribut/URL:er behölls enligt sammanhanget. E-posthuvudvärdena `X-Spam-Flag`, `X-Spam-Status`, `X-SES-Spam-Verdict` och `YES` står oförändrade.

`msgfmt --check --check-format`, `l10n-lint --glossary discourse-glossary.tsv`, `svlang svengelska`, `svlang skrivregler`, svensk Hunspell och egna kontroller av HTML-taggar, URL:er, skyddade tecken och upprepade bokstäver kördes. Inga format-, glossary-, anglicism-, skrivregel- eller egna kontrollfel. `l10n-lint` lämnar en avsiktlig `mixed-quotes`-varning i beskrivningen som visar omvandlingen från det raka tecknet `'` till typografiska `’`; de två symbolerna måste skilja sig för att exemplet ska vara begripligt. Hunspell/Crowdin flaggar produktnamn och korrekt fackspråk som `emojier`, `oneboxing`, `råtexten`, POP3-termer, e-posthuvuden och företagsnamn. Efterkontrollen gav 30 varningar om identiska översättningar i andra strängar; de är inte godkännanden.

## Underlag

Källsnapshot, granskad PO/POT, svensk text, diff, TM-resultat, verktygsutdata, Crowdin QA, API-kvitton och efterkontroller finns i katalogen. Progress finns även i `original/batches/discourse-release-current-20261130/progress-after-batch-074.json`.
