# GNOME Software — gnome-51 — gränssnitt

- **Damned Lies:** [gnome-software/gnome-51/po/sv](https://l10n.gnome.org/vertimus/gnome-software/gnome-51/po/sv/)
- **Aktuell POT:** hämtad 2026-12-04, SHA-256 `b9c2b2b46aa797a4fc174a6f2d2889bf1e2be7b6cc2b7531dbe188c1fd2e13fe`; 1 180 poster.
- **Utgångsstatus från API:** 1 180 översatta, 0 fuzzy, 0 oöversatta.
- **Radgranskning:** 1 180/1 180 poster granskade mot POT och aktuell källkod. 1 164 oförändrade rader återanvändes från den färska `main`-granskningen; 2 variantformuleringar behölls efter separat bedömning.
- **Ändringar:** 0 nya översättningar, 14 befintliga poster rättade. Exempel: `codec`/`codecs` följer användarens terminologi `kodek`/`kodekar`, AppStream skrivs med produktens versalisering, stavfelet `förebereda` rättades, och engelska ord översattes i progress- och firmwaretexter.
- **Översättarmetadata:** `Daniel Nylander <gnome@danielnylander.se>`.
- **Källkodskontext:** relevanta gnome-51-filer sparade i `source-context/`; PO-kommentaren och `org.gnome.software.gschema.xml` instruerar uttryckligen översättare att lokalisera Wikipedia-länken. Därför används svenska Wikipedia trots `l10n-lint`-varningen om ändrad URL.

## Statistik

| Fil | Översatta | Fuzzy | Oöversatta | Granskade | Kvar att granska | Rättade | Nya |
|---|---:|---:|---:|---:|---:|---:|---:|
| Före granskning | 1 180 | 0 | 0 | – | – | – | – |
| Granskad PO | 1 180 | 0 | 0 | 1 180 | 0 | 14 | 0 |
| Damned Lies API efter uppladdning | 1 180 | 0 | 0 | – | – | – | – |
| Sammanslagen PO från aktivitet 1583783 | 1 180 | 0 | 0 | 1 180 | 0 | 14 | 0 |

## Validering

- `msgfmt --check --check-format`: godkänd; `msgfmt --statistics`: 1 180 översatta meddelanden.
- `msgcmp --use-fuzzy` mot senaste POT: godkänd.
- `l10n-lint --language sv --reference … --glossary glossary.tsv` (utan `--gtk`): 0 fel, 7 varningar och 19 informationsnotiser. Varningarna är dokumenterade: en avsiktligt lokaliserad Wikipedia-länk enligt källkommentaren, fem korrekta identiska svenska pluralformer (`år`, `program`), och en idiomatisk meningsomformulering där svenskan inte behöver källans kolon. Informationsnotiserna gäller flyttade acceleratorer och en korrekt skillnad mellan singular- och pluralform. Acceleratorantal matchar i samtliga poster; inga `_ä`, `_å` eller `_ö` förekommer.
- Egen kontroll av källnycklar, pluralformer, printf-platshållare, markup, radbrytningar och acceleratorantal: 0 avvikelser. Den enda URL-ändringen är den språkversion som källkommentaren efterfrågar.
- Hunspell-SV (`hunspell -d sv_SE -l`): ett faktiskt stavfel (`förebereda`) rättades. De 86 unika återstående träffarna är tekniska namn, kod-/miljövärden, acceleratorfragment eller korrekta svenska sammansättningar; de är dokumenterade i [undantagslistan](hunspell-undantag-2026-12-04.md) och [ordlistan](hunspell-unique-2026-12-04.txt).
- Gitleaks: inga fynd i granskningsfilerna eller TMX-filen.

## Uppladdning och verifiering

Uppladdad till Damned Lies med kommentaren **Granskad och klar** (åtgärd [1583783](https://l10n.gnome.org/vertimus/gnome-software/gnome-51/po/sv/#1583783)). Aktivitetssidan visar 1 180/0/0. Den nedladdade sammanslagna PO-filen matchar den granskade filen exakt (0 översättningsskillnader).

API-statistiken visar 1 180/0/0, men den separata aktuella PO-endpointen serverar fortfarande filen före granskningen (14 översättningsskillnader mot granskat innehåll). Aktivitetens sammanslagna PO är verifierad och aktuell; skillnaden i direktendpointsvaren finns dokumenterad i [verifieringsrapporten](live-po-verification-2026-12-04.json).

## Filer

- [Originalfil](gnome-software.gnome-51.sv.original.po) · [granskad fil](gnome-software.gnome-51.sv.reviewed.po) · [unified diff](gnome-software.gnome-51.sv.review.diff)
- [Aktuell POT](gnome-software.gnome-51.latest-2026-12-04.pot) · [radgranskningsaudit](review-audit-2026-12-04.tsv) · [validering](final-validation-2026-12-04.json)
- [API-status före/efter](api-live-2026-12-04.json) · [uppladdningsverifiering](submission-verification-2026-12-04.json) · [TM-uppdatering](tm-update-report-2026-12-04.json)

GNOME-TM uppdaterades direkt på `github/yeager/swedish-tm` `main` (senaste commit `bf0e80fb`; TMX-SHA-256 `f114a0a7f9249d50ed7eb9407e0a91f788f90cd2f290b639f012e84e9e948787`). Granskade segment och rättade äldre mål verifieras i TM-rapporten.
