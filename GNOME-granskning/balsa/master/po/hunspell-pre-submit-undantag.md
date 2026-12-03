# Hunspell-undantag – Balsa master gränssnitt

`hunspell-sv` lämnade 128 unika ord/ordformer som inte finns i ordlistan. Samtliga granskades i sitt sammanhang; inga vanliga svenska stavfel återstår. Undantagen är:

- Balsa, Autocrypt och andra produkt-/funktionsnamn.
- MIME-typer, protokoll, filändelser, e-posthuvuden och tekniska identifierare som ska stå oförändrade.
- Svenska sammansättningar och böjningar som ordlistan saknar, till exempel tekniska termer för e-post och kryptering.
- Korta UI-fragment och förkortningar som inte kan bedömas som fristående ord.

Den fullständiga granskade listan finns i `hunspell-unknown.txt`.
