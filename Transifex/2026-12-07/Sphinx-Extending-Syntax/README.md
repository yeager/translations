# Sphinx – utöka syntaxen

Granskade alla 45 rader. Fyllde 33 saknade översättningar och rättade befintliga termfel. Alla rader lästes tillbaka från Transifex API. Reviewer-flaggan kan inte sättas med översättarrollen (HTTP 403, dokumenterat i kvittot).

`msgfmt --check` godkändes; l10n-lint, svlang och Hunspell-rapporter sparas bredvid PO-filen. Sphinx- och Docutils-API:n, roll-/direktivnamn, Python-kod och utdata `Hello {text}!` har bevarats.
