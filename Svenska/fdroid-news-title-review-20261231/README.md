# F-Droid – lokaliserad rubrik för nyhetsarkivet

Vid lokal byggkontroll av master 5cc8983551e091e5770270d0f1f92905c325dfef hade nyhetsarkivet engelska rubriker även på svenska. Pagineringens standardtext innehöll också engelska ”page”.

source-i18n.patch använder den befintliga översatta navigationstexten för rubriken och lägger till en översättningsbar sidbeteckning. Den svenska översättningen finns separat i swedish-translation.patch som underlag för Weblate. Källändringen använder engelska som reserv när sidbeteckningen saknas.

En lokal Jekyll-byggning med svenska aktiverat slutfördes. Alla 104 genererade engelska och svenska nyhetssidor kontrollerades i HTML, inklusive sidrubrik och dokumenttitel. Svenska paginerade sidor visar ”Nyheter - sida N”. check-render.py och render-check.json dokumenterar kontrollen. Den svenska posten ”sida” kontrollerades med l10n-lint, svlang, Hunspell, FOSS-termbank och svenska översättningsminnen.

Bygget använde en separat lokal konfiguration för engelska och svenska. Det rapporterade destinationskonflikter för paket och Sass-varningar. Ändringen har inte skickats till upstream eller Weblate och är inte publicerad på f-droid.org.
