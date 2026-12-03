# GIMP-hjälp: verktyg för transformering

- Modul/branch: `gimp-help/master/toolbox~transform`
- Damned Lies: https://l10n.gnome.org/vertimus/gimp-help/master/toolbox~transform/sv/
- POT: `latest-2026-12-03.pot` (genererad 2026-12-03 07:08 UTC; SHA-256 `2be1b2dab0307a13dd8239d6c427bb7cdf408f65ec0634180cf37aa86f0161e6`)
- Granskad: 2026-12-03
- Status: helt granskad och komplett lokalt; inte inskickad till Damned Lies.

## Statistik

| Läge | Totalt | Synliga texter | Bildmetadata |
| --- | ---: | ---: | ---: |
| Före (aktuell PO) | 596 | 494 | 102 |
| Översatta före | 44 | 44 | 0 |
| Luddiga före | 112 | 33 | 79 |
| Tomma före | 440 | 417 | 23 |
| Efter: översatta | 596 | 494 | 102 |
| Efter: luddiga | 0 | 0 | 0 |
| Efter: tomma | 0 | 0 | 0 |

- 417 synliga tomma strängar fick svensk text.
- 33 befintliga synliga fuzzy-poster granskades: 32 texter korrigerades och en behölls oförändrad men fuzzy-markeringen togs bort.
- Sex redan översatta synliga strängar fick tydliga rättelser, bland annat uppdaterades GIMP-termerna **Shear → Skeva/skevning** och **Path → Bana** enligt aktuell granskad GIMP-terminologi.
- 123 exakta källnycklar matchade granskningen 2026-11-23; 115 mål återanvändes oförändrade och 8 justerades för tydliga terminologiska eller översättningsfel.
- Alla 102 `@@image:`-metadata synkades mot den senaste POT-filen.
- Totalt ändrades 558 aktiva PO-poster. GNOME-TM på GitHub `main` uppdaterades: 486 poster tillagda och 5 äldre måltexter korrigerade; alla 494 strängar finns nu i modulkontexten. TM-commit `4d97825`. Inget har skickats till GNOME.

## Validering

- `msgcmp` mot aktuell POT: godkänd; PO-nycklarna matchar POT.
- `msgfmt --check --check-format --statistics`: godkänd, 596 översatta meddelanden.
- `l10n-lint --language sv`: 0 fel, 2 varningar. Varningarna är falska positiva: upprepat *Visa* i den korrekta menyvägen *Visa → Visa alla*, och bindestreck i versionsnumret i käll-URL:en `gimp-2-10-18`.
- Egen kontroll: 0 avvikelser i DocBook-taggar, platshållare, formatplatshållare eller acceleratorunderstreck.
- `hunspell -d sv_SE -l`: alla träffar granskades; rimliga tekniska undantag finns i `hunspell-undantag-2026-12-03.md`.

## Filer

- Original: `gimp-help.master.toolbox-transform.sv.original-2026-12-03.po`
- Granskad: `gimp-help.master.toolbox-transform.sv.reviewed-2026-12-03.po`
- Unified diff: `gimp-help.master.toolbox-transform.sv.diff`
- Aktuell POT: `latest-2026-12-03.pot`
- Aktuell upstream PO: `current-2026-12-03.po`
- GNOME-aktivitetssida: https://l10n.gnome.org/vertimus/gimp-help/master/toolbox~transform/sv/
- Rättelser och validering: `review-batches/`
