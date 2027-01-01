# Woodpecker CI – svensk lokalisering

Den lokala översättningen omfattar 502 gränssnittssträngar och 87 ordlisteposter från projektets Weblate. Källtexten för gränssnittet jämfördes med upstream. Svenska var inte aktiverat i de kontrollerade Weblate-komponenterna, så materialet är ännu inte publicerat där.

## Filer

- `sv.json` innehåller gränssnittet. `review.po` används för granskning.
- `glossary-sv.tbx` och `glossary.po` innehåller ordlistan.
- `prepare.py` och `prepare-glossary.py` bygger filerna från de lokala källorna.
- Övriga rapporter innehåller resultat från svlang, l10n-lint, hunspell-sv, swedish-tm, swedish-foss-terminology och gettexts formatkontroll.

Kontrollerna fann inga formatfel. L10n-lint rapporterade tre varningar om skiljetecken i en skämtsam 404-text. Stavnings- och termträffar omfattar även facktermer och namn. TM-träffar är förslag och kräver kontextuell bedömning. Ingen körning av det svenska gränssnittet i webbläsare har verifierats.

Källor: [Weblate](https://translate.woodpecker-ci.org/projects/woodpecker-ci/ui/) och [Woodpeckers översättningsanvisningar](https://woodpecker-ci.org/docs/next/development/translations).

## Språkintag

Weblates publika komponent-API anger `new_lang=contact` för UI och `new_lang=none` för ordlistan. Begäran om nytt språk kräver inloggning på denna separata Weblate-server. Ingen språkförfrågan har skickats. [Språksidan](https://translate.woodpecker-ci.org/new-lang/woodpecker-ci/ui/) leder till inloggning. Projektets sida listar underhållarna anbraten, qwerty287 och 6543. Ett engelskt utkast finns i `language-request.md`.

Kontrollerade även alla 502 engelska källor mot Weblates API. Inga nycklar eller källtexter skilde sig från arbetskopian. Exempelvägen i gränssnittet lokaliserades till `min/sökväg/`.
