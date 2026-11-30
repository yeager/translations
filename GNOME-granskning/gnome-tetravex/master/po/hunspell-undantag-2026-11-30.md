# Hunspell-undantag — GNOME Tetravex (sv)

Kontrollerat med `hunspell` och den installerade svenska ordlistan `sv_SE` i `tools/hunspell-sv`. Okända token i katalogen bedömdes manuellt:

- `Tetravex`, `Tetravex-gruppen`: produktnamn och avledning.
- `Hydén`, `Persenius`: personnamn i översättarkrediter.
- `orlek`, `pelregler`, `vbryt`: falska stavningsflaggor från accelerator-understrykning mitt i ord (`St_orlek`, `S_pelregler`, `A_vbryt`); visade UI-texter är ”Storlek”, ”Spelregler” och ”Avbryt”.
- `brädsida`, `slutförandetiden`: korrekta svenska sammansättningar; kontexten beskriver spelbrädet respektive tiden för att slutföra en omgång.
- `Extrudering`, `fs`: linter-/tokeniseringsartefakter eller tekniska/metadatatermer; ingen felstavning i synlig UI-text identifierades.

Inga övriga avvikelser i stavningskontrollen.
