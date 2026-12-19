# Stavningsundantag — OpenProject release/js-en.yml

- `%{column}` och `%{difference_in_days}` är exakt bevarade programvariabler. Hunspell flaggar engelska variabelnamnsdelar i dessa platshållare; de är inte synlig svensk brödtext och ska inte översättas.
- Crowdin QA gav inga flaggor efter att `Pagination navigation` ändrades till `Navigering mellan sidor`.
- I den kompletta API-projektionen flaggar Hunspell även befintliga dolda rader och produkt-/tekniktermer. Dessa rader tillhör andra sammanhang och ändrades inte här.
