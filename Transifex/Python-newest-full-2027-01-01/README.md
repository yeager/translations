# Python-newest, svenska

API-uttaget omfattade 554 resurser med 75 535 översatta poster av 90 820 källsträngar. Uttaget gjordes före ändringarna. Projektet är [python-newest](https://app.transifex.com/python-doc/python-newest/language/sv/).

## Kontroller

Alla översatta poster passerade en automatisk radvis kontroll av bland annat Sphinx-referenser, kodsyntax, litteraler och möjliga negationsproblem. `semantic-queue.jsonl.gz` innehåller sträng-ID och flaggor. Flaggorna är kandidater för granskning, inte fastställda fel.

- l10n-lint rapporterade 10 fel och 1 270 varningar i ursprungsuttaget.
- svlang analyserade svensk text i 76 omgångar efter att kod och roller filtrerats bort.
- Hunspell med sv_SE kontrollerade samma filtrerade text. Många tekniska ord finns inte i ordlistan.
- Swedish TM och Swedish FOSS Terminology användes via lokala Ordverk-resurser. Träffar är underlag för kontextbedömning.
- msgfmt kontrollerade format i 554 PO-filer utan formatfel. Python- och Sphinx-kod kontrollerades även med särskilda regler.

## Transifex

448 unika poster ändrades och markerades som reviewed efter riktad kontroll. API:t återlästes för varje post. Kvittensfilerna innehåller ID, tidigare måltext och ny måltext. Bland ändringarna finns kodexempel återställda till källans körbara Python, korrigerade Sphinx-identifierare och språkförbättringar. Kod utan kommentarer eller dokumentationstext verifierades genom jämförelse med den parsade källkoden. Ingen proofread-markering gjordes.

Den fullständiga semantiska radgranskningen återstår. Automatiskt kontrollerade poster utan flaggor har inte därmed godkänts. Kontrollera aktuell måltext före fortsatta ändringar eftersom Transifex kan ha ändrats efter uttaget.
