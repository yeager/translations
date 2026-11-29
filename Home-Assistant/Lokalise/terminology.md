# Home Assistant: svenska termer

Senast uppdaterad: 2026-11-29

Listan innehåller beslut som är kontrollerade i Home Assistants konkreta
entitets- och UI-kontext. Den är inte en generell ordlista och ersätter inte
källtextens sammanhang.

| Engelska | Svenska | Kontext och kommentar |
| --- | --- | --- |
| cloud services | molntjänster | HP Printer, binär sensors etikett för tillgängliga tjänster. |
| cloud registered | registrerad i molnet | HP Printer, registreringsstatus. |
| paper jam | pappersstopp | HP Printer, skrivarfel och räknarstatus. |
| scanner jam | pappersstopp i dokumentmataren | HP Printer, pappersstopp i dokumentmataren enligt komponentens dokumentation. |
| printed pages | utskrivna sidor | HP Printer, ackumulerad räknare. |
| copied pages | kopierade sidor | HP Printer, ackumulerad räknare. |
| scanned pages | skannade sidor | HP Printer, ackumulerad räknare. |
| faxed pages | faxade sidor | HP Printer, ackumulerad räknare. |
| scanned pages from glass | skannade sidor från skannerglaset | HP Printer, flatbäddsskannerns räknare; förtydligar att glaset är skannerns. |
| copied black and white pages | kopierade svartvita sidor | HP Printer, räknare för svartvita kopior. |
| copied color pages | kopierade färgsidor | HP Printer, räknare för färgkopior. |
| close door or cover | stäng luckan eller locket | HP Printer, aktiv åtgärdsstatus. |
| shutting down | stängs av | HP Printer, pågående status. |
| manufacturing date | tillverkningsdatum | HP Printer, informationsfält. |
| paper mispicks | pappersmatningsfel | HP Printer, räknare för misslyckade pappersmatningar. |
| scanner mispicks | matningsfel i dokumentmataren | HP Printer, räknare för misslyckade matningar i dokumentmataren. |
| faxed pages from document feeder | faxade sidor från dokumentmataren | HP Printer, faxräknare. |
| faxed pages from glass | faxade sidor från skannerglaset | HP Printer, faxräknare via skannerglaset. |
| faxed pages from computer | faxade sidor från datorn | HP Printer, faxräknare för datorutskick. |
| consumable installation date | installationsdatum för [färg] patron | HP Printer, datum då en bläck- eller tonerpatron installerades. |
| consumable level | nivå för [färg] patron | HP Printer, procentuell kvarvarande mängd för patronen. |
| consumable manufacturing date | tillverkningsdatum för [färg] patron | HP Printer, informationsfält. |
| consumable pages printed | utskrivna sidor med [färg] patron | HP Printer, ackumulerad patronräknare. |
| consumable pages remaining | återstående sidor för [färg] patron | HP Printer, uppskattning för patronen. |
| consumable warranty expiration date | garantins utgångsdatum för [färg] patron | HP Printer, informationsfält. |
| genuine refills | äkta påfyllningar för [färg] patron | HP Printer, diagnostisk ackumulerande räknare. |
| counterfeit refills | förfalskade påfyllningar för [färg] patron | HP Printer, diagnostisk ackumulerande räknare. |
| indoor humidity | luftfuktighet inomhus | Helty Cloud och andra klimatentiteter; egenskapsnamn. |
| indoor temperature | inomhustemperatur | Helty Cloud och andra klimatentiteter; egenskapsnamn. |
| outdoor temperature | utomhustemperatur | Helty Cloud och andra klimatentiteter; egenskapsnamn. |
| thinking type | typ av resonemang | Anthropic, val för hur Claude använder ytterligare token. |
| effort | ansträngning | Anthropic, val för hur många token Claude använder vid svar. |

| Honeywell temporary hold | tillfällig temperaturhållning | Honeywell-termostat: håller en vald temperatur till ett angivet klockslag innan schemat återupptas. |
| RF timing | RF-puls eller RF-paus (med längd) | Broadlink: källkoden använder växlande pulser och pauser; termen avser längden på en enskild del, inte en generell ”RF-timing”. |
| Cooking end | sluttid för tillagningen | VeSync: tidsstämpelsensor för när airfryerns tillagning slutar. |
| Substream | sekundär videoström | Hikvision-kamera: alternativ videoström. |
| Total carbohydrates | totala kolhydrater | Google Health: etikett för näringsvärde. |
| Sync baskets | synkronisering av korgar | VeSync: binär statussensor som visar om airfryerns korgar synkroniseras. |
| Standby | viloläge | VeSync-status; följer Home Assistants gemensamma översättning och ersätter en tidigare avvikande term. |

| Scratch status | klådfrekvens | Tractive: visar hur ofta hunden kliar sig; produktens hälsokort jämför kliandet med normalnivån. |

| Fan request | begäran om fläktdrift | AeroSmart: diagnostisk signal från värmepumpen eller zonstyrningen som begär fläktdrift. |

| Hot water electric heater request | begäran om elvärme för varmvatten | AeroSmart: begäran om att elvärmaren värmer bruksvatten; inte en begäran om varmvatten från elvärmaren. |

| Hot water heat pump request | begäran om varmvattenuppvärmning med värmepump | AeroSmart: begäran om bruksvattenuppvärmning via värmepump. |

| Outdoor brine temperature sensor fault | fel på köldbärarens utetemperaturgivare | AeroSmart: brine avser vätskan i värmepumpens köldbärarkrets, inte uteluften. |

| NAD IR Remote | IR-styrning för NAD-enhet | Home Assistant-integrationen styr NAD-utrustning med en vald infraröd sändare; det är inte en fysisk fjärrkontroll. |

| Tile device | Tile-enhet | Tile BLE: Tile är produktnamnet på en spårningsbricka; håll produktnamnet oförändrat i svenska sammansättningar. |

| backup location | säkerhetskopieringskatalog | SFTP Storage: fjärrkatalogen där säkerhetskopior lagras. |

| Switcher sensor | Switcher-sensor | Switcher är produktnamn; bindestreck tydliggör sammansättningen före den svenska böjningen. |

| electric current | strömstyrka | HotSpring-spa: värdena anges i ampere; skilj den elektriska storheten från allmän ström. |

| apparent power | skenbar effekt | HotSpring-spa: mätvärdet anges i voltampere (VA), inte watt. |

| alder pollen | alpollen | IRM KMI: pollen från al (trädet); svensk artbenämning. |

| ash pollen | askpollen | IRM KMI: pollen från ask (trädet); svensk artbenämning. |

| mugwort pollen | gråbopollen | IRM KMI: mugwort benämns gråbo på svenska. |

| sleeping device | vilande enhet | Shelly: en batteridriven enhet som vaknar periodiskt och därför inte kan ta emot kommandon hela tiden. |
| AC input strength | AC-ingångens styrka | Victron GX: val med lägena Strong och Weak för växelströmsingången. |
| High current | hög strömstyrka | Victron GX: batteriets strömlarm; strömstyrka avser den elektriska storheten. |
| Disable PV | inaktivera solcellsproduktionen | Victron GX: PV återges som solcellsproduktion enligt svensk produktterminologi. |
| Disable PV inverters | inaktivera solcellsväxelriktare | Victron GX: PV-inverters är växelriktare för solceller. |
| Disable all PV | inaktivera all solcellsproduktion | Victron GX: skiljer avstängning av all solcellsproduktion från en enskild PV-växelriktare. |
| Maximum continuous current | maximal kontinuerlig strömstyrka | Enphase Envoy-generator: mätvärdet anges i ampere. |
| Nameplate rating | märkeffekt | Enphase Envoy-generator: källkoden anger en effektklass i kilowatt. |
| Start battery level | batterinivå för generatorstart | Enphase Envoy-generator: laddningsnivå i procent som utlöser start. |
| Stop battery level | batterinivå för generatorstopp | Enphase Envoy-generator: laddningsnivå i procent som utlöser stopp. |

| Routing | routning | KNXnet/IP: svensk nätverksterm för vidarebefordran mellan KNX-nät. |
| Secure routing | säker routning | KNX IP Secure: krypterad routing; behåll skillnaden mot säker tunnling. |
| Backbone key | stamnätsnyckel | KNX IP Secure: nyckel för KNX-stamnätet; visas i ETS-projektets säkerhetsrapport. |
| Keyring file | nyckelringsfil | KNX: exporterad `.knxkeys`-fil med nycklar. |
| Plugged in | inkopplad | A Better Routeplanner: bilen är fysiskt ansluten till laddaren men behöver inte ladda. |
| Relay switched | reläet har växlat läge | UniFi Protect: händelseetikett när ett relä växlar tillstånd. |
| SMHI API | SMHI:s API | Genitivformen används i felmeddelanden om anrop till myndighetens API. |
| polled (register) | register som systemet läser av på begäran | Nibe MODBUS: skiljer register som pumpen skickar spontant från register som systemet hämtar genom aktiv avläsning. |

| polling | regelbunden hämtning | SmartyPlants: beskriver att Home Assistant hämtar mätvärden när webhook-signering inte används. |
| signing secret | signeringshemlighet | SmartyPlants-webhook: hemlighet som används för att verifiera inkommande uppdateringar. |
| firmware version | version av fast programvara | BLUETTI: versionsuppgift för batteriets inbyggda programvara. |
| total charged energy | total energi som har laddats | BLUETTI Modbus: ackumulerad energisensor i Wh. |
| total discharged energy | total energi som har laddats ur | BLUETTI Modbus: ackumulerad energisensor i Wh, parallell med total laddad energi. |
| destination folder | målmapp | WebDAV: mappen dit filer överförs; den skapas automatiskt om den saknas. |

| state changes | tillståndsändringar | Recorder: ändringar i en entitets tillstånd; skilj antalet ändringar från antalet returnerade segment. |
| entity | entitet | Home Assistant: ett övervakat objekt med tillstånd och attribut; skilj det från en fysisk enhet. |
| truncation | avkortning | Recorder: kortar ned historik när en gräns överskrids i stället för att utlösa ett fel. |
| country subdivision | administrativ region | Workday: omfattar delstat, territorium, provins eller region inom det valda landet. |
| Circulate (fan mode) | cirkulation | Alexa-termostat: lägesnamn för fläktdrift, inte en instruktion. |
| application scope | scope `application` | SmartThings: exakt behörighetsomfång som måste vara aktiverat för den personliga åtkomsttokenen. |
| pushed updates | uppdateringar via webhook | SmartyPlants: uppdateringar som skickas till Home Assistant via webhook och verifieras med signeringshemligheten. |

## Status

De två molnstatusetiketterna, `scanner_jams`, fem räknaretiketter, tre
skrivarstatusvärden, tre matnings- och informationsfält samt tre faxräknare är
sparade i Lokalise och återlästa där. Övriga texter i batch 41–45 var redan
korrekta vid den oberoende verifieringen.

Batch 48 omfattar 30 sparade och återlästa patronfält för svart, cyan,
magenta, trefärg och gul patron. Påfyllningsräknare är medvetet utelämnade
i väntan på en tydligare betydelsekontroll. Den kontrollen är nu genomförd:
batch 50 omfattar tio sparade och återlästa diagnostiska
påfyllningsräknare.

| blueprint | blueprint | Home Assistant: återanvändbar konfigurationsmall; skriv blueprinten i löptext. |
| cover entity | cover-entitet | Home Assistant template-varningar; behåll domännamnet `cover` för att identifiera rätt entitetstyp. |
| Apnea-hypopnea index | apné-hypopné-index | Withings AHI-sensor; etablerad medicinsk form enligt [1177](https://www.1177.se/sjukdomar--besvar/lungor-och-luftvagar/andningssvarigheter-och-andningsuppehall/obstruktiv-somnapne/). |
| Out of bed count | antal uppstigningar ur sängen | Withings sömnsensor som räknar hur många gånger personen stigit upp. |
| Awake after sleep onset | vaken tid efter insomnandet | Withings sömnmått; avser vaken tid efter att personen somnat. |
| set level action | åtgärd för att ställa in ljusstyrkan | Home Assistant template-konfiguration: `set level` syftar på att ställa in brightness. |

| stationboard | avgångstavla | Swiss Public Transport: visar eller hämtar avgångar vid en station; stationskort är inte en naturlig svensk produktterm. |

| Return path temperature | returluftstemperatur | Intesis Modbus: givaren rapporterar temperaturen i inomhusenhetens returluft enligt HMS Networks manual. |

| Outdoor intake temperature | uteluftens inloppstemperatur | Intesis Modbus: separat temperaturmätare för luftintaget utomhus; håll isär den från returluftstemperaturen. |

| via stations | mellanstationer | Swiss Public Transport: stationer som rutten passerar på vägen till slutstationen. |

| indicator luminance level | indikatorns luminansnivå | ZHA-diagnostik: nivå för indikatorns luminans, inte indikatorns driftsläge. |

| Wi-Fi signal | Wi-Fi-signalstyrka | BUSY Bar-sensor visar styrkan hos den trådlösa anslutningen. |

| access token | åtkomsttoken | BUSY Bar-felmeddelandet avser token som används för att få åtkomst; termen hålls skild från API-nyckelns konfigurationsfält. |

| station where the connection starts | stationen där resan börjar | Swiss Public Transport: startstationen för en kollektivtrafikresa; anslutning är för vagt i den här reskontexten. |

| build plate | byggplatta | Bambu Lab: uppvärmd platta som föremålet skrivs ut på; term för den aktuella skrivarplattformen. |
| slicing | skikta | Bambu Lab-utskriftsstatus: omvandlar modellen till utskriftslager; statusetiketten är verbet ”Skiktar”. |
| Print finish | beräknad sluttid | Bambu Lab: tidsstämpelsensor för när utskriften beräknas bli klar. |
| Effect background | bakgrundsfärg för effekt | Shelly LED-remsa: bakgrundsfärgen som används av den valda ljuseffekten. |

| holiday categories | helgdagskategorier | Home Assistant Holiday: dessa är högtids-/helgdagskategorier, inte semesterkategorier. |
| province / subdivision | provins eller delstat | Holiday-integrationen omfattar olika länders geografiska indelningar; välj inte en term som bara passar Sverige. |
| link button | länkningsknapp | Hue-brygga: knapp som startar länkning till Home Assistant. |
| Midnight mode | midnattsläge | Islamic Prayer Times: läget bestämmer hur nattens gräns beräknas. |
| Isha calendar end | sluttid för Isha i kalendern | Inställningen anger sluttiden för Isha som används i kalendern och aktuell böns sensorer. |
| Islamic prayer names | Asr, Dhuhr, Fajr, Isha, Maghrib | Bönetiderna visas med etablerade translittererade namn; de lämnas oförändrade. |

| Queue item | köobjekt | Music Assistant: en post i en aktiv spellista; generisk term som inte begränsar objektet till musikspår. |
| Control lock | reglagelås | Intesis Modbus-diagnostik för låsta reglage på klimatanläggningen. |
| All-in price | totalpris | EnergyZero-gaspris inklusive samtliga kostnadskomponenter. |
| Backup working mode | reservdrift | BLUETTI: driftläge för reservkraftsfunktionen, inte en säkerhetskopia av data. |
| Backup Gateway 1 | Backup Gateway 1 | Teslas officiella produktnamn bevaras i lösenordsinstruktionen. |
| On/off offset | förskjutning för påslag / avstängning | Time of Day: förskjutning från vald solposition för respektive till- eller frånslag. |
| Open window timeout | tidsgräns för öppet fönster | Intesis Modbus: konfigurerbart antal minuter innan fönsterdetektering löper ut. |
| Applied setpoint | tillämpat börvärde | Intesis Modbus-sensorn visar det börvärde som faktiskt tillämpats. |
| AirFry chips / CHIPS_AIRFRY | pommes frites | Electrolux: Home Assistant-källan mappar CHIPS_AIRFRY till chips; svensk AirFry-manual bekräftar pommes frites. Den engelska UI-strängen Hamburgers är en källavvikelse. |
| AirFry chips / CHIPS_AIRFRY | pommes frites | Electrolux: HA mappar CHIPS_AIRFRY till chips; svensk AirFry-manual anger pommes frites. Den engelska HA-källtexten Hamburgers är felaktig. |
| Holidays > Independence (LIFX) | Högtider > Självständighetsdagen | LIFX-temat står under högtidskategorin; avser självständighetsdagen. |
| Tampered (UniFi alarm hub) | sabotage upptäckt | UniFi Protects alarmhändelse om tamper-detektering; undvik den falska vännen ”manipulerad”. |
| Heating periods (BSBLAN schedule) | uppvärmningsperioder | Veckoschemat avser olika perioder för varmvattenuppvärmning; ordet återställdes i sju Lokalise-beskrivningar som hade tappat betydelsen. |
| Active energy (Solarman) | aktiv energi | Sensorernas `act_energy` är elektrisk aktiv energi mätt i kWh; `act` betyder inte faktisk. |
| Total volatile organic compounds (TVOC) | total halt av flyktiga organiska föreningar (TVOC) | ZHA:s tekniska förkortning TVOC står för total halt flyktiga organiska föreningar. |
| Chess960 | Chess960 | Etablerat egennamn på schackvarianten; behålls oförändrat i sensorbenämningar. |
| Bullet chess | bulletschack | Chess.com-mätarna avser partier i bulletvarianten; bulletschack är en tydlig svensk sammansättning. |
| Notification tag (HTML5 push) | aviseringens tagg | Identifierar en pushavisering; en ny avisering med samma tagg ersätter den befintliga. |
| Plane (Forecast.Solar) | solpanelsgrupp | Varje plan av solpaneler har egna riktningar och Wp-effekt; den aktuella UI-kontexten behandlar det som en grupp. |
| Declination (solar plane) | lutning | HA-formuläret anger 0° som vågrät och 90° som lodrät. |
| Watt peak (Wp) | toppeffekt (Wp) | Sammanlagd nominell toppeffekt för solcellsmoduler. |
| AES-128 encryption key | AES-128-krypteringsnyckel | OpenDisplay kräver exakt 32 hexadecimala tecken för AES-128-nyckeln. |
| Minor (NINA severity) | lindrig | Allvarlighetsgrad för NINA-varning. |
| Attribution domains (Mastodon) | domäner för källangivelser | Domäner tillåtna att ange Mastodon-kontot som källa. |
| Old Glory (LIFX theme) | Old Glory | LIFX visar detta som ett namngivet tema. Betydelsen eller en svensk officiell benämning är inte verifierad; behåll originalnamnet. |
| Battery Safe (Victron) | BatterySafe-läge | Victrons svenska Quattro-II-manual använder BatterySafe-läge för laddningsfunktionen. Bevara funktionsnamnet; undvik den bokstavliga och missvisande formen ”Batteri säkert”. |
| Bulk (Victron charging state) | Bulkladdning | Victrons svenska dokumentation använder bulkladdning och bulkläge. Ersätter den svengelska blandformen ”Bulkfas”. |
| Deepest discharge (Victron battery monitor) | Djupaste urladdning | Victrons svenska batteriövervakningsmanual använder ”djupaste urladdning” för det historiska Ah-värdet. |

| Physical button press (HomeKit Controller) | trycktes ned | HomeKit Controller-händelsen gäller en fysisk knapp, inte ett musklick. Behåll knappens subtype i översättningen. |
| Physical button double press (HomeKit Controller) | trycktes ned två gånger | Avser två fysiska knapptryckningar och följer samma formulering som andra HA-knapphändelser. |
| Physical button long press (HomeKit Controller) | trycktes ned och hölls intryckt | Avser en knapp som hålls fysiskt nedtryckt. |

| Discovery topic prefix (Tasmota) | upptäcktsämnesprefix | Home Assistant/Tasmota använder MQTT-ämnen för discovery; tidigare granskning har sparat samma term i fältetikett och valideringsfel. |

| DNS record (Cloudflare) | DNS-post | Cloudflare-integrationen listar DNS A-poster som kan uppdateras; den kortare ”Poster” döljer typen av post. |
| Relayer (Home Assistant Cloud) | reläserver | Systemhälsan visar om instansen är ansluten till Home Assistant Clouds reläserver. |

| Single clicked (Shelly physical button) | trycktes ned en gång | Fysisk Shelly-knapphändelse, inte musklick. |
| Double clicked (Shelly physical button) | trycktes ned två gånger | Beskriver två fysiska knapptryckningar; använd inte musverb. |
| Long clicked (Shelly physical button) | trycktes ned och hölls intryckt | Beskriver att en fysisk knapp hålls nedtryckt. |

| Triple clicked (Shelly physical button) | trycktes ned tre gånger | Fysisk Shelly-knapphändelse; samma knapptryckningsterminologi som enkel- och dubbeltryck. |
| Cover (Somfy MyLink shade) | solskydd | MyLink-implementeringen exponerar Somfy-skärmar/solskydd via Home Assistants cover-plattform. |
| Pressed (Lutron physical button) | trycktes ned | Händelse för fysisk knapp på Lutron-fjärrkontroll. |
| Released (Lutron physical button) | släpptes upp | Händelse när den fysiska Lutron-knappen släpps. |

| MQTT topic | MQTT-ämne | MySensors: ämnen som MQTT-meddelanden publiceras till och prenumereras på. |
| Baud rate | baudhastighet | Etablerad svensk fackterm för seriell överförings inställning; baudfrekvens är missvisande. |

| Frost guard (Netatmo thermostat) | frostskydd | Termostatens frysskyddsläge; skilj från en fristående frostvakt. |

| Read Precision (OpenTherm Gateway) | avläsningsprecision | Inställningsetikett för precision när värden läses från gatewayen; håll parallell med inställningsprecision. |
| Set Precision (OpenTherm Gateway) | inställningsprecision | Inställningsetikett för precision när värden skrivs till gatewayen; skilj från avläsningsprecision. |
| Temporary Setpoint Override Mode | läge för tillfällig åsidosättning av börvärdet | OpenTherm Gateway-termostat; tillfällig åsidosättning av det inställda börvärdet. |
| Time type | typ av tid | Google Maps Travel Time; väljer vilken typ av angiven avgångs- eller ankomsttid som används. |
| BLID was truncated | BLID-värdet har kapats | Roomba-fel: värdet har trunkerats tekniskt, inte bara kortats redaktionellt. |
| ScreenLogic gateway | ScreenLogic-gateway | Skilj upptäckta gateways från manuell inmatning; svensk pluralform är gatewayer. |
| My Pages (Verisure) | My Pages | Verisures kontoportalnamn behålls på engelska som produktnamn. |
| invalid token data (OAuth2) | ogiltiga data för åtkomsttoken | Gemensamt OAuth2-fel; undvik den svårlästa sammansättningen tokendata. |
| Origin (Waze Travel Time) | startpunkt | Ruttens startläge; håll parallell med slutpunkt. |
| Destination (Waze Travel Time) | slutpunkt | Ruttens mål; parallell term till startpunkt. |
| vignette (road pricing) | vägmärke | Betalvägsmärke/-märke som krävs för färd på vissa vägar; undvik falska vännen vinjett. |
| Discovered device (setup result) | hittades | Naturlig statusform i konfigurationsflöden i stället för imperfektformen upptäckte. |
| Non-OK result (API response) | status som inte är OK | Bosch SHC API-fel: Non-OK avser API-svarets status, inte ett abstrakt resultat. |
| trivial setup code (HomeKit) | alltför enkel installationskod | Osäker kod som är lätt att gissa; ”trivial” blir missvisande på svenska. |
| Precision (integration/derivative sensor) | antal decimaler | Fältet styr hur många decimaler sensorvärdet avrundas till enligt Core-källans hjälpttext. |
| Riemann sum | Riemannsumma | Home Assistant-integrationssensorn uppskattar integralen av sensorvärdet med en Riemannsumma. |
| Derivative sensor | derivatasensor | Home Assistants derivatahjälpare beräknar förändringen i en källsensors värden. |
| Inverter size (Forecast.Solar) | växelriktarens effekt (watt) | Avser växelriktarens kapacitet i watt, inte dess fysiska mått. |
| Cover group (Home Assistant) | jalusigrupp | UI-etikett för en grupp av cover-entiteter; följer HA:s tidigare termval för cover-domänen. |
| Binary sensor group (Home Assistant) | binärsensorgrupp | UI-etikett för en grupp av binärsensorer; skrivs som svensk sammansättning. |
| Offline (WiZ bulb status) | frånkopplad | Beskriver att lampan inte kan nås; undviker anglicismen ”offline” i statusmeddelandet. |
| plugin (Home Assistant software) | insticksmodul | Översätt generiska programmoduler så här; behåll endast produktnamn, kod och identifierare som källan kräver. |
| select entity (Home Assistant domain) | select-entitet | Teknisk entitetstyp i Home Assistant; behåll domännamnet för att skilja den från en generell väljare. |
| RTSP transport protocol (Home Assistant camera) | RTSP-transportprotokoll | Teknisk etikett för kamerans strömanslutning; behåll protokollförkortningen RTSP. |
| State (Ukraine Alarm) | region | Ukraine Alarm använder `regionId` och `regionName` för Ukrainas administrativa regioner; de är inte delstater. |
| Community (Ukraine Alarm) | kommun | Avser en lokal territoriell gemenskap inom ett ukrainskt distrikt. |
| From Harbour (ferry route) | avgångshamn | Startpunkt för en färjerutt. |
| To Harbour (ferry route) | ankomsthamn | Slutpunkt för en färjerutt. |
| Application credentials (Home Assistant) | autentiseringsuppgifter för program | Home Assistants uppgifter för att ett program ska kunna autentisera sig mot en tjänst. |

| Power production phase Lx | producerad effekt i fas Lx | DSMR momentaneffekt; använd samma fras för L1, L2 och L3. |
| Power consumption phase Lx | förbrukad effekt i fas Lx | DSMR momentaneffekt; använd samma fras för L1, L2 och L3. |
| Voltage sag count | antal spänningsdippar i fas Lx | DSMR-räknare för kortvariga spänningssänkningar; Svenska kraftnät använder termen spänningsdipp. |
| Voltage swell count | antal spänningshöjningar i fas Lx | DSMR-räknare för kortvariga spänningshöjningar. |
| Room size (square meters) | rumsstorlek | Rituals Perfume Genie-inställning som väljer rumsytan i kvadratmeter. |
| Device override (Insteon) | åsidosättning för enheten | Menyåtgärd för att lägga till eller ta bort särskilda enhetsinställningar. |
| Light rain | lätt regn | Buienradar-väderprognos; undvik jämförande lättare när källan bara anger light. |
| Light snow | lätt snöfall | Buienradar-väderprognos; skriv lätt snöfall, inte lättare snöfall. |
| Weather code | väderkod | Svensk sammansättning för Buienradars prognoskod. |
| Rain amount (Buienradar) | regnmängd | Nederbördsgivare vars värde anges i millimeter; använd för daily, hourly, minimum och maximum amount. |
| Minimum/maximum rain (Buienradar) | minsta/största regnmängd | Prognosspann i millimeter; undvik substantivet ”regn” ensamt efter minsta/största. |
| Precipitation forecast average | genomsnittlig nederbördsintensitet | Buienradar anger enheten mm/h, alltså intensitet. |
| Precipitation forecast total | total nederbörd enligt prognosen | Total mängd enligt prognosen, mätt i millimeter. |
| spot cleaning (Roborock) | punktstädning | Status för riktad rengöring av en liten yta. |
| radio signal jamming (Yale alarm) | radiosignalstörning | Yale-sensor för störning som hindrar hubbens radiokommunikation. |
| Maximum (group sensor option) | maximum | Substantiv och parallellt alternativ till `Minimum`. |
| Statistical range (group sensor) | variationsbredd | Group-källkoden beräknar maximum minus minimum. |
| re-authenticate (YouTube) | autentisera på nytt | Idiomatisk verbfras i integrationsflödet. |
| phosphine / hydrogen phosphide (AirQ) | fosfin | Etablerat svenskt kemiskt namn för PH₃; ILO:s svenska kemikaliekort. |
| silane / silicon hydride (AirQ) | silan | Etablerat svenskt kemiskt namn för SiH₄; ILO:s svenska kemikalielista. |
| processing speed (duration metric) | bearbetningstid | Följ Home Assistant-fältets `avg_processing_time` och millisekundenhet. |
| radon 1-day average | radon, dygnsmedelvärde | Avser koncentrationens medelvärde under ett dygn. |
| radon level (good/fair/poor) | radonstatus | Enum för kvalitetsnivå, inte mätvärde för koncentration. |
| motion sense | rörelsedetektering | Används för funktion som detekterar rörelse, inte sensorkomponenten. |
| current hour price | pris för aktuell timme | EasyEnergy visar pris, med varierande energi-/volymenhet. |


| methanethiol | metantiol | Svensk kemisk term enligt Tullverkets nomenklatur. |
| Dim to Warm (BAF light) | varmare ljus vid dimring | Beskriver att ljuset blir varmare när det dimras. |
| Auto Comfort Heat Assist | värmeassistans i autokomfortläget | Tydliggör funktionen utan tung sammansättning. |

| deadbolt (dormakaba dKey) | hakregel | dormakaba benämner säkerhetsregelns låsdel hakregel. |
| Humidex | upplevd temperatur (humidex) | Environment Canada definierar värdet som upplevd temperatur utifrån lufttemperatur och relativ luftfuktighet. |
| firmware version | version av fast programvara | Etablerad svensk term i Home Assistant-minnet. |

| momentary switch mode (SwitchBot) | tryckläge | Läge för momentan tryckning av en knapp. |
| Pull/Retract (SwitchBot Bot mode) | läge för tryck och drag | SwitchBot-läge för att hantera vippbrytare genom att trycka och dra. |
| meal insert size (Litter-Robot) | portionsstorlek | Mängd foder per portion; källvärdet anges i cups. |
| cycle delay (Litter-Robot) | väntetid före rengöringscykeln | Fördröjning innan rengöringscykeln börjar. |

| battery discharging power | batteriets urladdningseffekt | Growatt power sensors; explicitly distinguish W/kW power from accumulated energy. |
| battery charging power | laddningseffekt för batteri | Growatt TLX sensor values measured in W. |
| battery power flow | batteriets effektflöde (negativt vid urladdning) | Growatt source explicitly marks discharge values negative. |
| load percentage | belastning i procent | Provisional Growatt label; the source has `loadPercent`, while Core classifies the sensor as battery. |

| iBeacon measured power | referenssignalstyrka vid 1 m | Reference RSSI used for iBeacon distance estimates. |
| image aspect ratio | bildförhållande | Reviewed in Kaleidescape screen-mask sensor context. |
| screen mask absolute position | dukmaskens absoluta position | Kaleidescape top/bottom mask position on the screen. |
| screen mask relative trim | relativ justering av dukmasken | Kaleidescape relative adjustment of top/bottom mask edge. |
| conservative image aspect ratio | försiktigt uppskattat bildförhållande | Kaleidescape’s conservative estimate used by screen masking. |
| video chroma sampling | färgundersampling för video | Kaleidescape video color sampling states. |
| watering schedule duration | bevattningstid enligt schema | Melnor Bluetooth watering timer duration setting. |
| watering interval | bevattningsintervall | Melnor schedule frequency in hours. |
| manual watering duration | manuell bevattningstid | Melnor manual watering time setting. |
| UV protection window | solskyddsperiod | OpenUV sensor indicates when sun protection is needed. |
| high/low tariff price | pris vid hög/låg tariff | P1 Monitor energy consumption/production tariff sensors. |

| current water flow | aktuellt flöde | Flume sensor is a live water volume flow rate, not a generic “current” state. |
| current month (month to date) | denna månad | Flume month-to-date consumption. |
| pull request | pull-begäran | GitHub sensor label; compound and plural forms are covered in hunspell-sv. |
| LOQED personal access tokens portal | portal för personliga åtkomsttoken | Localized instruction while preserving the link placeholder and exact external button label. |

| current water flow | aktuellt flöde | Flume sensor is a live water volume flow rate, not a generic “current” state. |
| current month (month to date) | denna månad | Flume month-to-date consumption. |
| pull request | pull-begäran | GitHub sensor label; compound and plural forms are covered in hunspell-sv. |
| LOQED personal access tokens portal | portal för personliga åtkomsttoken | Localized instruction while preserving the link placeholder and exact external button label. |

| current water flow | aktuellt flöde | Flume sensor is a live water volume flow rate, not a generic “current” state. |
| current month (month to date) | denna månad | Flume month-to-date consumption. |
| pull request | pull-begäran | GitHub sensor label; compound and plural forms are covered in hunspell-sv. |
| LOQED personal access tokens portal | portal för personliga åtkomsttoken | Localized instruction while preserving the link placeholder and exact external button label. |

| wind chill | vindkyla | RFXtrx `Chill` temperature field on wind sensors. |
| liability insurance (vehicle) | trafikförsäkring | RDW liability coverage flag for a registered vehicle. |
| APK expiration | besiktningens sista giltighetsdag | RDW Dutch vehicle inspection expiration date. |
| last ascription date | datum för senaste ägarregistrering | RDW date vehicle was last registered to an owner. |
| off-peak/peak electricity tariff | lågpristid/högpristid | Plugwise time-of-use meter segments. |
| point electricity consumption/production (W) | effektförbrukning/effektproduktion | Plugwise instantaneous power reading in watts. |
| flow meter clicks | pulser från flödesmätaren | RainMachine flow meter count is reported as pulses. |
| normalized PV output (kWh/kW) | specifik produktion | PVOutput normalized output measurement. |

| net electricity use, signed | nettoelförbrukning | Plugwise net use can be negative when electricity is exported. |
| instantaneous net electric power | momentan nettoeffekt | Plugwise P1 net point sensor uses watts and can be negative. |
| gas volume flow | gasflöde | Plugwise interval unit is m³/h. |
| Climate React temperature threshold | temperaturtröskel i Climate React | Sensibo feature name followed by high/low temperature threshold. |
| do not disturb until (timestamp) | stör ej till | Slack sensor state is an end time. |

| NAT hairpinning / NAT loopback | NAT-loopback | Tailscale API's networking capability for routing between LAN endpoints through their public mappings. |
| LiDAR sensor | LiDAR-sensor | Preserve the acronym's standard capitalization in Home Assistant entity labels. |
| Alice blue | Alice-blå | CSS color display label derived from proper name Alice; use a hyphen in Swedish compounds with proper names. |
| aqua (CSS color) | turkos | CSS aqua and cyan name the same color value (#00FFFF); the reviewed FOSS terminology corpus uses Turkos for Cyan. |
| bisque (CSS color) | ljus persika | The CSS label identifies a pale peach shade; avoid the Swedish food false friend “biskvi”. |
| blanched almond (CSS color) | ljus mandel | Natural Swedish descriptive label for the pale CSS shade. |
| burlywood (CSS color) | sandbrun | Natural Swedish descriptive label for the CSS color shade. |
| doorbell ding event | pling | Ring doorbell event; keep consistent across the current event entity and reviewed archived key. |


| cornflower blue | kornblå | Swedish FOSS reviewed color terminology. |
| crimson | karmosinröd | Swedish FOSS reviewed color terminology. |
| cyan / aqua (CSS colors) | turkos | The two CSS color names share the same RGB value; FOSS terminology uses Turkos for Cyan. |
| dark cyan | mörkcyan | Swedish FOSS reviewed color terminology. |
| khaki | kaki | Swedish FOSS reviewed spelling. |
| fuchsia | magenta | Fuchsia and magenta are equivalent CSS colors; Swedish FOSS terminology uses Magenta. |
| lavender blush | lavendelrodnad | Swedish FOSS terminology. |
| light cyan | ljusturkos | Localized compound consistent with the CSS cyan palette. |
| lime | limegrön | CSS lime is the bright green (#00FF00), not the fruit. |
| medium color names | mellan- | Swedish FOSS uses the Swedish prefix mellan- in CSS color labels. |
| papaya whip | papayavisp | Swedish FOSS color terminology. |
| rosy brown | rosenbrun | Swedish FOSS color terminology. |
| floral white | blomvit | Reviewed Inkscape palette. |
| misty rose | dimrosa | Swedish FOSS color terminology. |
| pale violet red | blek violettröd | Preserve the violet hue family in the Swedish compound. |
| powder blue | pulverblå | Swedish FOSS color terminology. |
