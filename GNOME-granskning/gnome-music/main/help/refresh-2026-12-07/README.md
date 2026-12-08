# GNOME Music — Hjälp, gren `main`

- **Damned Lies:** [GNOME Music Help (sv)](https://l10n.gnome.org/vertimus/gnome-music/main/help/sv/)
- **Granskningsdatum:** 2026-12-07
- **Senaste POT:** skapad 2026-12-06 17:43 UTC; SHA-256 `c98c51b5cdf3e5d092b23a833c114b6c7aabcb1f23caf647e12b17cddbb37f0b`
- **Källkod:** GNOME Music `main`, commit [`899c7b819fe605d57d05d9384af8264feae36713`](https://gitlab.gnome.org/GNOME/gnome-music/-/commit/899c7b819fe605d57d05d9384af8264feae36713). De uppdaterade playlist-hjälpsidorna och verktygsfältets uppspelningsknapp kontrollerades mot källan.
- **Last-Translator:** Daniel Nylander <gnome@danielnylander.se>

## Status och ändringar

| Källa | Översatta | Fuzzy | Oöversatta | Totalt |
|---|---:|---:|---:|---:|
| Aktuell PO från Damned Lies före uppdateringen (2026-12-07) | 64 | 8 | 4 | 76 |
| Föregående granskade katalog (2026-11-23) | 73 | 0 | 0 | 73 |
| Granskad PO mot senaste POT | 76 | 0 | 0 | 76 |

POT:en har 8 nycklar som tillkommit och 5 som tagits bort sedan förra granskningen. För att undvika dubbelarbete återanvändes de 68 översättningarna vars källtext fortfarande är oförändrad. De åtta nya källsträngarna översattes. Två befintliga fuzzy-texter rättades med stöd av den tidigare granskade versionen. Två tomma upphovsfält återställdes oförändrade (`Shobha Tyagi` och `2014`/`2026` enligt respektive källa; de är namn och årtal, inte översättningsbar löptext).

- Nya översättningar: **8**
- Rättade befintliga översättningar: **2**
- Icke översättbar upphovsmetadata återställd: **2**
- Poster ändrade jämfört med aktuell PO: **12**
- Slutlig fil: **76 översatta, 0 fuzzy, 0 oöversatta**
- Den uppdaterade filen skickades till Damned Lies API 2026-12-08 med kommentaren `Granskad och klar`. Aktivitetssidan visar den nya uppladdningen och 76/0/0. Inskickad fil och sammanslagen PO matchar den granskade filen för alla 76 aktiva poster. [API-svar](upload-response-2026-12-08.json) · [API-verifiering](api-postupload-verification-2026-12-08.json) · [aktivitetssida](activity-after-upload-2026-12-08.html) · [inskickad PO](submitted-current-2026-12-08.po) · [sammanslagen PO](submitted-current-merged-2026-12-08.po).

## GNOME-TM

TMX-gruppen `gnome:reviewed/gnome-music/main/help` synkades med samtliga 73 unika källtext–översättningspar i den färdiga PO-filen. De 80 tidigare katalogposterna ersattes: 8 gamla eller felaktiga par togs bort, 3 nya par lades till och 2 dubbletter rensades. XML-parsning, matchning mot PO-filen och gitleaks godkända. Uppdateringen pushades till `yeager/swedish-tm` på `main`, commit `a71fdfa6`. Se [TMX-rapporten](tmx-update-report.json).

## Validering

- `msgcmp --use-fuzzy reviewed.sv.po latest.pot`: godkänd
- `msgfmt --check --check-format`: godkänd
- `l10n-lint --language sv --reference latest.pot`: 0 fel, 1 varning. Varningen gäller den etablerade licenshänvisningen `Creative Commons Erkännande-DelaLika 3.0 Unported`, som börjar med liten bokstav eftersom den ingår i meningen ”under en …”.
- Egen kontroll av källnycklar, markup, formatplatshållare och radbrytningar: 0 avvikelser
- `hunspell -d sv_SE -l`: fyra flaggade former; samtliga undantag för egennamn/licensterminologi finns i [`hunspell-undantag.md`](hunspell-undantag.md).
- TM användes som stöd för **spellista**, **menyknapp**, **Lägg till i spellista**, **Ny spellista** och **Stjärnmärkta låtar**. TM-förslag godtogs inte automatiskt.

## Filer

- [PO före uppdatering från Damned Lies](original.sv.po)
- [Tidigare granskade PO, använd som bas för oförändrade strängar](previously-reviewed.sv.po)
- [Granskad PO mot senaste POT](reviewed.sv.po)
- [Unified diff](review.diff)
- [Senaste POT](latest.pot)
- [Aktivitetssida före ändringen](activity-current.html)
- [Radgranskningslogg, alla 76 POT-poster](review-audit.tsv)
- [Valideringsresultat](validation.json)
- [l10n-lint-resultat](l10n-lint.json)
- [Hunspell-indata och flaggade ord](hunspell-input.txt) · [undantag](hunspell-undantag.md)
- [TM-referensmatchningar](tm-reference-matches.json)
- [TMX-uppdateringsrapport](tmx-update-report.json)
- [Uppdateringsstatistik](statistics-before-validation.json)
- [Källfiler och commitmetadata](source/)

**Uppdateringen är inskickad och väntar på GNOME:s granskning.**
