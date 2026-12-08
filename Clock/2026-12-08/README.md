# Clock – svensk L10n (2026-12-08)

Den encommitiga `l10n/sv-clock-reminder-wording` integrerades direkt på `main` och dess ref togs bort.

Granskade ändringar: tydligare svensk gestinstruktion, `senarelägga` för snooze, naturligare `Skapandeordning`, rättad alarmstatus och en idiomatisk notifiering för namngivna timers. `%s`-platshållarna är bevarade. Innehållet i timerkoden bekräftar att `%s` är timerns namn.

Verifiering: XML-filen parsades, alla fem strängar kontrollerades, och hunspell-sv hittade inga stavfel i dem.

Katalogkopia: [`strings.xml`](./strings.xml)
