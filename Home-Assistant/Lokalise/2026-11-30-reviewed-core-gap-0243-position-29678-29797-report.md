# Home Assistant Core – granskning av Lokalise-batch 0243

**Datum:** 2026-11-30  
**Källa:** Home Assistant Core `45570187c1096169efe67aad1dcf0890aef6f935`  
**Köpositioner:** råindexpositioner 29 678–29 797.

## Omfattning och kontroller

- 120 poster granskades: 88 direkta strängar, 21 referenser och 11 historiska nycklar vars källväg saknas i aktuell Core.
- 57 poster hade tidigare rapportspår; de matchades via fullständig nyckel.
- Alla 21 referenser verifierades live mot 14 unika ägare; EN- och SV-värden överensstämmer.
- Inga tomma mål, pluralformer eller placeholder-avvikelser i batchen.
- Källvägarna saknas för 11 äldre, tidigare dokumenterade poster; de står som uppföljning och ingår inte som ny verifierad sträng i TMX.

## Korrigeringar sparade och API-lästa tillbaka

| Fullständig nyckel | Före | Efter | Motivering |
|---|---|---|---|
| `component::opentherm_gw::entity::button::cancel_room_setpoint_override::name` | Avbryt åsidosättande av rumsbörvärde | Avbryt tillfälligt åsidosättande av rumstemperaturens börvärde | Tydligare svenskt gränssnittsspråk för att avbryta ett manuellt tillfälligt börvärde. |
| `component::reolink::exceptions::firmware_install_error::message` | Fel vid försök att uppdatera Reolink-firmware: {err} | Det gick inte att uppdatera den fasta programvaran i Reolink-enheten: {err} | Korrigerar svengelska och gör felmeddelandet idiomatiskt; platshållaren bevaras. |
| `component::reolink::exceptions::subscription_error::message` | Fel under ONVIF-lyssning: {err} | Fel vid prenumeration på ONVIF-uppdateringar: {err} | ONVIF-subscription avser prenumeration, inte lyssning. |
| `component::peblar::config::step::zeroconf_confirm::description` | Ställ in din Peblar EV-laddare {hostname}, på IP-address {host}, så att den integreras med Home Assistant. /  / För att göra detta behöver du det lösenord som du använder för att logga in på Peblar EV-laddarens webbgränssnitt. /  / Home Assistant kommer automatiskt att konfigurera din Peblar EV-laddare för användning med Home Assistant. | Konfigurera Peblar-elbilsladdaren {hostname} på IP-adressen {host} för användning med Home Assistant. /  / Du behöver lösenordet som du använder för att logga in i laddarens webbgränssnitt. /  / Home Assistant konfigurerar automatiskt laddaren. | Rättar stavningen av IP-adress, tar bort felaktig interpunktion och upprepningar. |
| `component::backup::issues::automatic_backup_failed_create::title` | Automatisk säkerhetskopia kunde inte skapas | Det gick inte att skapa en automatisk säkerhetskopia | Svensk ordföljd i felrubrik. |
| `component::backup::issues::automatic_backup_failed_upload_agents::description` | Den automatiska säkerhetskopian kunde inte laddas upp till de inställda platserna {failed_agents}. Kontrollera loggarna för mer information. Ett nytt försök kommer att göras vid nästa schemalagda tidpunkt om ett schema för säkerhetskopiering har konfigurerats. | Det gick inte att ladda upp den automatiska säkerhetskopian till de konfigurerade platserna {failed_agents}. Kontrollera loggarna för mer information. Ett nytt försök görs vid nästa schemalagda tidpunkt om ett säkerhetskopieringsschema har konfigurerats. | Rättar satskonstruktion och förkortar tung upprepning. |
| `component::backup::issues::automatic_backup_failed_upload_agents::title` | Automatisk säkerhetskopia kunde inte laddas upp till de inställda platserna | Det gick inte att ladda upp den automatiska säkerhetskopian till de konfigurerade platserna | Svensk ordföljd och konsekvent terminologi. |
| `component::switchbot::config::step::encrypted_choose_method::description` | En krypterad SwitchBot-enhet kan konfigureras i Home Assistant på två olika sätt. /  / Du kan ange nyckel-ID och krypteringsnyckel själv, eller så kan Home Assistant importera dem från ditt SwitchBot-konto. | Du kan konfigurera en krypterad SwitchBot-enhet genom att logga in med OAuth, ange användarnamn och lösenord för SwitchBot-appen eller ange krypteringsnyckeln manuellt. Inloggningsuppgifter och OAuth-token används endast under konfigurationen och sparas inte. | Den befintliga översättningen beskriver helt andra alternativ än den aktuella källtexten. |
| `component::screenlogic::entity::binary_sensor::chem_supply_alarm::name` | {chem} tillförsel larm | Larm om tillförsel av {chem} | Rättar ordföljd och fogning. |
| `component::screenlogic::entity::binary_sensor::cleaner_delay::name` | Fördröjning av renare | Fördröjning av poolrengöring | Den nuvarande formuleringen är svårbegriplig; källan syftar på fördröjning för poolens rengörare. |
| `component::screenlogic::entity::binary_sensor::pool_delay::name` | Fördröjning av pool | Poolfördröjning | Sammansatt svenskt begrepp för statusnamn. |
| `component::screenlogic::entity::binary_sensor::spa_delay::name` | Fördröjning av spa | Spa-fördröjning | Sammansatt svenskt begrepp för statusnamn. |
| `component::screenlogic::entity::binary_sensor::chem_limit::name` | {chem} dosgräns uppnådd | Dosgränsen för {chem} har nåtts | Naturligare svensk formulering. |
| `component::screenlogic::entity::binary_sensor::chem_low_alarm::name` | {chem} lågt larm | Larm om låg nivå av {chem} | Naturligare svensk formulering; kemikalienamnet är variabel. |
| `component::screenlogic::entity::binary_sensor::chem_high_alarm::name` | {chem} högt larm | Larm om hög nivå av {chem} | Naturligare svensk formulering; kemikalienamnet är variabel. |
| `component::screenlogic::entity::binary_sensor::probe_fault_alarm::name` | Fel på sond | Sondfel | Kort statusnamn. |

## Osäkerhet och uppföljning

11 historiska nycklar saknar aktuell källväg; se `review.json` och `audit.txt`. Referensmål som används i batchen verifierades; olösta referensmål: 0. `SI corrosive` (ScreenLogic) är kortnamn vars produktbetydelse inte framgår av strängen; lämnades oförändrat och bör kontrolleras mot produktdokumentation.

Kanonisk HA-TMX validerad med 63 338 enheter. SHA-256: `ab34e1fbb38a2d68d6c42f5854230e677635c68c4bea9ef9321e068f6ef20141`. Rapport/granskningsunderlag till `yeager/translations`; enbart TM/TMX till `yeager/swedish-tm`.

Nästa råindexposition: **29 798**. Detta är inte ett antal återstående ogranskade nycklar; total kvar-räkning kräver full nyckelavstämning.
