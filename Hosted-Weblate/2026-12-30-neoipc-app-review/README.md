# NeoIPC – svensk granskning av appens gränssnitt

Underlag hämtat från Hosted Weblate den 30 december 2026. Källkodens formulär och administratörslista i NeoIPC-App användes som referens. Katalogen innehåller 193 aktiva poster. Två formuleringar ändrades i den lokala förslagsfilen. Se changes.tsv för motivering.

## Kontroll
- msgfmt med formatkontroll godkändes. Originalets metadata saknar Last-Translator.
- l10n-lint kontrollerade 193 poster, utan fel. Informationsmarkeringar gäller bland annat skiljetecken, korta etiketter och manifestnycklar.
- svlang check, svengelska, skrivregler och consistency kördes. Textanalyser på sammanfogade gränssnittstexter ger begränsad vägledning.
- hunspell med sv_SE kördes. Fackord, kod och platshållare behöver bedömas i sammanhang.
- Swedish FOSS Terminology jämfördes med källtermer. Femton svenska TMX-minnen söktes efter exakta engelska källsträngar. Kandidater är referenser och har inte tillämpats automatiskt.
- Källkodens sammanhang granskades för de ändrade posterna. Förslagen är lokala och har inte skickats till Weblate. Övriga NeoIPC-komponenter omfattas inte av denna manuella granskning.

## Ändringar
Uppladdningskolumnen visar skapandetid och fick rubriken Uppladdningstid. Gestationsålder skrivs ut i kohortens sammanfattning. Platshållaren {{range}} bevaras.
