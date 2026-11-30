# DiscourseMobile `main` — 2026-11-29

- Crowdin: project 68, branch 468, `translations.yml` (file 470).
- Före: 42/97 strängar översatta (28 %), 27/97 godkända (22 %). Efter: 97/97 översatta (100 %); 27 godkända (22 %).
- 97 strängar granskade: 55 nya svenska strängar. Två tydliga fel i redan godkända strängar fick nya förslag (tre plural-/singularformer sammanlagt).
- Alla 59 inskickade former lästes tillbaka från Crowdin. De 30 godkännandeposterna (27 fraser) före och efter matchar.
- Crowdin QA: 90/97 passerade, 7 flaggor. De gäller produktnamnen `DiscourseHub`, `Discourse Hub`, sammansättningar med produktnamnet `Discourse-forum` och råtaggen `ai`. Alla har granskats manuellt; produktnamn och tagg behölls enligt källsammanhanget.
- `msgfmt --check --check-format`: godkänd. `l10n-lint` rapporterar 0 fel och 1 varning: de svenska pluralformerna av “och %{count} till” är korrekt identiska. Tre informationsnotiser gäller grammatisk omstrukturering runt ett gruppnamn, svensk tankstreckssättning och en omordnad etikett för aktivt användarantal.
- `svlang svengelska` och `svlang skrivregler`: inga fynd. Svensk Hunspell flaggar endast platshållare/identifierare, den avsiktliga escape-sekvensen `\U0001F389`, produktnamn och `ai`-taggen.
- Formatkontroll: alla `%{…}`-platshållare och `\U0001F389` bevarade; ingen upprepad sekvens av tre svenska bokstäver.
- `swedish-tm` användes som stöd. `Enable notifications` matchade `Aktivera aviseringar`; närliggande förslag valdes utifrån DiscourseMobile-kontexten.
