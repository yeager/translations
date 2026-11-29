# Home Assistant Core – granskning, lucka 41

Datum: 2026-11-29  |  Lokalise-positioner: 5558–5677  |  Källrevision: `d196f8e1c81f381e13aff5c16173a065e4d63d8a`

## Resultat

Samtliga 120 poster radgranskades. 45 matchar direkt aktuell Core-källa och 54 är aktiva källreferenser; deras 54 ägartexter lästes tillbaka och matchade. De återstående 21 nycklarna saknar exakt aktuell nyckelväg men fanns i det historiska Lokalise-underlaget. Fem av dessa mappades till aktiva nycklar (tre Overkiz-statusar och två Sensibo-känslighetsvärden); 16 behöver fortsatt historisk källvägsbedömning. Alla 21 var redan i arbetsinventeringen, så inget tidigare arbete duplicerades. Platshållare stämde 120/120.

## Sparade ändringar

21 ändrade textvärden sparades i Lokalise och lästes tillbaka via API. Dessutom uppdaterades det aktiva Overkiz-värdet och två delade Generic-referenser efter ägarändringarna; totalt 24 Lokalise-värden synkades i batchen. Dessutom rättades den aktiva Overkiz-statusen `Tilt` från `Lutning` till `Vinklad`; statusalternativen blir `Stängd`, `Öppen` och `Vinklad`. De fem gamla aliasen finns inte som dubbla TMX-rader; aktuell nyckel används. Fyra aliasvärden matchade redan aktiva mål.

Ändringar i Lokalise:

- `component::laundrify::config::step::init::description`: Vänligen ange din personliga autentiseringskod som visas i laundrify-appen. → **Ange din personliga autentiseringskod som visas i laundrify-appen.**
- `component::google::options::step::init::data::calendar_access`: Home Assistant-åtkomst till Google Kalender → **Ge Home Assistant åtkomst till Google Kalender**
- `component::generic::config::error::template_error`: Fel vid rendering av mallen. Se loggen för mer information. → **Fel vid bearbetning av mallen. Se loggen för mer information.**
- `component::nest::application_credentials::description`: Följ [instruktionerna]({more_info_url}) för att konfigurera Cloud Console: 

 1. Gå till [OAuth-samtyckesskärmen]({oauth_consent_url}) och konfigurera
 1. Gå till [Inloggningsuppgifter]({oauth_creds_url}) och välj **Skapa inloggningsuppgifter**.
 1. Välj **OAuth-klient-ID** i rullgardinsmenyn.
 1. Välj **Webbapplikation** för applikationstyp.
 1. Lägg till `{redirect_url}` under *Auktoriserad omdirigerings-URI*. → **Följ [instruktionerna]({more_info_url}) för att konfigurera Google Cloud Console:

1. Gå till [OAuth-samtyckesskärmen]({oauth_consent_url}) och konfigurera den.
1. Gå till [Autentiseringsuppgifter]({oauth_creds_url}) och välj **Skapa autentiseringsuppgifter**.
1. Välj **OAuth-klient-ID** i listrutan.
1. Välj **Webbapplikation** som programtyp.
1. Lägg till `{redirect_url}` under *Auktoriserad omdirigerings-URI*.**
- `component::nest::config::step::cloud_project::data::cloud_project_id`: Projekt-ID för Google Cloud → **Google Cloud-projektets ID**
- `component::nest::config::step::cloud_project::description`: Ange molnprojekt-ID nedan, t.ex. *example-project-12345*. Se [Google Cloud Console]({cloud_console_url}) eller dokumentationen för [mer information]({more_info_url}). → **Ange Google Cloud-projektets ID nedan, till exempel *example-project-12345*. Se [Google Cloud Console]({cloud_console_url}) eller dokumentationen för [mer information]({more_info_url}).**
- `component::nest::config::step::cloud_project::title`: Nest: Ange molnprojekt-ID → **Nest: Ange Google Cloud-projektets ID**
- `component::nest::config::step::create_cloud_project::description`: Med Nest-integrationen kan du integrera dina Nest-termostater, -kameror och -dörrklockor med hjälp av Smart Device Management API:et. SDM API **kräver en engångsavgift på 5 USD** för installation. Se dokumentationen för [mer information]({more_info_url}).

1. Gå till [Google Cloud Console]({cloud_console_url}).
1. Om detta är ditt första projekt väljer du **Skapa projekt** och sedan **Nytt projekt**.
1. Ge ditt projekt ett namn och välj sedan **Skapa**.
1. Spara Cloud Project ID:t (t.ex. *example-project-12345*), eftersom du behöver det senare.
1. Gå till API Library för [Smart Device Management API]({sdm_api_url}) och välj **Aktivera**.
1. Gå till API Library för [Cloud Pub/Sub API]({pubsub_api_url}) och välj **Aktivera**.

Fortsätt när ditt molnprojekt har konfigurerats. → **Med Nest-integrationen kan du ansluta Nest-termostater, -kameror och -dörrklockor via Smart Device Management API. SDM-API:t kräver en **engångsavgift på 5 USD**. Se dokumentationen för [mer information]({more_info_url}).

1. Gå till [Google Cloud Console]({cloud_console_url}).
1. Om det här är ditt första projekt väljer du **Skapa projekt** och sedan **Nytt projekt**.
1. Ge molnprojektet ett namn och välj **Skapa**.
1. Spara Google Cloud-projektets ID, till exempel *example-project-12345*. Du behöver det senare.
1. Gå till API-biblioteket för [Smart Device Management API]({sdm_api_url}) och välj **Aktivera**.
1. Gå till API-biblioteket för [Cloud Pub/Sub API]({pubsub_api_url}) och välj **Aktivera**.

Fortsätt när molnprojektet är klart.**
- `component::nest::config::step::create_cloud_project::title`: Nest: Skapa och konfigurera molnprojekt → **Nest: Skapa och konfigurera ett Google Cloud-projekt**
- `component::nest::config::step::device_project::data::project_id`: Projekt-ID för enhetsåtkomst → **Device Access-projektets ID**
- `component::nest::config::step::device_project::description`: Skapa ett Nest Device Access-projekt som **kräver en avgift på 5 USD** för att konfigurera.
1. Gå till [Device Access Console]({device_access_console_url}) och gå igenom betalningsflödet.
1. Välj **Skapa projekt**.
1. Ge ditt Device Access-projekt ett namn och klicka på **Nästa**.
1. Ange ditt OAuth-klient-ID.
1. Hoppa över aktivering av händelser tills vidare och välj **Skapa projekt**.

Ange ditt Device Access Project ID nedan ([mer information]({more_info_url})). → **Skapa ett Nest Device Access-projekt. Det kostar en **engångsavgift på 5 USD** att konfigurera projektet.
1. Gå till [Device Access Console]({device_access_console_url}) och slutför betalningsflödet.
1. Välj **Skapa projekt**.
1. Ge projektet ett namn och välj **Nästa**.
1. Ange ditt OAuth-klient-ID.
1. Hoppa över att aktivera händelser tills vidare och välj **Skapa projekt**.

Ange Device Access-projektets ID nedan ([mer information]({more_info_url})).**
- `component::nest::config::step::device_project::title`: Nest: Skapa ett projekt för enhetsåtkomst → **Nest: Skapa ett Device Access-projekt**
- `component::radiotherm::options::step::init::data::hold_temp`: Behåll temperaturen permanent när du justerar den. → **Aktivera permanent temperaturhållning när du ändrar temperaturen.**
- `component::simplepush::config::step::user::data::device_key`: Enhetsnyckeln för din enhet → **Enhetsnyckel**
- `component::simplepush::config::step::user::data::event`: Händelsen för händelserna. → **Standardhändelse för aviseringar**
- `component::simplepush::config::step::user::data::password`: Lösenordet för krypteringen som används av din enhet → **Lösenord för enhetens kryptering**
- `component::simplepush::config::step::user::data::salt`: Det salt som används av din enhet. → **Saltvärde som används av enheten**
- `component::anthemav::config::error::cannot_receive_deviceinfo`: Det gick inte att hämta MAC-adress. Se till att enheten är påslagen → **Det gick inte att hämta MAC-adressen. Kontrollera att enheten är påslagen.**
- `component::soundtouch::config::step::zeroconf_confirm::description`: Du håller på att lägga till SoundTouch-enheten med namnet `{name}` till Home Assistant. → **Du håller på att lägga till SoundTouch-enheten `{name}` i Home Assistant.**
- `component::soundtouch::config::step::zeroconf_confirm::title`: Bekräfta att du lägger till en Bose SoundTouch-enhet → **Bekräfta att Bose SoundTouch-enheten ska läggas till**
- `component::generic::config::error::malformed_url`: Ogiltig URL → **Felaktigt formaterad URL.**

Övriga granskade rader och live-readback finns i manifestet och QA-underlaget.

## Verktygskontroller

svlang rapporterade inga skrivregel- eller anglicismträffar för förslagen. Hunspell-SV flaggade det giltiga ordet `autentiseringskod`; det lades till tillsammans med de verifierade produktnamnen Laundrify, Bose och SoundTouch samt svenska sammansättningar i en isolerad Hunspell-arbetsgren. Ingen ny verktygsrelease skapades.

## Källvägsuppföljning

16 historiska nycklar har ingen exakt match i den aktiva Core-katalogen efter de fem aliasmappningarna. De är inkluderade i Lokalise-granskningen men inte duplicerade i TMX. Se `source-path-follow-up` i den radvisa QA:n för detaljer.

## Filer

- QA: `2026-11-29-reviewed-core-gap-0041-position-05558-05677-qa.json`
- Radvis manifest: `2026-11-29-reviewed-core-gap-0041-position-05558-05677-manifest.json`
- TMX-uppdateringar: `2026-11-29-reviewed-core-gap-0041-position-05558-05677-tmx.json`
- TMX kanonisk, validerad: 47 384 poster (47 151 med Lokalise-ID).


Lokalises API tillät inte ändring av `is_reviewed` (HTTP 403); granskningsflaggan är separat från skrivbehörigheten för text.
