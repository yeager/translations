# HelixScreen – lokal språkgranskning

1140 poster har fått manuellt bearbetade svenska förslag, bland annat för filament, byggplatta och kalibrering. Det sammanslagna JSON-underlaget är en arbetsfil med interna index. Återstående 6 610 poster är maskinutkast och behöver språkgranskas.

Platshållare kontrollerades i de bearbetade posterna. svlang, hunspell-sv, swedish-tm, swedish-foss-terminology, l10n-lint och msgfmt kördes. Lint varnar bland annat för fuzzy eftersom arbetsutkastet ännu inte är godkänt. Weblate nekade aktivering med HTTP 403. Inget har laddats upp.

Ett Qwen-prov med 120 förslag klarade formatkontrollen men innehöll tydliga betydelsefel i granskade exempel. Förslagen användes inte för automatisk publicering.
