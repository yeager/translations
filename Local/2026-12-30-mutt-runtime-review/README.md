# Mutt PR 19 – svensk körningskontroll

PR-huvud bf94f71641500f2a326da6086e49e97d7b68ed88 byggdes lokalt med ncursesw och NLS. En isolerad prefixkatalog användes. Gettext-makron och config.rpath hämtades från lokalt uppackade byggberoenden. `make -j4` slutfördes.

Den svenska PO-filen kompilerades med msgfmt till prefixets sv/LC_MESSAGES/mutt.mo. Med sv_SE.UTF-8 och en lokal testbrevlåda visade Mutt frågan ”Avsluta Mutt?” med ja och nej. Pexpect verifierade att n stannade kvar och j avslutade med kod 0. Systemets svenska YESEXPR och NOEXPR stöder dessa tangenter.

Kör mutt-swedish-runtime.py med byggkatalogen som argument. Där ska finnas mutt, local/Mail och test-mailbox. Testet kräver pexpect, svensk systemlokal och den kompilerade svenska katalogen i byggens prefix.

Kontrollen omfattar en interaktiv fråga. Övriga funktioner och valfria byggbibliotek verifierades inte. Ingen PR-ändring behövdes.
