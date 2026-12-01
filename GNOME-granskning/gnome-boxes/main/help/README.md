# GNOME Boxes — `main/help` — svensk radgranskning

- Aktivitetssida: <https://l10n.gnome.org/vertimus/gnome-boxes/main/help/sv/>.
- Gren: `main`. Källkod kontrollerad i GNOME:s `gnome-boxes`-förvar, commit `977d0471f0294276e81c7daec6c2dc6254f4165a` (2026-11-27).
- Aktuell POT kontrollerad 2026-11-30; serverns Last-Modified är 2026-11-27 13:45 UTC. POT-filerna hämtade 2026-11-29 och 2026-11-30 är identiska. SHA-256: `84e3d3875d94072676268ef166ea7cdb74566bd20969f7620da2e2fc23f8d061`.
- Damned Lies före och efter granskningen: 232 översatta, 1 fuzzy, 0 oöversatta av 233. Aktivitetssidan visar inga pågående åtgärder. Den fuzzy-markerade texten ändrade källans `https://win.useboxes.org` till en annan adress; granskad text återställer källans URL exakt.
- Alla 233 poster radgranskades mot senaste POT. 148 befintliga översättningar rättades, 0 nya strängar tillkom. Den lokala filen har 233 översatta, 0 fuzzy och 0 oöversatta poster.
- GNOME Boxes terminologilista användes: *box* i användartext översätts med **virtuell maskin**, *guest* med **gästsystem** och *host* med **värdsystem/värddator**. Produktnamnet Boxes och tekniska identifierare behålls. Matchande poster i `swedish-tm` användes som stöd, utan automatisk godkänning.
- `Last-Translator`: Daniel Nylander <gnome@danielnylander.se>.

## Validering

- `msgfmt --check --check-format --statistics`: godkänd, 233 översatta meddelanden.
- `msgcmp` mot senaste POT: godkänd.
- `l10n-lint --language sv`: 0 fel. Två varningar gäller avslutande punkt i två fullständiga svenska meningar där engelska källfragment saknar punkt; punkterna behålls för svensk meningsinterpunktion. Informationsnotiser om gränstecken, kommandon och orörda tekniska namn är dokumenterade i `l10n-lint.json`.
- Egen kontroll: alla nycklar matchar POT; inga platshållar-, markup-, länk- eller URL-avvikelser. Fil- och länkadresser bevaras exakt; inga acceleratorer förekommer i katalogen.
- Hunspell kördes med svensk `sv_SE`-ordlista. Okända ord är GNOME-/Libvirt-termer, produktnamn, BIOS-menynamn, kommandon, domäner och svenska sammansättningar som *avbildsfil*, *domänkonfiguration*, *initskript*, *samlingsvyn* och *virtualiserare*. De finns i `hunspell-unknown.txt`; inga kvarvarande vanliga UI-stavfel identifierades.

## Filer

- `gnome-boxes.main.help.sv.original.po`: PO hämtad före granskningen.
- `gnome-boxes.main.help.sv.reviewed.po`: komplett, granskad PO.
- `gnome-boxes.main.help.sv.review.diff`: unified diff.
- `latest-2026-11-29.pot`: senaste POT.
- `activity-before.html` och `activity-after.html`: Damned Lies-status före och efter.
- `validation.json`, `l10n-lint.json`, `l10n-lint-submit.json`, `hunspell-unknown.txt`, `hunspell-input-submit.txt`, `hunspell-unknown-submit.txt`, `api-post-upload-2026-12-01.json`, `tm-lookup.json`, `tm-update.json`: validerings-, API- och TM-underlag.

Uppladdad till Damned Lies 2026-12-01 (åtgärd 1582911) med kommentaren ”Granskad och klar”. Aktivitetssidan visar uppladdad fil jämförd mot utvecklingsgrenen till 233/0/0. API:ts aktuella PO-statistik är ännu 232/1/0; den har inte hunnit uppdateras efter uppladdningen. 233 granskade enheter lades till GNOME-TM i `swedish-tm/sv-gnome.tmx` under kontexten `gnome:reviewed/gnome-boxes/main/help`.
