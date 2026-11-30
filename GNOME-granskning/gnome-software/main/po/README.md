# gnome-software — main — svenska UI

- GNOME-status före granskning: 1180 översatta, 0 fuzzy, 1 oöversatt.
- GNOME-aktivitet: <https://l10n.gnome.org/vertimus/gnome-software/main/po/sv/>
- Granskad rad: `End of Life` → `Slutet av livscykeln`; två befintliga skiljeteckensfel.
- Åtgärd: Den oöversatta säkerhetsetiketten fylldes i, ett blanksteg före komma togs bort och ett felmeddelandes kolon bevarades idiomatiskt.
- Ändringar: 1 ny översättning och 5 korrigerade befintliga strängar, inklusive 3 efterhandskorrigeringar.
- Validering: `msgcmp --use-fuzzy` mot senaste POT och `msgfmt --check --check-format` godkända. `l10n-lint`: 0 fel, 5 varningar om idiomatiskt identiska svenska pluralformer; övriga acceleratornotiser är information.
- Dokumenterade undantag: identiska svenska pluralformer är idiomatiska för `år`, `program` och andra invariabla former. Källans URL är bevarad exakt.
- Översättarmetadata: `Daniel Nylander <gnome@danielnylander.se>`, 2026-11-22 00:00+0100.
- GNOME-inskick: uppladdad till Damned Lies 2026-11-23 efter reservation, med kommentaren `Granskad och klar` (`{"result":"OK"}`). Aktivitet 1581362 visar sammanslagning 1181/0/0.
- Slutlig lokal status: 1181 översatta, 0 fuzzy, 0 oöversatta.

## Aktuell POT- och inskickningskontroll (2026-11-27)

Den senaste POT innehåller 1181 poster (SHA-256 `71a85fdc585c540bf5626aafb9c1ec970b64516f94d51d673fbb8df87379b7ab`). Den granskade filen matchar POT enligt `msgcmp`; `msgfmt --check --check-format` godkänns. Aktivitet 1581362 och den sammanslagna PO-filen bekräftar 1181 översatta, 0 fuzzy och 0 oöversatta. Filens översättningstext stämmer post för post med den granskade filen. Damned Lies statistik-API visar fortfarande 1180/0/1. Ingen full omgranskning gjordes; eftergranskningen 2026-11-29 gällde kodekterminologi och konkreta lintfynd.


## Kodekterminologi, 2026-11-29

Kontrollerade igen mot senaste POT (`latest-pot-2026-11-29.pot`, SHA-256 `71a85fdc585c540bf5626aafb9c1ec970b64516f94d51d673fbb8df87379b7ab`) och aktivitetssidan (`activity-2026-11-29.html`). Korrigerade `No addon codecs are available for the %s format.` till `Inga tilläggskodekar finns tillgängliga för formatet %s.` och `Codecs page` till `Sida om kodekar`. Filen är komplett 1181/0/0; totalt 5 befintliga översättningar korrigerade och 1 ny översättning från granskningen. De tre efterhandskorrigeringarna (två kodektermer och URL:en) är lokala och väntar på inskickning.

- Hunspell-undantag: `tilläggskodekar` är en korrekt svensk sammansättning och plural av *kodek*, trots att den installerade `sv_SE`-ordlistan inte känner igen ordet.
