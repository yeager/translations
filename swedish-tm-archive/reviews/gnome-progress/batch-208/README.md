# Batch 208 — gimp-help/master/dialogs — 2026-11-30

Radgranskade 20 rader mot aktuell POT, Damned Lies-katalog, GIMP Help-källkod och GNOME:s svenska översättningsminne. Aktuell upstream-kod är `GNOME/gimp-help` commit `f9e0d91edf99c901a6e61ca793f6c9216cd38fc3`. Samtliga 20 nycklar hade exakta källträffar i TM; förslagen kontrollerades manuellt mot sammanhanget.

**Resultat:** 17 nya översättningar och 3 befintliga fuzzy-översättningar rättade och avfuzzade. Fem förslag i lokala utkast gjordes mer idiomatiska eller precisa. Katalogtäckningen ökade till **2 621/3 170 unika strängar granskade; 549 återstår**.

**Validering:** batchens l10n-lint: 0 fel, 0 varningar, 2 informationsnotiser om gränstecken när `<quote>` flyttas enligt svensk ordföljd. Full katalog: 0 fel och 7 varningar, exakt samma varningar som batch 207-baslinjen. `msgcmp` och `msgfmt --check --check-format` godkända. Kontroll av DocBook-markup, länkmål, platshållare, URL:er och radbrytningar godkänd. Hunspell-SV kördes med `sv_SE`; undantagen listas i `hunspell-sv-undantag.md`. TM-import: 5 par tillagda, 5 befintliga TM-översättningar uppdaterade och 10 redan identiska (20/20 sparade i GNOME-TM).

**Upstream-status:** Damned Lies 271 översatta / 834 fuzzy / 2 302 oöversatta (3 407 totalt). Senaste POT SHA-256 `b0815a6cd893372f231d093d843cf55e5c224e708c4e7ccf73ef4b5a25d6b55f`. Ingen GNOME-inskickning har gjorts.
