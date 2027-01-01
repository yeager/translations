# F-Droid – Swedish suggestion review

Reviewed the 82 F-Droid units with suggestions and the two Easy Effects units listed by Weblate on 2027-01-01. The inventory and original suggestions are in the adjacent Swedish Weblate inventory archive. Suggestions were compared with the English, including placeholders and technical meaning.

Nine proposed corrections are in changes.json and the full component files. They cover authentication, the F-Nightly Basic name, the updated date, call permissions, camera callbacks, foreground services, cell identity and DNS blocking.

The first full-file translation upload skipped all 492 strings. Weblate rejected replace-approved with HTTP 400. Its API specifies review permission for replacing approved strings. We instead uploaded full files as suggestions. Weblate accepted one suggestion in fdroiddata and four in website. The f-droid component skipped all 492 strings, and the three proposed texts were already present in its suggestion queues. All nine suggestion texts were independently verified through the API. The approved translations remain unchanged. See the task files and result.json.

Gettext format validation, l10n-lint, svlang, Hunspell Swedish, Swedish terminology and translation-memory checks were run on the nine proposed strings. Automated findings still need semantic judgment. The full component files were parsed after editing. This review does not certify every existing translation.
