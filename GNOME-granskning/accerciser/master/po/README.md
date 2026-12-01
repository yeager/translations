# accerciser — master — svenska UI

- GNOME-status före granskning: 255 översatta, 0 fuzzy, 0 oöversatta.
- Aktuell POT: 2026-11-25 05:05 UTC; hela svenska PO jämfördes mot den.
- GNOME-aktivitet: <https://l10n.gnome.org/vertimus/accerciser/master/po/sv/>
- Granskning: samtliga 255 strängar radgranskade. Terminologin för insticksmoduler och tillgänglighetsobjekt gjordes konsekvent; tydligt oidiomatiska eller missvisande texter rättades.
- Ändringar jämfört med arkiverat original: 0 nya översättningar och 60 korrigerade befintliga. Den här uppdateringen skiljer sig på 59 översättningar från den tidigare inskickade filen (åtgärd 1582370).
- Slutlig lokal status: 255 översatta, 0 fuzzy, 0 oöversatta.
- Validering: `msgfmt --check --check-format` och `msgcmp --use-fuzzy` godkända. `l10n-lint --language sv --reference` rapporterar 0 fel och 0 varningar; kvarvarande informationsnotiser gäller acceleratorer vars position flyttats i svensk text och en oförändrad källidentisk numerisk etikett. Egen kontroll av platshållare, pluralformer, radbrytningar och acceleratorer godkänd; inga aktiva nordiska acceleratorer (`_ä`, `_å`, `_ö`).
- Hunspell-SV kördes på hela katalogen. De 49 flaggade tokens som kontrollerades är produkt-/projektnamn (`Accerciser`), tekniska identifierare och formatnamn (`AT-SPI`, `IPC-version`, `URI`, `TableCell`, `rolename`, `num1`–`num2`, `BSD`, `COPYING`, `NOTICE`), korrekta sammansättningar (`insticksmodulvyer`, `nederpanelen`, `IPython-konsol`, `MDI-Z-ordning`) samt fragment som uppstår när verktyget delar acceleratorer, markup och radbrytningar (`Ö_vervaka` → `vervaka`). Inga vanliga stavfel hittades.
- Översättarmetadata: `Daniel Nylander <gnome@danielnylander.se>`, 2026-11-26.
- GNOME-inskick: uppladdad 2026-12-01 med ”Granskad och klar” (åtgärd 1583000). Sammanslagen PO är 255/0/0 och matchar granskad fil.

## Terminologirättelse 2026-11-29 — sv

- 1 befintlig översättning ändrade till **insticksmodul/insticksmoduler**. Tekniska identifierare, kod, filnamn, platshållare och länkmål är bevarade.
- Sammanlagt 60 katalogposter skiljer sig från arkiverat original. Den här terminologigenomgångens korrigeringar har inte skickats till GNOME.

- Senaste POT hämtades igen 2026-12-01; 255/0/0, `msgcmp` och `msgfmt --check --check-format` passerar. `l10n-lint --language sv` utan `--gtk`: 0 fel och 0 varningar.
- Inskickad sammanslagen fil: [accerciser.master.sv.merged-1583000.po](accerciser.master.sv.merged-1583000.po), identisk i aktiva översättningar med granskad fil.
