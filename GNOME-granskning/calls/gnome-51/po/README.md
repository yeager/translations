# Calls — `gnome-51/po` — svensk radgranskning

- Aktivitetssida: <https://l10n.gnome.org/vertimus/calls/gnome-51/po/sv/>.
- Gren: `gnome-51`. Källkod kontrollerad i GNOME:s `calls`-förvar, commit `d3a2a2242fef42f2e210c564e0220857e575f40c` (2026-10-12).
- Senaste POT hämtades 2026-11-29. SHA-256: `d81fdcc879f44675098eaf9bcfbf776bfab9d93d18270473eb40468180b3186e`.
- Damned Lies före och efter granskningen: 122 översatta, 0 fuzzy, 0 oöversatta. Inga pågående åtgärder eller reservationer.
- Alla 122 poster jämfördes med den nyligen granskade `main`-katalogen. 119 formuleringar återanvänder den granskade mallen; tre avvikelser granskades och rättades. Den felaktiga översättningen av `Account is online` sade att kontot var frånkopplat; källkoden visar att strängen avser `CALLS_ACCOUNT_STATE_ONLINE`, så den är nu **Kontot är anslutet**. De två modem-/D-Bus-statusarna följer samma naturliga formulering som `main`.
- 3 befintliga översättningar ändrades, 0 nya tillkom. Den lokala katalogen är 122/122 komplett och fuzzy-fri.
- `Last-Translator`: Daniel Nylander <gnome@danielnylander.se>.

## Validering

- `msgfmt --check --check-format --statistics`: godkänd, 122 översatta meddelanden.
- `msgcmp` mot senaste POT: godkänd.
- `l10n-lint --language sv`: 0 fel, 0 varningar. Informationsnotiser gäller personnamn, acceleratorplacering och formateringsgränser.
- Egen kontroll: inga nyckel-, platshållar-, markup-, länk-, URL- eller acceleratoravvikelser. Ingen accelerator använder å, ä eller ö.
- Hunspell kördes med svensk `sv_SE`-ordlista. Okända ord är personnamn, tekniska termer/protokoll (`PSTN`, `USSD`, `TLS`), källans booleska literal `true` och svenska tekniska sammansättningar som `Avinitiering`, `Mediakryptering`, `orsakskod` och `VoIP-konton`. De listas i `hunspell-unknown.txt`; vanliga stavfel hittades inte.
- `swedish-tm` användes som stöd. Den gemensamma `main`-granskningen användes för att slippa granska samma 119 strängar en gång till.

## Filer

- `calls.gnome-51.sv.original.po`: PO hämtad före granskningen.
- `calls.gnome-51.sv.reviewed.po`: komplett, granskad PO.
- `calls.gnome-51.sv.review.diff`: unified diff.
- `latest-2026-11-29.pot`: senaste POT.
- `activity-before.html` och `activity-after.html`: Damned Lies-status före och efter.
- `validation.json`, `l10n-lint.json`, `hunspell-unknown.txt`: valideringsunderlag.

Ingen fil har skickats in till GNOME.

## Terminologirättelse 2026-11-29 — sv

- 2 befintliga översättningar ändrade till **insticksmodul/insticksmoduler**. Tekniska identifierare, kod, filnamn, platshållare och länkmål är bevarade.
- Sammanlagt 5 katalogposter skiljer sig från arkiverat original. Den här terminologigenomgångens korrigeringar har inte skickats till GNOME.
