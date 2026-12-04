# Batch 072 — gtkmm-documentation/master/tutorial

- Granskad mot aktuell POT 2026-12-04, SHA-256 `b7fcf29a4e605434918e809bcfbec8167e7a1cb4db16f618cb1a5cb40a1844d6`; källrevision `b89295e22598db8697d1aa22dd528a103d956c9b`.
- 50 poster radgranskade i avsnitten om grundtyper, handkodade källkodsfiler, initiering, C-API-problem, dokumentation och början av GNU FDL: 35 svenska texter och 15 tekniska typnamn/kodposter verifierade och lämnade oförändrade.
- Full arbets-PO efter batchen: 2 303 poster; 1 918 översatta, 0 fuzzy och 385 tomma. Av de tomma posterna har 322 granskats och lämnats oförändrade eftersom de är tekniska identifierare/kod; 63 poster återstår att granska.
- `l10n-lint --language sv` kördes utan `--gtk`: 0 fel, 0 varningar och 1 informationsnotis för det oförändrade licensnamnet `GNU Free Documentation License`. Egen kontroll av PO/POT-nycklar, DocBook-taggar i ordning, skyddade innehåll, platshållare och radbrytningar: 0 avvikelser.
- `msgfmt --check` kördes inte eftersom fullkatalogen ännu inte är komplett.
- Hunspell-SV (`hunspell -d sv_SE`): 40 flaggade förekomster, 37 unika token. Alla är kontrollerade och dokumenterade i `../hunspell-sv-undantag.md` och `hunspell-findings-batch-072.txt`; inga stavfel återstår.
- TM-sökningen gav 6 källträffar. Tre exakta svenska par återanvändes efter granskning; tre alternativ bedömdes inte passa den här kontexten. TMX fick 32 nya granskade par; XML validerad, 292 941 enheter. Gitleaks fann inga läckor i batchfilen eller TMX. TM-commit `08d70f0a801a5e24c2442d951ee36b5145ad2717` i `yeager/swedish-tm` main; Gitleaks-rapporten sparas i batchunderlaget.
- GFDL-avsnittet är ett svenskt arbetsutkast. De 63 återstående oöversatta posterna (källrader 11598–12043) är alla klausuler och tillägg i GNU FDL 1.3. GNU anger att en licensöversättning måste åtföljas av engelska originalet, och att engelska versionen styr licensvillkoren. Modulen är därför blockerad tills GNOME/underhållaren har bedömt hur originalet ska ingå och en svensk juridisk granskare har godkänt översättningen: <https://www.gnu.org/licenses/licenses.en.html>.
- Ingen inskickning till GNOME.
