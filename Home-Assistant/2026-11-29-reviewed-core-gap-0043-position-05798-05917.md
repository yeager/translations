# Home Assistant Core – granskning, lucka 43

Datum: 2026-11-29  |  Lokalise-positioner: 5798–5917  |  Källrevision: `d196f8e1c81f381e13aff5c16173a065e4d63d8a`

## Resultat

Samtliga 120 poster radgranskades mot aktuell Core-källa, tidigare granskningsunderlag och Lokalise. 42 poster matchar direkt aktuell källtext och 55 använder delade referenser; alla 55 kontrollerades mot aktiv ägartext. Av 23 äldre källvägar kunde 18 kopplas till aktiva nycklar. De återstående fem saknar en bekräftad aktiv motsvarighet och behålls som historiska poster för källvägsuppföljning. En aktiv nyckel fanns redan i tidigare granskningsunderlag och verifierades igen.

Platshållare matchar 120/120. `svlang` rapporterar inga skrivregelfel eller anglicismer. Hunspell gav inga tydliga stavfel; återstående träffar är produktnamn, kod/platshållare eller tekniska sammansättningar.

## Ändringar

Fem värden sparades till Lokalise och lästes tillbaka:

- `component::openexchangerates::config::step::user::data_description::base`: Att använda en annan basvaluta än USD kräver en [betald plan]({signup}). → **Det krävs en [betald plan]({signup}) för att använda en annan basvaluta än USD.** — Gör meningen idiomatisk och bevarar länken och platshållaren.
- `component::awair::config::step::cloud::description`: Du måste registrera dig för en Awair-utvecklaråtkomsttoken på {url} → **Registrera dig här för att få en åtkomsttoken för Awair-utvecklare: {url}** — Tar bort den svårbegripliga sammansättningen och gör instruktionen tydlig.
- `component::awair::config::step::local::description`: Följ [dessa instruktioner]({url}) om hur du aktiverar Awair Local API.

Välj **Bekräfta** när du är klar. → **Följ [de här instruktionerna]({url}) för att aktivera Awair Local API.

Välj **Skicka** när du är klar.** — Rättar Submit-knappens svenska text och gör instruktionen smidigare.
- `component::lametric::config::abort::invalid_discovery_info`: Ogiltig upptäcktsinformation togs emot → **Ogiltig information mottogs vid enhetsupptäckten.** — Använder en tydligare svensk formulering för discovery i detta sammanhang.
- `component::lametric::config::abort::link_local_address`: Link-local-adresser stöds inte → **Länklokala adresser stöds inte.** — Svenskar termen; den tekniska innebörden av link-local bevaras.

API-token saknar behörighet att sätta `is_reviewed=true` (403 vid granskningsflaggan); detta påverkar inte sparandet av textvärdena.

## TM och backup

TM-manifestet innehåller 120 rader, men 18 äldre alias mappas till aktiva nycklar och dedupliceras mot övriga poster innan TMX skrivs. Fem ej mappade äldre poster behålls med status för källvägsuppföljning. Före batchen hade den kanoniska TMX-filen 47 485 enheter; förväntat efter batchen 47 605.

Se QA, radmanifest och TMX-manifest för fullständiga värden och API-kontroller.
