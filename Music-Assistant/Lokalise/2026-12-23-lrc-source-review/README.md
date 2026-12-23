# Music Assistant Server – kontroll av LRC-committen

Granskade upstream `music-assistant/server` commit `a7c9e9c835a14998d408699aa45a47238b4af003` jämfört med `8f5a6a1211d2f43a35e28cb1ac06144e5dde911e`.

Committen lägger till inläsning och ändringsspårning av lokala `.lrc`-texter. Ändringarna berör `providers/filesystem_local`-kod, tester och README-utvecklardokumentation. Diffen innehåller inga `strings.json`, `music_assistant/strings.json` eller `translations/en.json`-ändringar och introducerar inga nya användarsynliga nycklar.

Ingen Lokalise-ändring behövdes. Den aktuella MA Server-Lokalise-inventeringen har 0 tomma aktiva svenska mål och 0 omarkerade svenska översättningar.
