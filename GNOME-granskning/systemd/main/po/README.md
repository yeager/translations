# systemd — svensk granskning av `main/po`

- GNOME Damned Lies: https://l10n.gnome.org/vertimus/systemd/main/po/sv/
- Källgren: `main`; Git-commit: `a3664338f5857fba2ec2ced81b00ee4dda8fa7fb`.
- Senaste POT enligt aktivitetssidan: 24 oktober 2026; POT-header: 14 oktober 2026 04:24 UTC.
- Aktuell POT: `systemd.main.pot` (SHA-256 `43273bb5326dd11add2ddfa6fb44077637fb160686812641690eab43e2dd987d`).
- Statistik före granskning: 240 översatta, 0 fuzzy, 0 oöversatta.
- Granskning: 240/240 poster radgranskade mot POT och källfiler; 118 befintliga översättningar rättade, 0 nya; slutstatus 240/0/0.
- `Last-Translator`: Daniel Nylander <gnome@danielnylander.se>.
- Ändringarna är lokala och inte inskickade till Damned Lies.

## Validering

- `msgcmp systemd.main.sv.reviewed.po systemd.main.pot`: godkänd.
- `msgfmt --check --check-format`: godkänd utan varningar.
- `l10n-lint --language sv --reference systemd.main.pot`: 0 fel, 0 varningar, 0 anmärkningar. Körningen använde inte `--gtk`.
- Egen kontroll: 240 POT-nycklar matchar; inga tomma eller fuzzy poster; inga skillnader i platshållare, markup, radbrytningar, `&` eller `_`.
- Hunspell-SV: 26 flaggade ordtoken, alla förklarade som protokollnamn, facktermer eller tekniska sammansättningar i [undantagslistan](hunspell-exceptions.md).

## Underlag

Originalfilen, granskad fil och unified diff finns tillsammans med POT-filen och maskinläsbara valideringsresultat. Termerna *hemkatalog*, *inloggningsuppgifter*, *starthanterare*, *pseudoterminal*, *tillitsankare* och *FORCERENEW* har lagts till i GNOME:s [terminologilista](../../../TERMINOLOGI.md). DHCP-termen *FORCERENEW* följer [RFC 3203](https://www.rfc-editor.org/rfc/rfc3203.html); negativa DNSSEC-tillitsankare följer [RFC 7646](https://www.rfc-editor.org/rfc/rfc7646.html).

## Inskickning 2026-12-02

Uppladdad via Damned Lies med kommentaren ”Granskad och klar” (åtgärd 1583166). Sammanslagen PO-fil hämtad från aktivitetssidan: 240/0/0 och exakt samma översättningar som den granskade filen.
