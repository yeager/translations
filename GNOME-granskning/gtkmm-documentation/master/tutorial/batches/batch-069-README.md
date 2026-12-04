# Batch 069 — gtkmm-documentation/master/tutorial

- Granskad mot aktuell POT 2026-12-04, SHA-256 `b7fcf29a4e605434918e809bcfbec8167e7a1cb4db16f618cb1a5cb40a1844d6`; källrevision `b89295e22598db8697d1aa22dd528a103d956c9b`.
- 50 poster radgranskade: 32 översatta, 18 makro-/kodidentifierare kontrollerade och lämnade oförändrade.
- Full katalog efter batchen: 2 303 poster; 1 813 översatta, 0 fuzzy, 490 tomma. Av de tomma har 277 granskats och lämnats tomma eftersom de är tekniska identifierare/kod; 213 återstår att granska.
- `l10n-lint --language sv --reference ...` kördes utan `--gtk`: 0 fel, 5 dokumenterade varningar om översatta metavariabler i `<function>` och 1 informationsnotis för oförändrad makrorubrik. Metavariablerna är översatta enligt projektets terminologi; makron och kodexempel är bevarade.
- Egen kontroll av PO/POT-nycklar, DocBook-taggar, formatplatshållare och radbrytningar: 0 avvikelser. `msgfmt --check` kördes inte eftersom katalogen inte är färdig.
- Hunspell-SV: 99 flaggade förekomster, 65 unika token. Alla är kontrollerade och dokumenterade i `../hunspell-sv-undantag.md` och `hunspell-findings-batch-069.txt`; inga stavfel kvar.
- TMX uppdaterad med 32 granskade käll-/målpar, inga dubbletter. XML validerad; 292 839 enheter. Gitleaks: inga fynd. Commit `7de0b28ea36e28998bd931d0ee79bb10c37af43a` i `yeager/swedish-tm` main.
- Ingen inskickning till GNOME.
