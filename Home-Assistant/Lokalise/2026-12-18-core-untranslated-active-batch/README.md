# Home Assistant Core – komplettering av svenska översättningar (2026-12-18)

Den aktuella Lokalise-kön innehöll 670 oöversatta svenska segment. Genom aktuell API-inventering identifierades 661 aktiva nycklar. 636 segment hade användbar engelsk källtext som exakt matchade Home Assistant Core-källan på revision `a36d4bdb5db9c5d3130114b85d53c4310f5d300d`; 25 segment hade tom källtext eller tom pluraltext och lämnades orörda.

De 636 översättningarna täcker 503 unika engelska källsträngar. Kandidaterna togs fram med den kanoniska HA Core-översättningsminnet `swedish-tm`, sammanhangsspecifika val och granskning av relevanta aktuella integrationskällor. Bambu Lab, Matter, ViCare, GoodWe/Kostal, ENGIE BE, ToGrill och flera andra integrationer kontrollerades i källkod för att fastställa teknisk betydelse. 230 segment matchar befintliga exakta HA TM-par; övriga 406 är manuellt eller kontextuellt avgjorda.

## Skrivning och API-kontroll

- Före skrivning hämtades samtliga 636 nycklar på nytt. Nyckelnamn, engelskt källsegment och tom svensk måltext stämde för alla.
- Alla 636 svenska texter skickades till befintliga Lokalise-översättnings-ID:n och lästes tillbaka en och en. Text och segment kopplades rätt och `is_untranslated=0` för samtliga.
- Tokenen tillät textändringar men Lokalise avvisade statusändring med HTTP 403 (`No permission to update translation status`). Poster är därför ännu `is_reviewed=false` och `is_unverified=true` i Lokalise. De har verifierats i denna granskning och kan granskningsmarkeras i Lokalise när behörighet finns.
- Efter skrivning visar live-API:t 34 oöversatta segment; ingen av de 636 batchposterna finns kvar i kön. De återstående posterna är 11 tomma pluralsegment, 7 tomma källsegment där den aktuella HA-källan har motsvarande text under andra nycklar, och 7 tomma pluralsegment med två tomma språkvarianter som inte kunde översättas från källan. De faktiska sv/en-segmenten har kontrollerats enskilt via Lokalise API.

## Kvalitetssäkring

- `l10n-lint --language sv --terminology`: 0 fel. 34 varningar är enbart de två samhörande interpunktionsreglerna för 17 fullständiga svenska meningar som har slutpunkt fast engelskan saknar avslutande skiljetecken. 38 informationsfynd, bland annat identifierare, oförändrade produktnamn och gränsmarkeringar.
- `msgfmt --check`: godkänd.
- `svlang svengelska`: inga anglicismer.
- `svlang skrivregler --enable-interpunktion`: inga skrivregelfel.
- `svlang consistency`: alla översättningar konsekventa.
- Hunspell-sv (`sv_SE_expanded`): kvarvarande träffar granskades; de är produktnamn, API-/protokollnamn, tekniska identifierare eller korrekta sammansättningar.
- Platshållare, nyckelreferenser, radbrytningar och inline-markup kontrollerades; ingen avvikelse kvarstår.
- Svensk FOSS-termologi och HA-ordlistan användes för relevanta begrepp; teknisk kontext avgjordes via Home Assistant-källan när generella termer gav fel betydelse.

## Filer

- `translations.json`: nyckel, engelskt källsegment och svensk måltext för samtliga 636 strängar.
- `translations.po`: PO-export för granskning och reproducerbar `msgfmt`-kontroll.
- `tm-exact-candidates.json`: 230 exakta HA TM-träffar använda i batchen.
- `source-audit.json`: källrevision och klassificeringssammanfattning.
- `preupdate-snapshot.json`: sanitiserad API-status före skrivning.
- `api-readback.json`: samtliga 636 sanitiserade API-kvitton efter skrivning.
- `remaining-untranslated.json`: live-status för kvarvarande 34 segment.
- `l10n-lint.json`, `svlang-*.txt`, `hunspell-unknown.txt`: rapporter från granskningsverktygen.

API-kvittona innehåller inte användaridentiteter eller autentiseringsuppgifter.

- `remaining-untranslated-live.json`: sanitiserad live-lista med nycklar, källtext och segmentstatus för alla 25 aktiva nycklar i kvarvarande kö.
