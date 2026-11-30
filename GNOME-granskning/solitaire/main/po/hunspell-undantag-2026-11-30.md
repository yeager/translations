# Hunspell-undantag — Solitaire (sv)

Kontrollerat med `hunspell` och den installerade svenska ordlistan `sv_SE`. Ordlistans träffar har bedömts manuellt:

- `Kasthög`, `kasthögar`, `Vinnbarhetsvarningen`: korrekta svenska sammansättningar; ordlistan saknar dessa böjningsformer.
- `Solitaire`, `Tri-Peaks`, `Klondike`, `Klondyke`, `Freecell`, `Yukon`: produkt- och patiensnamn. De bevaras där de är egennamn eller tekniska spelnamn.
- `card`, `themes`, `gresource`: förekommer i utvecklardokumentation om nyckeln `card_themes` och GResources; de är källkodstermer, inte svensk användartext.
- `triple`, `peaks`: delar av patiensnamnet ”Triple Peaks”.

Inga stavfel i svenska användartexter hittades.
