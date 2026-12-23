# Deepin File Manager: Transifex granskning

Datum: 2026-12-23.

Den tidigare fullständiga radgranskningen omfattade 6 248 källrader (2026-12-15). Aktuell källavstämning visar 6 248 av 6 248 oförändrade källrader; inga nya, ändrade eller borttagna källor. I denna uppföljning radgranskades 73 ändrade svenska målsträngar (56 unika källtexter, 58 resurs/källtext-par). Alla 73 lästes tillbaka från Transifex efter ändring.

QA på de 73 målsträngarna: l10n-lint 0 fel och 0 varningar, `msgfmt --check` godkänd. l10n-lint har 10 informationsnotiser om flyttade Qt-menymarkörer och en flyttad platshållare; de är granskade. `svlang` har en längdnotis och flaggar specialtermen `TPM-säkerhetschipet`; den är avsiktligt sammansatt facksvenska. Hunspell flaggar samma fackterm och `ppna` från Qt-markören `Ö&ppna`; markören är inte löptext.

224 tomma målsträngar har fått granskade förslag men kan inte skickas in eftersom fyra äldre hårdvaruresurser har `accept_translations=false`: `hw--dde-file-manager-lib` (218), `hw--dde-disk-mount-plugin` (3), `hw--dde-desktop` (2) och `hw--dde-file-manager` (1). Förslagen finns i `locked-proposals.sv.po` och `locked-proposals.json`; de är inte inskickade.

Kontot har översättarroll för projektet. Transifex `reviewed`-flagga är därför fortsatt av för de 73 live-raderna; detta arkiv skiljer granskning från plattformens reviewer-godkännande.

Den aktuella projekt-TMX-filen finns här och i `yeager/swedish-tm`-rot. Den uppdaterades med granskade par per resurs och källtext.
