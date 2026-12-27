# Andor’s Trail – lokal granskning

Ingen uppladdning till Weblate. Samtliga tre komponenter hade rapporterade Weblate-fel vid hämtningen. Publicering till projektet avvaktar att felen har åtgärdats.

- Källa: Andor’s Trail v0.8.19 (2026-11-11). Original, statistik och komponentstatus sparade per komponent.
- Game content: 25 205 strängar. Före 24 092 oöversatta, efter 0. 24 092 nya och 202 rättade befintliga strängar. Full PO, ändrings-PO och diff sparade.
- User interface: 650 poster, 202 ändrade eller tillagda. Nio källposter med translatable=false saknas även i originalet och har lämnats oförändrade.
- Glossary: 165 termposter, 18 ändrade, varav sju tidigare saknade svensk term. TBX och diff sparade.

Kontroller: msgfmt --check, xmllint och egen jämförelse av nycklar, delta, platshållare, markup och radbrytningar godkända. l10n-lint utan --gtk gav 0 fel. Varningar redovisas i respektive lint-rapport. Stavningskontrollen med svensk hunspell-sv-ordlista flaggar bland annat egennamn, sammansatta fantasitermer, böjningar, tekniska värden och avsiktligt utdragna läten. Flagglistor finns med i backupen och är inte automatiskt godkända ord. Inga ändringar har skickats till Weblate.
