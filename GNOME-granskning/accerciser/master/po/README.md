# accerciser — master — svenska UI

- GNOME-status före granskning: 255 översatta, 0 fuzzy, 0 oöversatta.
- Aktuell POT: 2026-11-25 05:05 UTC; hela svenska PO jämfördes mot den.
- GNOME-aktivitet: <https://l10n.gnome.org/vertimus/accerciser/master/po/sv/>
- Granskning: samtliga 255 strängar radgranskade. Terminologin för insticksmoduler och tillgänglighetsobjekt gjordes konsekvent; tydligt oidiomatiska eller missvisande texter rättades.
- Ändringar: 0 nya översättningar, 59 korrigerade befintliga översättningar.
- Slutlig lokal status: 255 översatta, 0 fuzzy, 0 oöversatta.
- Validering: `msgfmt --check --check-format` och `msgcmp --use-fuzzy` godkända. `l10n-lint --language sv --reference` rapporterar 0 fel och 0 varningar; kvarvarande informationsnotiser gäller acceleratorer vars position flyttats i svensk text och en oförändrad källidentisk numerisk etikett. Egen kontroll av platshållare, pluralformer, radbrytningar och acceleratorer godkänd; inga aktiva nordiska acceleratorer (`_ä`, `_å`, `_ö`).
- Hunspell-svenska: inga uppenbara stavfel i ändringarna. Ordboken markerar produktnamnet `Accerciser`, projektets fackterm `insticksmodul` med böjningar, `nederpanelen` och acceleratorordet `vervaka`; dessa är rimliga undantag.
- Översättarmetadata: `Daniel Nylander <gnome@danielnylander.se>`, 2026-11-26.
- GNOME-inskick: inget — enligt arbetsinstruktionen.

## A11y-terminologi, 2026-11-28

Efter den fullständiga granskningen rättades 14 strängar mot aktuell svensk terminologi: *accessibility* återges med *hjälpmedel*, och *accessible object* med *hjälpmedelsobjekt*. `Accessible Role` i relaterade AT-SPI-kataloger är *hjälpmedelsroll*. l10n-lint rapporterade 0 fel/varningar; Hunspell flaggade endast produktnamnet `Accerciser` och protokollnamnet `AT-SPI`. `msgfmt --check --check-format` och `msgcmp --use-fuzzy` godkändes mot aktuell POT. Inget skickades till GNOME. Korrigeringsdiff: `accerciser-master-a11y-terminology-2026-11-28.diff`; den tidigare granskade PO-versionen finns i Git-historiken (dd0a70a52205).


- **GNOME-inskick:** 2026-11-29 via Damned Lies API efter aktuell POT/PO-kontroll och reservation. Uppladdad fil har 255/0/0, 62 ändrade målsträngar och kommentaren `Granskad och klar`. Aktivitetssidan visar åtgärden; den sammanslagna inskickade PO:n matchar den granskade filen. Current translated PO är ännu inte uppdaterad; se separat snapshot.
