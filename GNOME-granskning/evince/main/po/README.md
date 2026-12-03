# Evince — main/po (sv)

- Damned Lies-aktivitet: https://l10n.gnome.org/vertimus/evince/main/po/sv/
- Källkod: https://gitlab.gnome.org/GNOME/evince/-/tree/main/po
- Källkod hämtad från `main`, commit `201c8f11babeb66bcd23fd59f6f35b6a3efe7f5a` (2026-12-02).
- Damned Lies POT hämtad 2026-12-03; POT-datum `2026-12-02 19:18+0000`; SHA-256 `2075ea459aacca019a940b50e065427e69aed74b19d0c723c366d34034e7f613`.
- Aktivitetssidan visar 453 översatta, 0 fuzzy och 0 oöversatta. Ingen aktuell åtgärd finns. Nedladdad PO har samma 453 aktiva nycklar och översättningar som GNOME Git; PO-headerns revisionsdatum är 2026-08-10.
- Efter lokal granskning: 453 översatta, 0 fuzzy och 0 oöversatta.
- Nya översättningar: 0. Rättade befintliga översättningar: 129.

Alla 453 aktiva poster radgranskades. Rättningar omfattar bland annat `TrueType`/`PostScript`, naturligare svenska för sidnavigering och utskrift, förbättrade dokumentations- och dialogtexter, hjälpmedelsetiketten `page-label-entry` och korrekta icke-nordiska acceleratorer. `Outline` behåller etablerade Evince-termen **Översikt**. `Last-Translator` är Daniel Nylander <gnome@danielnylander.se>.

Validering: `msgcmp` och `msgfmt --check --check-format` godkända (453 översatta meddelanden). `l10n-lint --language sv` gav 0 fel och 1 varning: svenskans oförändrade pluralform `jobb` i båda formerna. Linteranmärkningar om acceleratorernas position är informativa; acceleratorerna finns kvar. Inga acceleratorer använder å, ä eller ö. Egna kontroller av platshållare, markup, radbrytningar och acceleratorantal gav 0 fel. Linter kördes utan `--gtk`.

Hunspell kontrollerades med den svenska `sv_SE`-ordlistan (`hunspell -d sv_SE -l`). Rimliga undantag är produkt- och formatnamn (Evince, DjVu, PostScript, TrueType, SyncTeX, TIFF, XPS), MIME-/API-termer och förkortningar (URI, MIME, MiB, CID, FD, F7, CBR/CBT/CBZ/CB7), kommandon och bibliotek (`evince`, `fontconfig`, `libarchive`) samt tekniska svenska sammansättningar som `sidcache`, `sidetikett` och `höger-till-vänster-läsriktning`. Se [hunspell-undantag.md](hunspell-undantag.md).

GNOME-TM uppdaterad till `main`: 449 unika källa–mål-par lagrade för den granskade katalogen och 131 äldre Evince-poster korrigerade. Commit: `824d9ed1e9c4a64398b5cf5749315edb6ac88be7`.

Katalogen är **klar lokalt**. Ingen ändring har skickats till Damned Lies.
