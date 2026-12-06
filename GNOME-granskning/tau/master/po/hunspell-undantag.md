# Tau: Hunspell-undantag

Kontrollerat med `hunspell -d sv_SE`. Följande flaggningar är inte stavfel:

- **Produkt- och personnamn:** Tau/Taus, xi, Rust, GTK, Cogitri, Gleb, Thomsen och Vassiljev.
- **Sökord/identifierare:** `gxi` är programmets sökord; `true` är ett booleskt kodvärde. `XDG_DATA_DIR`, `translate-tabs-to-spaces` och `xi-syntect-plugin` behålls som exakta identifierare och tas bort ur stavningsunderlaget.
- **Svenska sammansättningar och böjningar:** flikhistoriken, namnlist/namnlisten, redigeringsvy/redigeringsvyn, skalprogrammet, tabbstopp, tabbtecken, tabbstorlek, vygränsen och vyhöjd.
- **Verbform:** *Radbryt* är imperativformen i användargränssnittet.

Bindestrecksammansättningar delades upp i sina svenska ordled före stavningskontrollen. Därför räknas inte lösryckta delar som ”-sträng” som undantag.
