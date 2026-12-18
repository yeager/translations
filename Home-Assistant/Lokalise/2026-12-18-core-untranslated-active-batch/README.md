# Home Assistant Core – komplettering av svenska översättningar (2026-12-18)

Den aktuella Lokalise-kön innehöll 670 oöversatta svenska segment. Genom aktuell API-inventering identifierades 661 aktiva nycklar. 636 segment hade användbar engelsk källtext som exakt matchade Home Assistant Core-källan på revision `a36d4bdb5db9c5d3130114b85d53c4310f5d300d`; 25 segment hade tom källtext eller tom pluraltext och lämnades orörda.

De 636 översättningarna täcker 503 unika engelska källsträngar. Kandidaterna togs fram med den kanoniska HA Core-översättningsminnet `swedish-tm`, sammanhangsspecifika val och granskning av relevanta aktuella integrationskällor. Bambu Lab, Matter, ViCare, GoodWe/Kostal, ENGIE BE, ToGrill och flera andra integrationer kontrollerades i källkod för att fastställa teknisk betydelse. 230 segment matchar befintliga exakta HA TM-par; övriga 406 är manuellt eller kontextuellt avgjorda.

## Skrivning och API-kontroll

- Före skrivning hämtades samtliga 636 nycklar på nytt. Nyckelnamn, engelskt källsegment och tom svensk måltext stämde för alla.
- Alla 636 svenska texter skickades till befintliga Lokalise-översättnings-ID:n och lästes tillbaka en och en. Text och segment kopplades rätt och `is_untranslated=0` för samtliga.
- Tokenen tillät textändringar men Lokalise avvisade statusändring med HTTP 403 (`No permission to update translation status`). Poster är därför ännu `is_reviewed=false` och `is_unverified=true` i Lokalise. De har verifierats i denna granskning och kan granskningsmarkeras i Lokalise när behörighet finns.
- Efter skrivning visar live-API:t 34 oöversatta segment totalt: 20 tillhör aktiva nycklar och 14 tillhör arkiverade nycklar. De aktiva segmenten omfattar 11 tomma pluralsegment och 9 segment utan engelsk källtext. Fem tomma beskrivningsnycklar är föråldrade: fyra har aktuella motsvarande `title`-nycklar som redan är översatta, och Roborock `y_coord` refererar till `x_coord`. Två andra tomma beskrivningsnycklar saknar motsvarighet i aktuell HA-källkod. Segment och nycklar kontrollerades via Lokalise API.

## Kvalitetssäkring

- `l10n-lint --language sv --terminology`: 0 fel. 34 varningar är enbart de två samhörande interpunktionsreglerna för 17 fullständiga svenska meningar som har slutpunkt fast engelskan saknar avslutande skiljetecken. 38 informationsfynd, bland annat identifierare, oförändrade produktnamn och gränsmarkeringar.
- `msgfmt --check`: godkänd.
- `svlang svengelska`: inga anglicismer.
- `svlang skrivregler --enable-interpunktion`: inga skrivregelfel.
- `svlang consistency`: alla översättningar konsekventa.
- Hunspell-sv (`sv_SE_expanded`): kvarvarande träffar granskades; de är produktnamn, API-/protokollnamn, tekniska identifierare eller korrekta sammansättningar.
- Platshållare, nyckelreferenser, radbrytningar och inline-markup kontrollerades; ingen avvikelse kvarstår.
- Svensk FOSS-termologi och HA-ordlistan användes för relevanta begrepp; teknisk kontext avgjordes via Home Assistant-källan när generella termer gav fel betydelse.

## Källnycklar som saknas i Lokalise

Fullinventeringen täcker alla 80 125 nycklar i Lokalise (49 500 på sidorna 1–99 och ytterligare 30 625 på sidorna 100–161). Den exakta HA-källrevisionen `a36d4bdb5db9c5d3130114b85d53c4310f5d300d` har 70 375 bladsträngar i integrationsfilerna; 19 987 är källreferenser. 186 aktuella icke-referensnycklar saknar Lokalise-nyckel. Alla 186 har redan svensk kandidat och källgranskning i syskonbatchen `2026-12-18-core-new-keys-batch-3`; 17 andra kandidater i den tidigare 203-strängsgranskningen är referensnycklar.

Lokalise nekade skapande av dessa poster med HTTP 403 (`Manage keys`). En ny livekontroll 2026-12-18 mot HA Core `dev` `ae3a2bc009bd3ad8d01518df2c0fe58efbecca53` fann samtliga 186 nycklar fortsatt frånvarande. En ny batchbegäran avvisades med HTTP 403; noll nycklar skapades. Se `live-key-create-recheck.json`.

Kontrollen av projektredigerarens behörigheter 2026-12-18 visade även `upload=0`, `manage_keys=0` och `review=0` för det aktiva kontot; se `../2026-12-18-core-new-keys-batch-3/lokalise-permissions.json`. Lokalise kräver **Manage keys** för `POST /projects/{project_id}/keys`. Nycklarna räknas därför inte som oöversatta segment och kan inte levereras förrän behörighet finns eller Home Assistant-källnycklarna importerats. Inga nycklar skapades.

## Filer

- `translations.json`: nyckel, engelskt källsegment och svensk måltext för samtliga 636 strängar.
- `translations.po`: PO-export för granskning och reproducerbar `msgfmt`-kontroll.
- `tm-exact-candidates.json`: 230 exakta HA TM-träffar använda i batchen.
- `source-audit.json`: källrevision och klassificeringssammanfattning.
- `preupdate-snapshot.json`: sanitiserad API-status före skrivning.
- `api-readback.json`: samtliga 636 sanitiserade API-kvitton efter skrivning.
- `remaining-untranslated.json`: ursprunglig status för 34 segment vid första kontrollen.
- `remaining-untranslated-live.json`: live-status efter full join: 20 aktiva nycklar, 14 arkiverade segment exkluderade.
- `source-inventory-summary.json`, `source-keys-unavailable.json`: full source/Lokalise-jämförelse på exakt revision och de 186 redan granskade källnycklar som saknar Lokalise-nyckel.
- `l10n-lint.json`, `svlang-*.txt`, `hunspell-unknown.txt`: rapporter från granskningsverktygen.

API-kvittona innehåller inte användaridentiteter eller autentiseringsuppgifter.
