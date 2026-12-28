# Lokal kontroll av blockerade komponenter

Weblate nekade aktivering av svenska. Inga maskinutkast i denna rapport har laddats upp.

Första utkasten för HelixScreen, Meadowboard webb, Rotorflight, YumaPlayer och Pokémon Studio kontrollerades med svlang, hunspell-sv, swedish-tm, termbanken för swedish-foss-terminology och l10n-lint. Resultaten visar betydande behov av språkgranskning. Se blocked-drafts-qa-summary.json.

Vid kontroll upptäcktes 848 poster med förlorade tomma formatplatshållare i HelixScreen. Dessa genererades om med skyddade platshållare. Meadowboards ICU-meddelanden bearbetades med bevarade argument och väljare. För OpenHangar hämtades samtliga 4 050 källposter via Weblate-API:t, inklusive pluralformer. Utkasten är maskinframställda och inte språkgranskade.

Den nya strukturkontrollen gav inga flaggor för de tre bearbetade utkasten. msgfmt godkände PO-filerna. Kontrollen av ICU omfattar argumenttyper och klammerbalans, inte fullständig grammatisk eller språklig validering. Stavnings- och termträffar behöver bedömas i sammanhang. Utkasten innehåller bevisligen språkfel och ska inte publiceras ogranskade.

Fullständiga lokala utkast och detaljerade verktygsresultat finns i arbetskatalogen. Inga aktiveringsbehörigheter har ändrats.
