# Music Assistant Mobile live QA review — 2026-12-22

## Source context
Reviewed upstream `music-assistant/mobile-app` at commit `999195c874b9f09c54eccb32f10d910702fe326d`. Its contribution guide says `composeResources/values/strings.xml` is the English source and Lokalise supplies localized values. The About screen passes `appVersion.name` and `appVersion.code` to `settings_app_version_info`, confirming the second placeholder is the build code.

## QA review
Lokalise flagged 62 Swedish translations for spelling/grammar. Reviewed those entries against the current English keys and mobile source context.
- l10n-lint: clean across the 62 entries after preserving key context.
- svlang writing rules: no findings.
- svlang anglicisms: no findings.
- hunspell-sv: reviewed flagged tokens; most were Music Assistant/Sendspin product names, WebRTC, FLAC/PCM, M3U, URI, NAT, TLS, CarPlay, and established technical compounds.
- MA canonical TM: no exact matches among the 62 live entries.
- Swedish FOSS terminology: checked the open-source and build wording; used “öppen källkod” and “bygge” in context.

## Corrections saved to Lokalise
1. `settings_app_version_info`: `Version [%1$s], bygge [%2$s]` (translated the English “Build”; placeholders preserved).
2. `settings_about_music_assistant_description`: replaced the awkward “egenhostad” with “som du kör på din egen server”.
3. `settings_server_volume_hint`: removed a trailing full stop that did not appear in the English source.

Direct API readbacks matched all three submitted values. No source or release files were changed.