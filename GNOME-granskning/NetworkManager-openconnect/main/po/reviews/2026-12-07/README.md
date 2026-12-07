# NetworkManager-openconnect — svensk granskning av `main/po`

Granskad rad för rad mot den aktuella svenska PO-filen och senaste Damned Lies-POT, hämtade 2026-12-07. Källkoden granskades i checkout `networkmanager-openconnect` på commit `2e032f8d416e12b0914e179f538ad142e12259ef`.

## Resultat

| Mått | Före granskningen | Efter granskningen |
|---|---:|---:|
| Aktiva strängar | 1 665 | 1 665 |
| Översatta | 1 665 | 1 665 |
| Fuzzy | 0 | 0 |
| Oöversatta | 0 | 0 |
| Nya översättningar | — | 0 |
| Befintliga översättningar rättade | — | 312 |

Aktuell POT skapades 2026-06-17 och innehåller 1 665 poster. `msgcmp` bekräftar att nycklarna i den granskade PO-filen matchar POT-filen. Den aktuella PO-filen som hämtades från Damned Lies är byte-identisk med det arkiverade originalet (SHA-256 `ac03801bb13586337c4d1411624de7b46380618857bfd1ba24338edd604ed231`). Damned Lies visar den tidigare uppladdade versionen från 2026-12-03, åtgärd 1583618, med 1 665/0/0. De 312 rättelserna skickades in 2026-12-07 i åtgärd 1584414 med kommentaren ”Granskad och klar”. Den sammanslagna filen matchar den granskade filen exakt.

## Validering

- `msgcmp reviewed.sv.po latest.pot`: godkänd.
- `msgfmt --check --check-format`: godkänd, 1 665 översatta meddelanden.
- `l10n-lint --language sv --reference latest.pot`: 0 fel, 0 varningar. Före granskningen: 12 fel och 22 varningar.
- Egen kontroll av PO/POT-nycklar, radbrytningar och markup: godkänd, inga avvikelser.
- Platshållare och C-formatsträngar: kontrollerade med `msgfmt --check-format`.
- Den enda skillnaden i antalet understreck är en översättningsbar metavariabel: `field_name` översattes till `fältnamn`. Det är inte en accelerator.
- Hunspell-SV kördes på ändringsmängden. Kvarvarande okända ord är dokumenterade i [HUNSPELL-UNDANTAG.md](HUNSPELL-UNDANTAG.md); de avser verifierade tekniska termer, produktnamn och svenska sammansättningar.
- Terminologin kontrollerades mot `swedish-tm`, bland annat VPN-anslutning, gateway, cookie, socket och TLS-handskakning.

## Swedish TM

Alla 1 665 granskade källtext–översättningspar finns i GNOME-TM under projektet `gnome:reviewed/networkmanager-openconnect/main/po`. Ändringen verifierades mot den granskade PO-filen och sparades på `main` i [yeager/swedish-tm](https://github.com/yeager/swedish-tm/commit/4bece98a) (commit `4bece98a`). TMX-SHA-256: `1e954dd57ecfbd0528b7430b013c1e076f68efca8971b11819a56aba4e67b468`.

## Arkivfiler

- [Original från Damned Lies](original.sv.po)
- [Aktuell live-PO, byte-identisk med originalet](live-current.sv.po)
- [Senaste POT](latest.pot)
- [Granskad PO](reviewed.sv.po)
- [Unified diff](review.diff)
- [Ändringslista](reviewed-changes.json)
- [Aktivitetssida från Damned Lies](activity-current.html)
- [Aktivitetsstatus](activity-status.json)
- [Lint före granskning](l10n-lint-before.json)
- [Lint efter granskning](l10n-lint-final.json)
- [Egen validering](custom-validation.json)
- [Hunspell-indata](hunspell-input.txt) och [okända ord](hunspell-unknown.txt)
- [Hämtnings- och granskningssummor](SHA256SUMS)

Den granskade filen är sparad lokalt och arkiverad i `yeager/translations/GNOME-granskning`. Ingen ny fil har skickats till Damned Lies.

## Inskickningskontroll

- [Aktivitetssida efter uppladdning](activity-after-upload.html)
- [Sammanslagen PO-fil](uploaded-merged.sv.po)
- [Verifiering](submission-verification.json)
