# EasyTAG — master/po (sv)

- Damned Lies: [svensk aktivitetssida](https://l10n.gnome.org/vertimus/easytag/master/po/sv/)
- Källkod: [GNOME/easytag](https://gitlab.gnome.org/GNOME/easytag), `master` commit `f7ca4c84cd8b513707ed5439fa6b348fc164780c` (2026-10-10).
- Senaste POT hämtad direkt från Damned Lies API 2026-12-03; 995 aktiva poster. API-bas: 995 översatta, 0 fuzzy, 0 oöversatta.
- Alla 995 poster radgranskades. 423 befintliga översättningar rättades; 0 nya översättningar. Granskad PO: 995/0/0 mot aktuell POT.
- `Last-Translator`: Daniel Nylander <gnome@danielnylander.se>.
- Terminologin för taggar, ljudspår, skannrar, mappar, filnamnsmasker och CDDB finns i [TERMINOLOGI.md](TERMINOLOGI.md).
- Swedish TM användes som stöd; träffarna kontrollerades manuellt. Felaktiga/olämpliga EasyTAG-poster skrivs över i projektkontext. Kontrollrapport: [swedish-tm-check-2026-12-03.json](swedish-tm-check-2026-12-03.json).

## Validering

- `msgcmp --use-fuzzy` mot senaste POT: godkänd.
- `msgfmt --check --check-format`: godkänd.
- `l10n-lint --language sv --reference POT`: 0 fel. En dokumenterad varning gäller källtexten `Misc.` som slutar med punkt, medan naturlig svenska är `Övrigt` utan punkt; två lintregler flaggar samma avsiktliga skillnad.
- Egen kontroll: 0 fel i platshållare, markup, acceleratorer och radbrytningar. Inga nordiska acceleratorer.
- Gitleaks på hela EasyTAG-underlaget: inga läckor. Hunspell-SV: 105 flaggade token granskades; undantagskategorier finns i [hunspell-sv-undantag-2026-12-03.md](hunspell-sv-undantag-2026-12-03.md), rålista i `hunspell-unknown-2026-12-03.txt`.
- TMX uppdaterad och pushad till `yeager/swedish-tm` main (commit `49e13b3b`; verifierad som förälder till aktuell remote main). 1 003 granskade enheter och 418 TM-konflikter ersattes efter kontroll. Gitleaks och XML-parsning godkända för TMX.

## Arkiv

- POT hämtad från Damned Lies: `easytag.master.pot`.
- Före granskning: `easytag.master.sv.original.po`.
- Efter granskning: `easytag.master.sv.reviewed.po`.
- Unified diff: `easytag.master.sv.review.diff`.
- Alla 995 aktiva poster med före/efter-värden: `review-audit-2026-12-03.tsv`.
- Käll-, API- ja POT-hashkontroll: `source-check-2026-12-03.json` och `api-before-2026-12-03.json`.

Inskickad till Damned Lies 2026-12-03 med kommentaren `Granskad och klar` (åtgärd 1583624). Aktivitetssidan visar 995/0/0; sammanslagna översättningar matchar den granskade filen.
