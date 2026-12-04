# Batch 071 — gtkmm-documentation/master/tutorial

- Granskad mot aktuell POT 2026-12-04, SHA-256 `b7fcf29a4e605434918e809bcfbec8167e7a1cb4db16f618cb1a5cb40a1844d6`; källrevision `b89295e22598db8697d1aa22dd528a103d956c9b`.
- 50 poster radgranskade i avsnitten om `gmmproc`-medlemsmakron, parameterordning, valfria parametrar, utparametrar, strängparametrar och grundtyper: 35 nya svenska texter och 15 tekniska rubriker/kodexempel verifierade och lämnade oförändrade. De tekniska posterna är tomma i arbets-PO:n; lintfilen visar dem som källtext för att undvika falska fel om tomma översättningar.
- Full arbets-PO efter batchen: 2 303 poster; 1 883 översatta, 0 fuzzy och 420 tomma. Av de tomma posterna har 307 granskats och lämnats oförändrade eftersom de är makron, kod, identifierare eller exempel; 113 poster återstår att granska.
- `l10n-lint --language sv` kördes utan `--gtk`: 0 fel och 4 dokumenterade varningar, samtliga för avsiktligt översatta beskrivande metavariabler i `<function>`-syntax (`C++-namn`, `C-namn`, `C++-typ`, `C-typ`). Informationsnotiser gäller kodfragment/DocBook-gränser. Egen kontroll av PO/POT-nycklar, DocBook-taggar i ordning och radbrytningar: 0 avvikelser.
- `msgfmt --check` kördes inte eftersom fullkatalogen ännu inte är komplett.
- Hunspell-SV (`hunspell -d sv_SE`): 42 flaggade förekomster, 27 unika token. De granskades i sammanhang och dokumenterades i `../hunspell-sv-undantag.md` och `hunspell-findings-batch-071.txt`; inga stavfel återstår.
- TM-sökning gav inga exakta befintliga källträffar. TMX uppdaterad med 35 granskade käll-/målpar, inga dubbletter. XML validerad; 292 909 enheter. Gitleaks fann inga läckor i batchfilen eller TMX. Commit `b94403bd6e0ce1b275bbd995adeab6ffde62410d` i `yeager/swedish-tm` main.
- Ingen inskickning till GNOME.
