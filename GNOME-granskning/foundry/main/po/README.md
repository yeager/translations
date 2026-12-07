# Foundry — main — svensk radgranskning

- Damned Lies: [Foundry / main / po / Svenska](https://l10n.gnome.org/vertimus/foundry/main/po/sv/#1584321).
- Källkod: [GNOME/foundry, main](https://gitlab.gnome.org/GNOME/foundry/-/tree/main), commit `a7316ea18e8336287b6d41383052cb0c75c11aa4` (hämtad 2026-12-07).
- Aktuell POT: 451 poster, SHA-256 `38f17cd74aca0da80a7dcf5e2fa22e5e98e26a1f932d709d0a78b9c2be1de706`.
- Före granskning: 449 översatta, 1 luddig, 1 oöversatt. Efter granskning: 451 översatta, 0 luddiga, 0 oöversatta.
- Alla 451 poster radgranskades. 1 ny översättning lades till, 148 befintliga översättningar rättades och 1 korrekt fuzzy-markerad text godkändes utan textändring.
- Kvalitetsändringarna omfattar bland annat `forge` → `kodplattform`, konsekvent `pipeline` → `byggflöde`, `indentation` → `indrag`, rätt terminologi för klammerparenteser och Flatpak-dokumentationspaket. Foundry hålls som produktnamn. CLI-metavariabler översattes; formatsträngen `YYYY-MM-DD`, protokoll, programnamn och tekniska identifierare bevarades.

## Validering

- `msgcmp` mot aktuell POT: godkänd.
- `msgfmt --check --check-format --statistics`: godkänd, 451 översatta meddelanden.
- `l10n-lint --language sv --reference latest.pot` utan `--gtk`: 0 fel, 0 varningar, 3 informationsnotiser. Notiserna gäller den svenska metavariabeln `ANTAL`, parentetisk förklaring till standardkatalogen och den längre men korrekta profilrubriken `Presentation`.
- Platshållar-/formatkontroll: 17 formatposter kontrollerade, 0 avvikelser. Markup: inga poster, 0 avvikelser. Inga GTK-acceleratorer förekommer.
- Hunspell-SV flaggade 54 produktnamn, tekniska ord, tangentnamn och svenska fackmässiga sammansättningar; inga vanliga stavfel hittades. Se [dokumenterade undantag](review-2026-12-07/hunspell-exceptions.md).

## Damned Lies

Uppladdad 2026-12-07 med kommentaren `Granskad och klar`, åtgärd [1584321](https://l10n.gnome.org/vertimus/foundry/main/po/sv/#1584321). Aktivitetssidan visar 451/0/0 och den sammanfogade filen matchar den granskade PO-filen semantiskt (451 aktiva poster, 0 fuzzy, 0 oöversatta). Damned Lies statistik-API:t fortsatte visa arkivets äldre 449/1/1 efter uppladdningen; aktivitetssidan och uppladdningens sammanfogade fil visar den skickade versionen.

## GNOME-TM

Efter granskningen uppdaterades den befintliga Foundry-scope i `sv-gnome.tmx`: 694 tidigare enheter med föråldrade eller motstridiga Foundry-förslag ersattes med de 451 aktuellt granskade käll-/målparen. TMX valideras efter synkningen; commit och Gitleaks-resultat redovisas i [TM-rapporten](review-2026-12-07/tm-update-report.json).

## Filer

- [Original PO](foundry.main.sv.original-2026-12-07.po)
- [Granskad PO](foundry.main.sv.reviewed-2026-12-07.po)
- [Unified diff](foundry.main.sv.review-2026-12-07.diff)
- [Aktuell POT](foundry.main.latest-2026-12-07.pot)
- [Radgranskningsjournal, alla 451 poster](review-2026-12-07/row-review.json)
- [QA-resultat](review-2026-12-07/qa-results.json)
- [Upload-verifiering](review-2026-12-07/upload-verification.json)
