# Home Assistant Core, batch 125: position 15638–15757

## Omfattning och verifiering

Samtliga 120 nycklar granskades mot Core `7c74666feee00510df9b690fd6bcbdc5cc40e700` och tidigare rapporter. Intervallet innehåller 93 direkta källmatchningar, 23 referenser och 4 historiska nycklar utan aktiv källväg. Samtliga 4 historiska nycklar var redan rapporterade; de 116 aktiva posterna är nygranskade. Alla 23 referenser matchar sina 16 ägare. Platshållare 120/120, tomma mål 0 och pluralposter 0. 27 ändringar sparades och API-lästes tillbaka.

## Ändringar sparade i Lokalise

### `component::group::services::set::fields::object_id::description`
- Engelska: Object ID of this group. This object ID is used as part of the entity ID. Entity ID format: [domain].[object_id].
- Före: Objekt-ID för denna grupp. Detta objekt-ID används som en del av entitets-ID:t. Format för entitets-ID: [domän].[objekt_id].
- Efter: Objekt-ID för gruppen. Objekt-ID:t ingår i entitets-ID:t. Format för entitets-ID: [domain].[object_id].
- Motivering: Bevarar den tekniska formatmallen oförändrad och gör beskrivningen kortare.

### `component::group::services::remove::fields::object_id::description`
- Engelska: Object ID of this group. This object ID is used as part of the entity ID. Entity ID format: [domain].[object_id].
- Före: Objekt-ID för denna grupp. Detta objekt-ID används som en del av entitets-ID:t. Format för entitets-ID: [domän].[objekt_id].
- Efter: Objekt-ID för gruppen. Objekt-ID:t ingår i entitets-ID:t. Format för entitets-ID: [domain].[object_id].
- Motivering: Synkroniserar referensmålet med ägartexten och bevarar formatmallen.

### `component::text::services::set_value::description`
- Engelska: Sets the value of a text entity.
- Före: Anger värdet.
- Efter: Anger värdet för en textentitet.
- Motivering: Återger den utelämnade informationen om vilken typ av värde som ställs in.

### `component::text::services::set_value::name`
- Engelska: Set text value
- Före: Ange värde
- Efter: Ange textvärde
- Motivering: Gör tjänstenamnet specifikt för textvärdet.

### `component::notify::services::notify::fields::data::description`
- Engelska: Some integrations provide extended functionality via this field. For more information, refer to the integration documentation.
- Före: Vissa integrationer tillhandahåller utökad funktionalitet via detta fält. Mer information finns i dokumentationen för integrationen.
- Efter: Vissa integrationer utökar funktionaliteten med det här fältet. Mer information finns i integrationens dokumentation.
- Motivering: Förenklar den tunga konstruktionen och gör hänvisningen idiomatisk.

### `component::notify::services::persistent_notification::fields::data::description`
- Engelska: Some integrations provide extended functionality via this field. For more information, refer to the integration documentation.
- Före: Vissa integrationer tillhandahåller utökad funktionalitet via detta fält. Mer information finns i dokumentationen för integrationen.
- Efter: Vissa integrationer utökar funktionaliteten med det här fältet. Mer information finns i integrationens dokumentation.
- Motivering: Synkroniserad parallelltext; samma källa och innebörd.

### `component::notify::services::notify::fields::title::description`
- Engelska: Title for your notification.
- Före: Rubrik för din avisering.
- Efter: Aviseringens rubrik.
- Motivering: Tar bort onödigt direkt tilltal i ett fältnamn.

### `component::notify::services::persistent_notification::fields::title::description`
- Engelska: Title of the notification.
- Före: Rubrik för din avisering.
- Efter: Aviseringens rubrik.
- Motivering: Tar bort onödigt direkt tilltal i ett fältnamn.

### `component::zha::services::clear_lock_user_code::fields::code_slot::description`
- Engelska: Code slot to clear code from.
- Före: Kodplats att rensa kod från.
- Efter: Kodplatsen vars kod ska raderas.
- Motivering: Rättar den oidiomatiska prepositionen och tydliggör vad som raderas.

### `component::zha::services::clear_lock_user_code::name`
- Engelska: Clear lock user
- Före: Ta bort låsanvändare
- Efter: Ta bort låsets användarkod
- Motivering: Nuvarande text låter som att en låsanvändare tas bort; tjänsten rensar användarkoden.

### `component::zha::services::disable_lock_user_code::fields::code_slot::description`
- Engelska: Code slot to disable.
- Före: Kodplats att inaktivera.
- Efter: Kodplatsen vars kod ska inaktiveras.
- Motivering: Förtydligar att det är koden på platsen som inaktiveras.

### `component::zha::services::disable_lock_user_code::name`
- Engelska: Disable lock user
- Före: Inaktivera låsanvändare
- Efter: Inaktivera låsets användarkod
- Motivering: Tjänsten gäller användarkoden på låset, inte användaren.

### `component::zha::services::enable_lock_user_code::fields::code_slot::description`
- Engelska: Code slot to enable.
- Före: Kodplats att aktivera.
- Efter: Kodplatsen vars kod ska aktiveras.
- Motivering: Förtydligar att det är koden på platsen som aktiveras.

### `component::zha::services::enable_lock_user_code::name`
- Engelska: Enable lock user
- Före: Aktivera låsanvändare
- Efter: Aktivera låsets användarkod
- Motivering: Tjänsten gäller användarkoden på låset, inte användaren.

### `component::zha::services::issue_zigbee_cluster_command::description`
- Engelska: Issues a command on the specified cluster on the specified entity.
- Före: Utfärdar ett kommando på det angivna klustret på den angivna enheten.
- Efter: Skickar ett kommando till det angivna klustret på den angivna entiteten.
- Motivering: Använder idiomatiskt svenskt verb och rättar Home Assistant-termen entitet.

### `component::zha::services::issue_zigbee_group_command::fields::cluster_id::description`
- Engelska: ZCL cluster to send command to.
- Före: ZCL-kluster att skicka kommando till.
- Efter: ZCL-klustret som kommandot ska skickas till.
- Motivering: Gör fältbeskrivningen fullständig och idiomatisk.

### `component::zha::services::issue_zigbee_group_command::fields::cluster_type::name`
- Engelska: Cluster type
- Före: Kluster-typ
- Efter: Klustertyp
- Motivering: Rättar särskrivningen till svensk sammansättning.

### `component::zha::services::issue_zigbee_group_command::fields::group::description`
- Engelska: Hexadecimal address of the group.
- Före: Hexadecimal adress för gruppen.
- Efter: Gruppens hexadecimala adress.
- Motivering: Gör ordföljden naturligare.

### `component::zha::services::issue_zigbee_group_command::name`
- Engelska: Issue Zigbee group command
- Före: Utfärda kommando för Zigbee-grupp
- Efter: Skicka Zigbee-gruppkommando
- Motivering: Använder ett naturligare tjänsteverb och sammansättning.

### `component::zha::services::permit::fields::duration::description`
- Engelska: Time to permit joins.
- Före: Tid att tillåta anslutningar.
- Efter: Hur länge nya enheter får ansluta.
- Motivering: Uttrycker varaktigheten tydligt i sitt UI-sammanhang.

### `component::zha::services::permit::fields::ieee::description`
- Engelska: IEEE address of the node permitting new joins.
- Före: IEEE-adress för den nod som tillåter nya anslutningar.
- Efter: IEEE-adress till noden som tillåter nya enheter att ansluta.
- Motivering: Gör kopplingen mellan noden och nya anslutningar tydligare.

### `component::zha::services::permit::fields::install_code::description`
- Engelska: Install code of the joining device (must be combined with the 'Source IEEE' field).
- Före: Installationskod för den anslutande enheten (måste kombineras med fältet för IEEE-källadress).
- Efter: Installationskod för enheten som ska ansluta (måste kombineras med fältet ”Källans IEEE-adress”).
- Motivering: Synkroniserar fälthänvisningen med namnet på fältet Source IEEE.

### `component::zha::services::permit::fields::source_ieee::description`
- Engelska: IEEE address of the joining device (must be combined with the 'Install code' field).
- Före: IEEE-adress för den anslutande enheten (måste kombineras med fältet för installationskod).
- Efter: IEEE-adress till enheten som ska ansluta (måste kombineras med fältet ”Installationskod”).
- Motivering: Hänvisar tydligt till det namngivna installationskodsfältet.

### `component::zha::services::permit::fields::source_ieee::name`
- Engelska: Source IEEE
- Före: Källa IEEE
- Efter: Källans IEEE-adress
- Motivering: Översätter fältnamnet begripligt och gör adressens roll tydlig.

### `component::zha::services::set_lock_user_code::fields::code_slot::description`
- Engelska: Code slot to set the code in.
- Före: Kodplats för att ställa in koden för.
- Efter: Kodplats där användarkoden ska anges.
- Motivering: Rättar den oidiomatiska prepositionen och förtydligar koden.

### `component::zha::services::set_lock_user_code::fields::user_code::description`
- Engelska: Code to set.
- Före: Kod att ställa in.
- Efter: Användarkoden som ska anges.
- Motivering: Gör fältbeskrivningen naturlig och tydlig.

### `component::zha::services::set_lock_user_code::name`
- Engelska: Set lock user code
- Före: Ange användarkod för lås
- Efter: Ange användarkod för låset
- Motivering: Lägger till bestämd form för ett naturligt svenskt tjänstenamn.

## Granskade nycklar utan ändring

- `component::group::services::reload::name` — `Reload groups` → `Ladda om grupper`
- `component::group::services::remove::description` — `Removes a group.` → `Tar bort en grupp.`
- `component::group::services::remove::fields::object_id::name` — `Object ID` → `Objekt-ID`
- `component::group::services::remove::name` — `Remove group` → `Ta bort grupp`
- `component::group::services::set::description` — `Creates or updates a group.` → `Skapar eller uppdaterar en grupp.`
- `component::group::services::set::fields::add_entities::description` — `List of members to be added to the group. Cannot be used in combination with `Entities` or `Remove entities`.` → `Lista över medlemmar som ska läggas till i gruppen. Kan inte användas i kombination med `Entiteter` eller `Ta bort entiteter`.`
- `component::group::services::set::fields::add_entities::name` — `Add entities` → `Lägg till entiteter`
- `component::group::services::set::fields::all::description` — `Enable this option if the group should only be used when all entities are in state `on`.` → `Aktivera detta alternativ om gruppen endast ska användas när alla entiteter har tillståndet `on`.`
- `component::group::services::set::fields::all::name` — `All` → `Alla`
- `component::group::services::set::fields::entities::description` — `List of all members in the group. Cannot be used in combination with `Add entities` or `Remove entities`.` → `Lista över alla medlemmar i gruppen. Kan inte användas i kombination med `Lägg till entiteter` eller `Ta bort entiteter`.`
- `component::group::services::set::fields::entities::name` — `Entities` → `Entiteter`
- `component::group::services::set::fields::icon::description` — `Name of the icon for the group.` → `Namn på ikonen för gruppen.`
- `component::group::services::set::fields::icon::name` — `Icon` → `Ikon`
- `component::group::services::set::fields::name::description` — `Name of the group.` → `Namn på gruppen.`
- `component::group::services::set::fields::name::name` — `Name` → `Namn`
- `component::group::services::set::fields::object_id::name` — `Object ID` → `Objekt-ID`
- `component::group::services::set::fields::remove_entities::description` — `List of members to be removed from a group. Cannot be used in combination with `Entities` or `Add entities`.` → `Lista över medlemmar som ska tas bort från en grupp. Kan inte användas i kombination med `Entiteter` eller `Lägg till entiteter`.`
- `component::group::services::set::fields::remove_entities::name` — `Remove entities` → `Ta bort entiteter`
- `component::group::services::set::name` — `Set group` → `Ställ in grupp`
- `component::text::services::set_value::fields::value::description` — `Enter your text.` → `Skriv in din text.`
- `component::text::services::set_value::fields::value::name` — `Value` → `Värde`
- `component::notify::services::notify::description` — `Sends a notification message to selected targets.` → `Skickar ett aviseringsmeddelande till valda mål.`
- `component::notify::services::notify::fields::data::name` — `Data` → `Data`
- `component::notify::services::notify::fields::message::description` — `Message body of the notification.` → `Aviseringens meddelandetext.`
- `component::notify::services::notify::fields::message::name` — `Message` → `Meddelande`
- `component::notify::services::notify::fields::target::description` — `Some integrations allow you to specify the targets that receive the notification. For more information, refer to the integration documentation.` → `I vissa integrationer kan du ange vilka mål som ska få aviseringen. Mer information finns i integrationens dokumentation.`
- `component::notify::services::notify::fields::target::name` — `Target` → `Mål`
- `component::notify::services::notify::fields::title::name` — `Title` → `Rubrik`
- `component::notify::services::notify::name` — `Send a notification` → `Skicka en avisering`
- `component::notify::services::persistent_notification::description` — `Sends a notification that is visible in the notifications panel.` → `Skickar en avisering som visas i aviseringspanelen.`
- `component::notify::services::persistent_notification::fields::data::name` — `Data` → `Data`
- `component::notify::services::persistent_notification::fields::message::description` — `Message body of the notification.` → `Aviseringens meddelandetext.`
- `component::notify::services::persistent_notification::fields::message::name` — `Message` → `Meddelande`
- `component::notify::services::persistent_notification::fields::title::name` — `Title` → `Rubrik`
- `component::notify::services::persistent_notification::name` — `Send a persistent notification` → `Skicka en beständig avisering`
- `component::zha::services::clear_lock_user_code::description` — `Clears a user code from a lock.` → `Raderar en användarkod från ett lås.`
- `component::zha::services::clear_lock_user_code::fields::code_slot::name` — `Code slot` → `Kodplats`
- `component::zha::services::disable_lock_user_code::description` — `Disables a user code on a lock.` → `Inaktiverar en användarkod på ett lås.`
- `component::zha::services::disable_lock_user_code::fields::code_slot::name` — `Code slot` → `Kodplats`
- `component::zha::services::enable_lock_user_code::description` — `Enables a user code on a lock.` → `Aktiverar en användarkod på ett lås.`
- `component::zha::services::enable_lock_user_code::fields::code_slot::name` — `Code slot` → `Kodplats`
- `component::zha::services::issue_zigbee_cluster_command::fields::args::description` — `Arguments to pass to the command.` → `Argument som ska skickas med kommandot.`
- `component::zha::services::issue_zigbee_cluster_command::fields::args::name` — `Args` → `Argument`
- `component::zha::services::issue_zigbee_cluster_command::fields::cluster_id::description` — `ZCL cluster to retrieve attributes for.` → `ZCL-kluster att hämta attribut för.`
- `component::zha::services::issue_zigbee_cluster_command::fields::cluster_id::name` — `Cluster ID` → `Kluster-ID`
- `component::zha::services::issue_zigbee_cluster_command::fields::cluster_type::description` — `Type of the cluster.` → `Typ av kluster.`
- `component::zha::services::issue_zigbee_cluster_command::fields::cluster_type::name` — `Cluster type` → `Kluster-typ`
- `component::zha::services::issue_zigbee_cluster_command::fields::command::description` — `ID of the command to execute.` → `ID för kommandot som ska köras.`
- `component::zha::services::issue_zigbee_cluster_command::fields::command::name` — `Command` → `Kommando`
- `component::zha::services::issue_zigbee_cluster_command::fields::command_type::description` — `Type of the command to execute.` → `Typ av kommando som ska köras.`
- `component::zha::services::issue_zigbee_cluster_command::fields::command_type::name` — `Command Type` → `Typ av kommando`
- `component::zha::services::issue_zigbee_cluster_command::fields::endpoint_id::description` — `Endpoint ID for the cluster.` → `Slutpunkts-ID för klustret.`
- `component::zha::services::issue_zigbee_cluster_command::fields::endpoint_id::name` — `Endpoint ID` → `Slutpunkts-ID`
- `component::zha::services::issue_zigbee_cluster_command::fields::ieee::description` — `IEEE address for the device.` → `IEEE-adress för enheten.`
- `component::zha::services::issue_zigbee_cluster_command::fields::ieee::name` — `IEEE` → `IEEE`
- `component::zha::services::issue_zigbee_cluster_command::fields::manufacturer::description` — `Manufacturer code. Use a value of "-1" to force no code to be set.` → `Tillverkarkod. Ange "-1" för att inte sätta någon kod.`
- `component::zha::services::issue_zigbee_cluster_command::fields::manufacturer::name` — `Manufacturer` → `Tillverkare`
- `component::zha::services::issue_zigbee_cluster_command::fields::params::description` — `Parameters to pass to the command.` → `Parametrar som ska skickas med kommandot.`
- `component::zha::services::issue_zigbee_cluster_command::fields::params::name` — `Params` → `Parametrar`
- `component::zha::services::issue_zigbee_cluster_command::name` — `Issue Zigbee cluster command` → `Utfärda kommando för Zigbee-kluster`
- `component::zha::services::issue_zigbee_group_command::description` — `Issues a command on the specified cluster on the specified group.` → `Utfärdar ett kommando på det angivna klustret på den angivna gruppen.`
- `component::zha::services::issue_zigbee_group_command::fields::args::description` — `Arguments to pass to the command.` → `Argument som ska skickas med kommandot.`
- `component::zha::services::issue_zigbee_group_command::fields::args::name` — `Args` → `Argument`
- `component::zha::services::issue_zigbee_group_command::fields::cluster_id::name` — `Cluster ID` → `Kluster-ID`
- `component::zha::services::issue_zigbee_group_command::fields::cluster_type::description` — `Type of the cluster.` → `Typ av kluster.`
- `component::zha::services::issue_zigbee_group_command::fields::command::description` — `ID of the command to execute.` → `ID för kommandot som ska köras.`
- `component::zha::services::issue_zigbee_group_command::fields::command::name` — `Command` → `Kommando`
- `component::zha::services::issue_zigbee_group_command::fields::group::name` — `Group` → `Grupp`
- `component::zha::services::issue_zigbee_group_command::fields::manufacturer::description` — `Manufacturer code. Use a value of "-1" to force no code to be set.` → `Tillverkarkod. Ange "-1" för att inte sätta någon kod.`
- `component::zha::services::issue_zigbee_group_command::fields::manufacturer::name` — `Manufacturer` → `Tillverkare`
- `component::zha::services::permit::description` — `Allows nodes to join the Zigbee network.` → `Tillåter noder att ansluta sig till Zigbee-nätverket.`
- `component::zha::services::permit::fields::duration::name` — `Duration` → `Varaktighet`
- `component::zha::services::permit::fields::ieee::name` — `IEEE` → `IEEE`
- `component::zha::services::permit::fields::install_code::name` — `Install code` → `Installationskod`
- `component::zha::services::permit::fields::qr_code::description` — `Provides both the IEEE address and the install code of the joining device (different between vendors).` → `Anger både IEEE-adressen och installationskoden för den anslutande enheten (skiljer sig åt mellan olika leverantörer).`
- `component::zha::services::permit::fields::qr_code::name` — `QR code` → `QR-kod`
- `component::zha::services::permit::name` — `Permit` → `Tillåt`
- `component::zha::services::remove::description` — `Removes a node from the Zigbee network.` → `Tar bort en nod från Zigbee-nätverket.`
- `component::zha::services::remove::fields::ieee::description` — `IEEE address of the node to remove.` → `IEEE-adressen till noden som ska tas bort.`
- `component::zha::services::remove::fields::ieee::name` — `IEEE` → `IEEE`
- `component::zha::services::remove::name` — `Remove` → `Ta bort`
- `component::zha::services::set_lock_user_code::description` — `Sets a user code on a lock.` → `Ställer in en användarkod på ett lås.`
- `component::zha::services::set_lock_user_code::fields::code_slot::name` — `Code slot` → `Kodplats`
- `component::zha::services::set_lock_user_code::fields::user_code::name` — `Code` → `Kod`
- `component::zha::services::set_zigbee_cluster_attribute::description` — `Sets an attribute value for the specified cluster on the specified entity.` → `Anger ett attributvärde för det angivna klustret på den angivna entiteten.`
- `component::zha::services::set_zigbee_cluster_attribute::fields::attribute::description` — `ID of the attribute to set.` → `ID för attributet som ska ställas in.`
- `component::zha::services::set_zigbee_cluster_attribute::fields::attribute::name` — `Attribute` → `Attribut`
- `component::zha::services::set_zigbee_cluster_attribute::fields::cluster_id::description` — `ZCL cluster to retrieve attributes for.` → `ZCL-kluster att hämta attribut för.`
- `component::zha::services::set_zigbee_cluster_attribute::fields::cluster_id::name` — `Cluster ID` → `Kluster-ID`

## Historiska rader utan aktiv Core-källväg

- `component::zha::services::reconfigure_device::description` — `Reconfigures a ZHA device (heal device). Use this if you are having issues with the device. If the device in question is a battery-powered device, ensure it is awake and accepting commands when you use this action.` → `Omkonfigurerar en ZHA-enhet (reparera enhet). Använd detta om du har problem med enheten. Om enheten i fråga är en batteridriven enhet ska du se till att den är vaken och accepterar kommandon när du använder den här åtgärden.` (redan rapporterad historisk Lokalise-rad)
- `component::zha::services::reconfigure_device::fields::ieee::description` — `IEEE address of the device to reconfigure.` → `IEEE-adressen till enheten som ska omkonfigureras.` (redan rapporterad historisk Lokalise-rad)
- `component::zha::services::reconfigure_device::fields::ieee::name` — `IEEE` → `IEEE` (redan rapporterad historisk Lokalise-rad)
- `component::zha::services::reconfigure_device::name` — `Reconfigure device` → `Konfigurera om enheten` (redan rapporterad historisk Lokalise-rad)

## Verktyg och uppföljning

`svlang skrivregler` rapporterade inga fel; de 27 ändrade texterna fick i genomsnitt 10,0/10 i den individuella naturlighetskontrollen. Hunspell-SV kompletterades med `kodplatsen` och `ZCL-klustret`. Regressionsordlistan är ren i båda lexikonen (0 saknade ord); den enda kvarvarande stavningsflaggan är kontrollerade kod- och teknikidentifierare.

## TMX och fortsättning

Kanonisk TMX före batchen: 55452 poster, SHA-256 `b0e7819dbb6f9c72b1f50e20dab6a1a62aed323a3cabdb3b5e42c7e85a363efc`. Nästa position: **15758**. `is_reviewed` går inte att sätta via Lokalise-API:t (HTTP 403 i tidigare försök); textvärdena är ändå sparade och GET-lästa tillbaka. Granskningen fortsätter.
