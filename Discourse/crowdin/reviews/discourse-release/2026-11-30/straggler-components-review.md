# Avstämning av sista saknade fraser i småkomponenter (2026-11-30)

Aktuell Crowdin-inventering visar en oöversatt fras vardera i `follow` och `salesforce`. Färsk API-läsning bekräftar att båda är avsiktligt engelska produktnamn enligt respektive strängkontext.

| Komponent | Sträng | Bedömning |
| --- | --- | --- |
| `follow` | `Discourse Follow` (`admin_js.admin.site_settings.categories.discourse_follow`) | Produktnamn; källkontexten säger att namnet normalt lämnas oöversatt. Ingen svensk översättning skickas. Crowdin QA-flaggor är varumärkesnamn. |
| `salesforce` | `Discourse Salesforce` (`admin_js.admin.site_settings.categories.discourse_salesforce`) | Produktnamn; källkontexten säger att namnet normalt lämnas oöversatt. Ingen svensk översättning skickas. Crowdin QA-flaggor är varumärkesnamn. |

Svensk TM (`sv-discourse.tmx`) hade inga exakta träffar. L10n-kontroll och stavningsmarkeringar granskades; `Discourse`, `Follow` och `Salesforce` är namn, inte svensk brödtext. Ingen ändring eller godkännande gjordes i Crowdin. Progress-API:t fortsätter därför att visa en icke-lokaliserbar fras i vardera komponenten. Källsnapshot och QA-svar finns i `straggler-components-current.json` och `straggler-components-proposed.json`.
