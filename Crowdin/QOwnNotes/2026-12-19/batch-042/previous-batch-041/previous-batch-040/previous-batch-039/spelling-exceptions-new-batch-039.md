# Spellcheck exceptions — batch 039

Every candidate was checked in context with the English source, current QOwnNotes code, and terminology. No genuine spelling errors remain.

- `QOwnNotes`, `QOwnNotesAPI`, `QOWNNOTESAPI`, `ownCloud`, `Nextcloud`, `KDE`, and `href`, `head`, `style`, `font-weight:600`: product names, API/constant identifiers, or markup attributes; preserve exactly.
- `API-nycklar`, `Nextcloud-appen`, `ownCloud-server`/`ownCloud-servern`, `QOwnNotes-serverapp`/`QOwnNotes-serverappen`, `KDE-färgschema`, `kärnapparna`, `Appkonfiguration`: valid Swedish compounds/UI terms; some automated spellcheckers do not recognize them. `serverapp` follows the TBX entry.
- `Nextcloud-`: line/token split within the compound `Nextcloud-appen`; the complete word is correct.
- `notePath`: required literal `%notePath%` variable; explicitly marked “Please don't translate”.
- `Deck-kort`: product-specific compound was revised after QA to the clearer phrase “länkar till Nextcloud Deck-kort”; the compound is valid Swedish in context.
- API QA also flagged `QOwnNotes` and related forms in context. These are protected names, not misspellings.
