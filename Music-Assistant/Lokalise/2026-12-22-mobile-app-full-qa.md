# Mobile MA, svensk QA

- Projekt: Lokalise Mobile MA, locale `sv_SE`
- Källkod: `999195c874b9f09c54eccb32f10d910702fe326d`
- Omfattning: 774 Lokalise-nycklar, 785 PO-poster inklusive pluralformer. Alla aktiva engelska källor har svensk måltext.

## Ändringar i Lokalise

| Nyckel | Före | Efter |
|---|---|---|
| `settings_server_host` | Servervärd | Serveradress |
| `cd_shuffle_off` | Slumpmässig ordning av | Slumpvis ordning: av |
| `cd_shuffle_on` | Spela i slumpmässig ordning | Slumpvis ordning: på |
| `cd_shuffle_smart` | Smart slumpningsläge på | Smart slumpvis ordning: på |

Koden i `PlayerControls.kt` väljer mellan shuffle-strängarna som innehållsbeskrivning beroende på blandningsstatus. `settings_server_host` används som etikett för ett fält där appen visar URI-format som platshållare och tar emot IP-adress; ”Serveradress” beskriver därför fältet bättre än ”Servervärd”. De nya texterna anger status tydligt och använder samma term som knappen `media_action_shuffle` (”Slumpvis ordning”). Verifierat via direkt GET efter Lokalise-uppdatering.

## Verktygskontroller

- `l10n-lint`: 0 fel, 8 varningar. Varningarna gäller punkt i fyra fullständiga svenska meningar där engelskan saknar punkt; de är accepterade som svensk interpunktion. Övriga rapporterade träffar är informationsnivå för längd och dynamisk platshållarposition.
- `svlang skrivregler`: inga skrivregelfel på aktuell export; körd även på ändringsförslagen.
- `svlang svengelska`: inga träffar på ändringsförslagen. Helhetskörningen flaggar befintliga generella fackord (t.ex. ”objekt”, ”funktioner”) men inga av de tre ändrade strängarna.
- `hunspell-sv`: körd på PO-export; den rena PO-syntaxen ger även metadata-ord och tekniska egennamn, granskade som terminologiska/formatträffar.
- Swedish TM och Swedish FOSS terminology: granskade jämförbara shuffle-/blandningsposter; valde konsekvent befintlig formulering ”Slumpvis ordning”.

## Övrigt

Källresursen på granskad commit har tre sedan tidigare avvikande värden jämfört med Lokalise: `settings_about_music_assistant_description`, `settings_app_version_info` och `settings_server_volume_hint`. Dessa är Lokalise-förändringar som ännu inte återfinns i källfilen; enligt arbetsflödet ändrades inte källkoden.
