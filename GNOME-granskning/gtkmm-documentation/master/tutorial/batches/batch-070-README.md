# Batch 070 — gtkmm-documentation/master/tutorial

- Granskad mot aktuell POT 2026-12-04, SHA-256 `b7fcf29a4e605434918e809bcfbec8167e7a1cb4db16f618cb1a5cb40a1844d6`; källrevision `b89295e22598db8697d1aa22dd528a103d956c9b`.
- 50 poster radgranskade: 35 översatta och 15 makro-/kodidentifierare kontrollerade och lämnade oförändrade.
- Full katalog efter batchen: 2 303 poster; 1 848 översatta, 0 fuzzy, 455 tomma. Av de tomma har 292 granskats och lämnats tomma eftersom de är tekniska identifierare/kod; 163 återstår att granska.
- `l10n-lint --language sv` kördes på batchfilen utan `--gtk`: 0 fel, 3 dokumenterade varningar om översatta metavariabler i `<function>` och 1 informationsnotis för oförändrad makrorubrik. Egen kontroll av PO/POT-nycklar, DocBook-taggar, formatplatshållare och radbrytningar: 0 avvikelser.
- `msgfmt --check` kördes inte eftersom fullkatalogen ännu inte är komplett.
- Hunspell-SV (`hunspell -d sv_SE`): 89 flaggade förekomster, 61 unika token. Alla är kontrollerade och dokumenterade i `../hunspell-sv-undantag.md` och `hunspell-findings-batch-070.txt`; inga stavfel kvar.
- TMX uppdaterad med 35 granskade käll-/målpar, inga dubbletter. XML validerad; 292 874 enheter. Gitleaks fann inga läckor i batchen eller TMX. Commit `2ef0e9e897374789f2b03b4cd5f0a570e0090e74` i `yeager/swedish-tm` main.
- Ingen inskickning till GNOME.
