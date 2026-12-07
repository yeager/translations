# GIMP Help `master/filters~map` — slutrapport

- GNOME-aktivitet: https://l10n.gnome.org/vertimus/gimp-help/master/filters~map/sv/
- Källfil: senaste POT, hämtad 2026-11-28; 562 aktiva poster; SHA-256 `ed5aa50432914f23043bba8eaca98a4c0c5fe96eef330756ca559fc1903622e9`.
- Upstreamstatistik före lokalt arbete: 14 översatta, 65 fuzzy, 483 oöversatta.
- Slutresultat lokalt: 477/477 översättningsbara strängar översatta, 0 fuzzy och 0 tomma användartexter. De återstående 85 tomma `@@image:`-posterna är bildmetadata och inte översättningsbara.
- Ändringar: 342 nya översättningar i 12 batcher; 24 fuzzy-markeringar lösta (23 textöversättningar ändrade, en exakt text behållen); inga befintliga icke-fuzzy-översättningar ändrades. Jämfört med hämtad upstream-PO skiljer sig 503 aktiva poster, inklusive 41 fuzzy bildmetadatafält som lämnats tomma i stället för fuzzy.
- TM: samtliga 12 batcher har importerats till `swedish-tm`; full TM-validering godkändes.
- `msgfmt --check --statistics`: godkänd; rapporterade 477 översatta och 85 oöversatta bildmetadatafält.
- `l10n-lint`: hela PO-filen kontrollerades. Utan undantag flaggar regeln `missing-translation` de 85 avsiktligt tomma bildmetadatafälten; med enbart den regeln undantagen gav kontrollen 0 fel och 0 varningar (41 informationsnotiser om svensk ordföljd runt markup och matematiska uttryck).
- Formatkontroll: 562/562 nycklar matchar POT; 0 markup-, platshållar-, accelerator- eller pluralformsmismatcher. En dokumenterad ändring av `&nbsp;`-antalet i en UI-etikett behövs eftersom svenskan bildar *magnitudkarta* som ett ord.
- Hunspell-sv kördes på varje batch. Giltiga facktermer, parameteridentifierare och namn finns i [samlad Hunspell-lista](hunspell-exceptions-final.md).
- Damned Lies: inget uppladdat. Den lokala granskningen är klar; extern inskickning återstår enligt överordnad arbetsinstruktion.

## Filer

- [Originalfil från Damned Lies](original-current-2026-11-28.sv.po)
- [Granskad svensk fil](reviewed-current-2026-11-28.sv.po)
- [Unified diff](diff-current-2026-11-28.patch)
- [Senaste POT](latest-current-2026-11-28.pot)
- [Struktur- och slutkontroll](structure-check-final.json)
- [Slutlig l10n-lint-rapport](l10n-lint-final.json)
- [Hunspell-undantag](hunspell-exceptions-final.md)
- Batchar 1–12 och deras rapporter finns i samma katalog.
