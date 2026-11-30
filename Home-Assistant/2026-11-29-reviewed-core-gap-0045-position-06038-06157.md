# Home Assistant Core – radgranskning, lucka 45

Datum: 2026-11-29  |  Lokalise-positioner: 6038–6157  |  Källrevision: `d196f8e1c81f381e13aff5c16173a065e4d63d8a`

## Granskningsresultat

Alla 120 poster radgranskades mot aktuell Core-källa, tidigare rapporter, svenska termkällor och Lokalise. 47 matchar direkt aktuell källtext och 53 använder referenser. Alla 53 referenser kontrollerades live mot ägartexten: 53/53 matchar. Platshållare: 120/120; pluralposter: 0. Inga av dessa nycklar hade en tidigare batchrapport.

20 äldre nycklar saknar direkt källväg. Nitton kunde mappas till 13 aktiva nycklar. Tre LitterRobot-källtexter skiljer sig bara genom versalisering (`Cat Detected`/`Cat detected`, `Powering Down`/`Powering down`, `Powering Up`/`Powering up`); deras aktiva svenska mål är identiska. Två äldre ZHA-mål avvek från de aktiva målen efter nyckelflytten; TMX använder de aktuella värdena. En Volvo On Call-nyckel saknar verifierad aktiv motsvarighet och bevaras historiskt:

- `component::volvooncall::config::step::user::data::unit_system`

## Ändringar sparade i Lokalise

17 måltexter korrigerades och lästes tillbaka via API:

- `component::melnor::config::step::bluetooth_confirm::description`
  - Före: Vill du lägga till Melnor Bluetooth-ventilen `{name}` till Home Assistant?
  - Efter: **Vill du lägga till Melnor Bluetooth-ventilen `{name}` i Home Assistant?**
  - Skäl: På svenska lägger man till en enhet i Home Assistant, inte till Home Assistant.
- `component::icloud::config::step::reauth_confirm::description`
  - Före: Ditt tidigare angivna lösenord för {username} fungerar inte längre. Uppdatera ditt lösenord för att fortsätta använda denna integration.
  - Efter: **Lösenordet du angav tidigare för {username} fungerar inte längre. Uppdatera det för att fortsätta använda iCloud-integrationen.**
  - Skäl: Tar bort den tunga konstruktionen ”tidigare angivna” och gör uppmaningen kortare.
- `component::icloud::config::step::reauth_confirm::title`
  - Före: iCloud-autentiseringen för {name} har upphört
  - Efter: **Autentiseringen för iCloud och {name} har upphört att gälla**
  - Skäl: Kompletterar uttrycket ”har upphört” med ”att gälla” och gör titelns relation tydligare.
- `component::sensor::device_automation::condition_type::is_moisture`
  - Före: Nuvarande {entity_name} fukt
  - Efter: **Aktuell fuktnivå för {entity_name}**
  - Skäl: Rättar ordställningen och använder en tydlig svensk term för moisture.
- `component::sensor::device_automation::trigger_type::moisture`
  - Före: {entity_name} fuktförändringar
  - Efter: **Fuktnivån för {entity_name} ändras**
  - Skäl: Ersätter den felaktiga sammansättningen ”fuktförändringar” med en naturlig beskrivning av händelsen.
- `component::nobo_hub::config::step::manual::description`
  - Före: Konfigurera en Nobø Ecohub som inte upptäckts i ditt lokala nätverk. Om din hubb är på ett annat nätverk kan du fortfarande ansluta till det genom att ange hela serienumret (12 siffror) och dess IP-adress.
  - Efter: **Konfigurera en Nobø Ecohub som inte har hittats i ditt lokala nätverk. Om hubben finns i ett annat nätverk kan du ändå ansluta till den genom att ange hela serienumret (12 siffror) och IP-adressen.**
  - Skäl: Rättar syftningen ”ansluta till det” och gör nätverks- och serienummerinstruktionen idiomatisk.
- `component::nobo_hub::config::step::user::description`
  - Före: Välj Nobø Ecohub för att konfigurera.
  - Efter: **Välj den Nobø Ecohub som ska konfigureras.**
  - Skäl: Gör instruktionen till en naturlig svensk uppmaning.
- `component::nobo_hub::options::step::init::data::override_type`
  - Före: Åsidosättningstyp
  - Efter: **Typ av åsidosättning**
  - Skäl: Använder en tydligare svensk fras än den kompakta sammansättningen.
- `component::google_sheets::application_credentials::description`
  - Före: Följ [instruktionerna]({more_info_url}) för [OAuth-samtyckesskärmen]({oauth_consent_url}) för att ge Home Assistant åtkomst till dina Google Kalkylark. Du måste också skapa applikationsuppgifter kopplade till ditt konto:
 1. Gå till [Inloggningsuppgifter]({oauth_creds_url}) och välj **Skapa inloggningsuppgifter**.
 1. Välj **OAuth-klient-ID** i rullgardinsmenyn.
 1. Välj **Webbapplikation** för applikationstyp.
  - Efter: **Följ [instruktionerna]({more_info_url}) för [OAuth-samtyckesskärmen]({oauth_consent_url}) så att Home Assistant får åtkomst till dina Google Kalkylark. Du måste också skapa applikationsuppgifter som är kopplade till ditt konto:
1. Gå till [Inloggningsuppgifter]({oauth_creds_url}) och välj **Skapa inloggningsuppgifter**.
1. Välj **OAuth-klient-ID** i rullgardinsmenyn.
1. Välj **Webbapplikation** som applikationstyp.**
  - Skäl: Gör sambandet mellan instruktionerna och resultatet tydligare och rättar ”för applikationstyp” till naturlig svenska.
- `component::tasmota::issues::topic_duplicated::description`
  - Före: Flera Tasmota-enheter delar ämnet {topic}.

Tasmota-enheter med detta problem: {offenders}.
  - Efter: **Flera Tasmota-enheter delar ämnet {topic}.

Tasmota-enheter med detta problem: {offenders}.**
  - Skäl: Tar bort onödiga avslutande blanksteg före radbrytningen.
- `component::tasmota::issues::topic_no_prefix::description`
  - Före: Tasmota-enhet {name} med IP {ip} inkluderar inte `%prefix%` i dess FullTopic.

Entiteter för denna enhet är inaktiverade tills konfigurationen har korrigerats.
  - Efter: **Tasmota-enheten {name} på IP-adressen {ip} saknar `%prefix%` i sin FullTopic.

Enhetens entiteter är inaktiverade tills konfigurationen har rättats.**
  - Skäl: Gör beskrivningen idiomatisk och undviker det tunga ”inkluderar inte ... i dess”.
- `component::zwave_js::issues::invalid_server_version::description`
  - Före: Den version av Z-Wave Server du för närvarande kör är för gammal för den här versionen av Home Assistant. Uppdatera Z-Wave Server till den senaste versionen för att åtgärda problemet.
  - Efter: **Den version av Z-Wave Server som du kör är för gammal för den här versionen av Home Assistant. Uppdatera Z-Wave Server till den senaste versionen för att åtgärda problemet.**
  - Skäl: Tar bort det engelsknära ”för närvarande kör” och gör systemuppmaningen rakare.
- `component::ibeacon::config::abort::bluetooth_not_available`
  - Före: Minst en Bluetooth-adapter eller proxy måste konfigureras för att använda iBeacon Tracker.
  - Efter: **Minst en Bluetooth-adapter eller Bluetooth-proxy måste vara konfigurerad för att använda iBeacon Tracker.**
  - Skäl: Förtydligar att remote syftar på en Bluetooth-proxy, inte en ospecificerad proxy.
- `component::lidarr::config::error::wrong_app`
  - Före: Felaktig applikation har nåtts. Försök igen.
  - Efter: **Du har anslutit till fel app. Försök igen.**
  - Skäl: Ersätter det onaturliga ”felaktig applikation har nåtts” med ett begripligt felmeddelande.
- `component::lidarr::config::error::zeroconf_failed`
  - Före: API-nyckeln har inte hittats. Ange den manuellt
  - Efter: **API-nyckeln hittades inte. Ange den manuellt.**
  - Skäl: Använder en idiomatisk svensk perfektform och avslutar instruktionen med punkt.
- `component::lidarr::config::step::reauth_confirm::description`
  - Före: Lidarr-integrationen måste autentiseras om manuellt med Lidarr-API:et
  - Efter: **Du måste autentisera Lidarr-integrationen på nytt manuellt med Lidarrs API.**
  - Skäl: Tar bort upprepningen i ”Lidarr-API:et” och gör instruktionen mer direkt.
- `component::lidarr::config::step::user::description`
  - Före: API-nyckeln kan hämtas automatiskt om inga inloggningsuppgifter har angetts i applikationen.

Din API-nyckel finns i Inställningar > Allmänt i Lidarrs webbgränssnitt.
  - Efter: **API-nyckeln kan hämtas automatiskt om inga inloggningsuppgifter har angetts i appen.

Du hittar API-nyckeln i Inställningar > Allmänt i Lidarrs webbgränssnitt.**
  - Skäl: Använder vardagligare ”appen” än ”applikationen” och förenklar instruktionen.

Alla förslag i batchen är sparade; inga osparade förslag återstår. Lokalise-tokenen kan inte sätta `is_reviewed=true` (känd HTTP 403-behörighetsbegränsning). Textvärdena sparades och verifierades ändå via API.

## Verktyg och TM

`svlang` hittade inga skrivregelfel eller anglicismer. Hunspell-SV gav inga tydliga stavfel efter namnuppdateringen; återstående markeringar är URL-/markup-parametrar. Egennamn och HA-termerna `Melnor`, `Nobø`, `Ecohub`, `iBeacon`, `iCloud`, `Lidarr`/`Lidarrs`, `Tasmota`, `FullTopic` och `Tracker` lades till i Hunspell-SV:s namn- och regressiondata. Ändringen pushades till `yeager/hunspell-sv`, gren `codex/ha-core-terms-20261129`, commit `ac5e9b5`. Ingen ny release skapades.

Home Assistant-TMX validerar med **47 784 poster** (47 551 Lokalise-ID och 233 historiska källnycklar). Batchens TMX-manifest innehåller 114 poster: de 120 granskade raderna efter 19 aliasmappningar till 13 unika aktiva nycklar. Duplicerade alias tas bara med en gång; den omappade Volvo-nyckeln bevaras med historisk källvägsstatus.

## Underlag

- Radmanifest: `2026-11-29-reviewed-core-gap-0045-position-06038-06157-manifest.json`
- QA: `2026-11-29-reviewed-core-gap-0045-position-06038-06157-qa.json`
- TMX-uppdateringar: `2026-11-29-reviewed-core-gap-0045-position-06038-06157-tmx.json`
- Kanonisk TMX: `sv-home-assistant-core-lokalise-verified-canonical-2026-11-28.tmx`
