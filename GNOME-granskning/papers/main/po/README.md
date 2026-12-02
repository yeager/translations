# Papers `main/po` – svensk granskning

- Damned Lies: https://l10n.gnome.org/vertimus/papers/main/po/sv/
- Upstreamgren: `main`; upstream commit `f634480667d2b0bc7566ebbdf5c2b856fb870c31`.
- Senaste POT från Damned Lies: 2026-11-25 21:24 UTC; 493 aktiva källposter.
- Ursprunglig statistik på aktivitetssidan: 477 översatta, 13 fuzzy, 3 oöversatta.
- Granskad fil: 493/493 översatta, 0 fuzzy, 0 oöversatta.
- Radgranskning: samtliga 493 poster jämfördes med POT och aktuell `main`-källkod.
- Ändringar: 3 nya översättningar, 106 rättade befintliga översättningar och 13 fuzzy-poster avklarade. 109 PO-poster ändrade (fuzzy-avmarkeringar som inte ändrade text räknas inte extra).
- Header: `Last-Translator: Daniel Nylander <gnome@danielnylander.se>`.
- `msgcmp`: godkänd; `msgfmt --check --check-format`: godkänd.
- TM-stöd: GNOME-TM-träffar kontrollerades för sidcache, TrueType, inbäddade typsnitt, Public Domain, filbeskrivare, höger-till-vänster-dokument och signaturflödet; de bedömdes mot aktuell källkod.
- `l10n-lint --language sv --max-warnings 1`: 0 fel, 1 varning. Den enda varningen gäller att svensk singular och plural för `{} pending job(s) in queue` har samma översättning; det är korrekt eftersom `jobb` har samma form i båda numerusformerna.
- Platshållar-, plural-, markup- och acceleratorjämförelse: inga fel. Inga acceleratorer använder å, ä eller ö.
- Hunspell `sv_SE`: efter att formatering, mejladresser och tekniska identifierare rensats återstår bara accepterade undantag: gemena format-/produktord i desktop-nyckelord (`djvu`, `tiff`, `papers`) och korrekta sammansättningar (`Dokumentvy`, `höger-till-vänster-läsriktning`, `presentatörsläge`, `sidcache`, `sidetikett`, `Sidhantering`, `sidval`, `Textmarkörsnavigering`). Filformat, produktnamn, enheter, CLI-argument och identifierare kontrollerades strukturellt och skickades inte till stavningskontrollen.
- Uppladdning blockerad vid kontroll 2026-12-01: API visar reservation av Anders Jonsson från 2026-11-20 och endast `WriteAComment` är tillgänglig. API-statistiken är 477/13/3; senaste aktivitetssidan visar en tidigare inskickad fil 493/0/0. Ingen fil skickades in medan en annan översättare har reservationen.

Filerna `original`, `reviewed`, `POT`, `diff`, `review-audit.tsv`, lintresultat och Hunspell-lista bevarar underlaget för radgranskningen.

- Live-API och reservation: [API](api-current-2026-12-01.json), [åtgärder](actions-current-2026-12-01.json), [aktivitet](activity-current-2026-12-01.html).
## Live-status 2026-12-02

Aktiv reservation av Anders Jonsson. Live-API 2026-12-02 visar 477/13/3 och endast WriteAComment; katalogen är inte komplett i aktuell serverfil.
