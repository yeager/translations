# Batch 040 — gettext och översättningsfiler

- GNOME-modul: [gtkmm-documentation master/tutorial](https://l10n.gnome.org/vertimus/gtkmm-documentation/master/tutorial/sv/).
- Källa: `C/index-in.docbook:7251–7387`, revision `b89295e22598db8697d1aa22dd528a103d956c9b`; senast hämtade POT är från 2026-12-01 12:42 UTC.
- 18 poster radgranskade och översatta. `swedish-tm`: 18 källnycklar sökta, inga exakta träffar; 18 nya översättningspar tillagda i GNOME-TM.
- `l10n-lint --language sv`: 0 fel och 1 varning. Varningen gäller den sista svenska punkten i en fullständig mening där källsträngen saknar slutpunkt; punkten behålls för korrekt svensk interpunktion. 6 informationsnotiser gäller naturlig interpunktion efter exempelintroduktioner och tagggräns. Ingen `--gtk`-kontroll kördes.
- DocBook-taggar i samma ordning, literal-/kommandoinnehåll, filnamn och identifierare: 0 avvikelser.
- `hunspell -d sv_SE -l` kördes på slutlig måltext efter att DocBook-taggar tagits bort. Verktygsnamn, filnamn, tekniska förkortningar och korrekta sammansättningar dokumenteras i `../hunspell-sv-undantag.md`.
- Arbets-PO: 1 288/2 303 ifyllda, 0 fuzzy och 1 015 tomma poster; 1 015 poster återstår att granska. `msgfmt --check` körs först när katalogen är komplett. Ingen GNOME-uppladdning har gjorts.
