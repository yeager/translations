# Home Assistant Core – granskning 0283

Datum: 2026-12-01  |  Lokalise-projekt: `130246255a974bd3b5e8a1.51616605`  |  Core-källa: `45570187c1096169efe67aad1dcf0890aef6f935`

120/120 poster granskade per nyckel mot ögonblicksbild och aktuell Core-källa. Samtliga 120 återlästa från Lokalise; 0 tomma, 0 pluralposter, 0 obekräftade. Platshållarjämförelse: 0 avvikelser. 6 uppdateringar sparade och API-lästa tillbaka; 21/23 referenser matchar live-mål; 2 historiska Overkiz-kontextundantag behålls (`Kyla`/`Värme` för valbara driftlägen mot `Kyler`/`Värmer` för HVAC-åtgärder).

## Ändringar som sparats i Lokalise

### `component::lamarzocco::entity::number::prebrew_time_off::name`
- Befintlig text (före granskningen): Av-tid för förbryggning
- Föreslagen/sparad text: Paus före förbryggning
- Kommentar: Förtydligar av-tid som pausen före förbryggningen.

### `component::ntfy::config::step::user::sections::auth::description`
- Befintlig text (före granskningen): Beroende på om servern har stöd för åtkomstkontroll kan vissa ämnen vara skrivskyddade eller lässkyddade, så att bara användare med rätt inloggningsuppgifter kan prenumerera på dem eller publicera till dem. Ange ett användarnamn och lösenord för att publicera till eller prenumerera på skyddade ämnen. Home Assistant skapar automatiskt en åtkomsttoken för autentisering mot ntfy.
- Föreslagen/sparad text: Beroende på om servern har stöd för åtkomstkontroll kan vissa ämnen vara skriv- och/eller lässkyddade, så att bara användare med rätt inloggningsuppgifter kan prenumerera på dem eller publicera meddelanden till dem. Ange ett användarnamn och lösenord om du vill prenumerera på skyddade ämnen eller publicera meddelanden till dem. Home Assistant skapar automatiskt en åtkomsttoken för autentisering mot ntfy.
- Kommentar: Förtydligar publicering/prenumeration och använder konsekvent skrivskydd/lässkydd.

### `component::lamarzocco::entity::number::prebrew_time_on::name`
- Befintlig text (före granskningen): På-tid för förbryggning
- Föreslagen/sparad text: Tid för förbryggning
- Kommentar: Naturligare etikett för tiden som förbryggningen pågår.

### `component::random::selector::sensor_device_class::options::area`
- Befintlig text (före granskningen): Area
- Föreslagen/sparad text: Yta
- Kommentar: Områdets sensorvärde heter yta på svenska.

### `component::homee::entity::number::wind_monitoring_state::name`
- Befintlig text (före granskningen): Tröskelvärde för vindutlösning
- Föreslagen/sparad text: Tröskelvärde för vindaktivering
- Kommentar: Naturligare benämning för vindfunktionens aktiveringsgräns.

### `component::ntfy::config_subentries::topic::abort::invalid_topic`
- Befintlig text (före granskningen): Ogiltigt topic. Endast bokstäver, siffror, understreck eller bindestreck tillåtna.
- Föreslagen/sparad text: Ogiltigt ämne. Endast bokstäver, siffror, understreck och bindestreck är tillåtna.
- Kommentar: Ersätter det oöversatta topic med ämne; tydligare felmeddelande.

## Referenser och historik

`component::lamarzocco::entity::number::preinfusion_time::name` granskades och behölls oförändrad.

Se `0283-details.json` för alla 120 fullständiga nycklar, source/target, granskningsstatus, referensmål och tidigare rapportspår. Overkiz-undantagen har granskats mot den tidigare rapporten och är avsiktliga.

## Källuppföljning

11 gamla Z-Wave JS-nycklar saknar direkt sökväg i Core-källan. Aktuell Z-Wave-källa använder Z-Wave JS-appen, adapterterminologi och ett reviderat flöde; äldre migrate/unplug/restore-texter får därför inte felaktigt märkas som exakt källbekräftade. Nya källnycklar för `config::step::reconfigure`, `config::abort::addon_required`, `config::step::confirm_usb_migration` och `config::step::instruct_unplug` behöver separat Lokalise-inventering och översättningsgranskning.

## Verktyg och TM

svlang kördes på måltext separat: inga anglicismer eller skrivregelfel. Hunspell flaggade egennamn/tekniska markörer (`CoolSelect`, `IronOS`, `admin`, platshållare) och tidigare term; dessa är inte automatiskt språkfel. Terminologi jämfördes med HA-termlistan och Home Assistant-TMX; ntfy topic följer svensk term `ämne`.
