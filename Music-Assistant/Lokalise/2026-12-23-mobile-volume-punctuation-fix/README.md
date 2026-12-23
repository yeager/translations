# Music Assistant Mobile — punkt korrigerad i Lokalise

Datum: 2026-12-23. Appkälla `music-assistant/mobile-app` revision `999195c874b9f09c54eccb32f10d910702fe326d`.

Nyckel `settings_server_volume_hint` (Lokalise key 998349523): lade till avslutande punkt i svensk hjälptext. Den incheckade svenska resursen `values-sv-rSE/strings.xml` innehöll redan punkten; live-texten i Lokalise gjorde inte det.

Före: `… till exempel en väggmonterad surfplatta`

Efter: `… till exempel en väggmonterad surfplatta.`

Exakt aktuell engelsk källa, måltext, translation ID och reviewerflaggor lästes från Lokalise före uppdateringen. Translation 10602740008 skrevs och lästes tillbaka exakt. `is_fuzzy=false`, `is_unverified=false`.

`l10n-lint`: enposters kontroll 0 fel; två varningar om terminal interpunktion eftersom engelska källan saknar punkt. Den befintliga svenska källresursen bekräftar punkten. Efter ändringen: full Mobile-katalog 785 poster, 0 fel/10 varningar. `svlang` skrivregler och konsistens passerade; naturlighet 10/10; Hunspell markerade endast produktnamnet Music.

Inget ändrades i mobilappens källkod.
