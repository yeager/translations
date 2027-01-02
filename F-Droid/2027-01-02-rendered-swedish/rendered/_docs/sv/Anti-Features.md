---
layout: page
title: Antifunktioner
---

När F-Droid granskar appar för godkännande utgår projektet i första hand
från användarens perspektiv. Vi börjar med [strikta
godkännandekriterier](../Inclusion_Policy) som bygger på principerna om fri
programvara och användarens kontroll. Vissa egenskaper hos en app behöver
inte hindra att den tas med, men många användare kanske ändå inte vill
acceptera dem. För sådana egenskaper har F-Droid en definierad uppsättning
antifunktioner. Appar kan då märkas med dessa så att användarna tydligt kan
välja om appen ändå är acceptabel.

Antifunktioner ordnas som ”flaggor” som paketerare kan använda för att märka
appar och varna för beteenden som kan vara oönskade ur användarens
perspektiv och som ofta gynnar utvecklaren eller en tredje part. Paket med
fri programvara finns inte isolerade. För att ett program ska vara
användbart behöver det vanligen samverka med annan programvara. Användare
som vill ha fri programvara vill därför också veta om en app är beroende av
eller främjar någon proprietär programvara. Ibland överlappar begreppen inom
antifunktioner med metoder som tredje parter använder mot användare. F-Droid
märker alltid antifunktioner ur användarens perspektiv. Exempelvis kan
[NSFW](#NSFW) uppfattas som liknande censorns blockeringslistor, men här
ligger fokus på användarens sammanhang och på att användaren behåller
kontrollen.

Du ser antifunktionerna i praktiken när du tittar på detaljerna för en app
som har en eller flera antifunktioner, oavsett om det sker i
F-Droid-klienten eller på webbplatsen. F-Droid-klienten har också
inställningar för att dölja appar med vissa antifunktioner. Appar som är
märkta med [`Tracking`](#Tracking) visas till exempel inte som standard. Du
kan välja att visa sådana appar i avsnittet ”Antifunktioner” i
inställningarna.


## Lista över antifunktioner

F-Droid använder för närvarande följande lista över antifunktioner för att
märka appar som vi distribuerar:

* [Annonser](#Ads) – annonsering
* [Inaktiverad algoritm](#DisabledAlgorithm) – signerad med en osäker
  algoritm
* [Känd sårbarhet](#KnownVuln) – känd säkerhetssårbarhet
* [Icke-fria tillägg](#NonFreeAdd) – främjar andra ofria appar eller
  insticksmoduler
* [Icke-fria resurser](#NonFreeAssets) – ofria medier i annat än kod, till
  exempel bilder, ljud, musik, 3D-modeller eller video
* [Icke-fria beroenden](#NonFreeDep) – behöver en ofri app för att fungera,
  till exempel Spotify eller WhatsApp
* [Icke-fria nätverkstjänster](#NonFreeNet) – främjar eller är helt beroende
  av en ofri nätverkstjänst
* [Källkod saknas sedan](#NoSourceSince) – källkoden är inte längre
  tillgänglig, vilket omöjliggör nya utgåvor
* [Bundna nätverkstjänster](#TetheredNet) – är helt beroende av en viss
  instans av en nätverkstjänst
* [Spårning](#Tracking) – spårar eller rapporterar din aktivitet någonstans,
  även om spårningen kan stängas av

Här finns en fullständig [lista över alla appar i F-Droid med
antifunktioner](https://monitor.f-droid.org/anti-features).

### Annonser<a name="Ads" />

Den här antifunktionen används för appar som innehåller annonser.

Observera att de flesta appar som innehåller annonser inte är fri
programvara, eftersom de använder proprietär programvara, till exempel
AdMob, för annonseringen. Sådana appar finns inte alls i förrådet. Den här
antifunktionen används därför bara för appar som innehåller annonser utan
att använda ofri programvara för det.

Här finns listan över [appar med
annonser](https://monitor.f-droid.org/anti-feature/Ads).

### Inaktiverad algoritm<a name="DisabledAlgorithm" />

Den här antifunktionen används för appar som har signerats med en
signaturalgoritm som anses föråldrad eller osäker.

Här finns listan över [appar signerade med inaktiverade
algoritmer](https://monitor.f-droid.org/anti-feature/DisabledAlgorithm).

### Känd sårbarhet<a name="KnownVuln" />

Den här antifunktionen används för appar med en känd säkerhetssårbarhet som
hittats av någon av skannrarna i _fdroidserver_.

Här finns listan över [appar med kända
sårbarheter](https://monitor.f-droid.org/anti-feature/KnownVuln).

### Icke-fria tillägg<a name="NonFreeAdd" />

Den här antifunktionen används för appar som själva är fri programvara men
främjar andra ofria appar eller insticksmoduler.

Här finns listan över [appar med icke-fria
tillägg](https://monitor.f-droid.org/anti-feature/NonFreeAdd).

### Icke-fria resurser<a name="NonFreeAssets" />

Den här antifunktionen används för appar som innehåller och använder ofria
resurser. Vanligast är att appar använder konstnärligt material, exempelvis
bilder, ljud och musik, med en licens som begränsar kommersiell användning
eller bearbetning. Det gäller till exempel Creative Commons-licenser med
begränsningen ”Non-Commercial” (NC) eller ”No Derivatives” (ND).

Här finns listan över [appar med icke-fria
resurser](https://monitor.f-droid.org/anti-feature/NonFreeAssets).

### Icke-fria beroenden<a name="NonFreeDep" />

Den här antifunktionen används för appar som behöver sådant som inte är fri
programvara för att kunna köras.

Det betyder inte att proprietär programvara ingår i appen. Den kan till
exempel vara beroende av annan programvara som redan är installerad på din
enhet. Ett vanligt exempel är en app som inte fungerar eller inte är till
någon nytta om Google Maps saknas.

Här finns listan över [appar med icke-fria
beroenden](https://monitor.f-droid.org/anti-feature/NonFreeDep).

### Icke-fria nätverkstjänster<a name="NonFreeNet" />

Den här antifunktionen används för appar som främjar eller är helt beroende
av en proprietär nätverkstjänst.

Här finns listan över [appar med icke-fria
nätverkstjänster](https://monitor.f-droid.org/anti-feature/NonFreeNet).

### Källkod saknas sedan<a name="NoSourceSince" />

Källkoden från ursprungsprojektet för den här appen är inte längre
tillgänglig. Antingen har appen blivit proprietär, källkodsförrådet lagts
ned eller flyttats till en plats som vi för närvarande inte känner till. Det
innebär att inga fler uppdateringar kommer om inte källkoden dyker upp igen.

Här finns listan över [appar vars källkod
saknas](https://monitor.f-droid.org/anti-feature/NoSourceSince).

### Bundna nätverkstjänster<a name="TetheredNet" />

Den här antifunktionen används för appar som är helt beroende av en tjänst
som är omöjlig eller svår att ersätta. Ett byte kräver ändringar i appen
eller tjänsten. Antifunktionen används inte om det finns en enkel
inställning som låter dig rikta appen till en körande instans av en
alternativ, offentligt tillgänglig serverlösning som kan drivas i egen regi.

Här finns listan över [appar med bundna
nätverkstjänster](https://monitor.f-droid.org/anti-feature/TetheredNet).

### Spårning<a name="Tracking" />

Den här antifunktionen används för appar som spårar dig eller rapporterar
din aktivitet någonstans, antingen utan ditt tillstånd eller som
standard. Det senare innebär att du aktivt måste leta upp ett alternativ för
att stänga av det.

Exempel på när den här antifunktionen kan användas:

* Skicka kraschrapporter utan din vetskap eller ditt tillstånd
* Kontrollera om det finns uppdateringar utan din vetskap eller ditt
  tillstånd

Antifunktionen skulle exempelvis inte användas för något av ovanstående om
funktionen kräver ett aktivt val, det vill säga att du får frågan först och
funktionen är avstängd som standard. Aktivering bör då också kräva
informerat samtycke och en integritetspolicy i likhet med den som krävs
enligt GDPR. Insamling av personuppgifter (PII) bör undvikas så långt som
möjligt.

Observera att spårning i appar ofta genomförs med proprietär programvara,
till exempel Google Analytics eller Flurry. Appar som innehåller dessa
proprietära bibliotek finns **inte** i F-Droid-förrådet.

Här finns listan över [appar med
spårning](https://monitor.f-droid.org/anti-feature/Tracking).

## Rapportera antifunktioner

Våra paketansvariga arbetar hårt för att hitta alla antifunktioner och
uppmärksamma dig på dem, men vissa kan förbli oupptäckta eller tillkomma vid
en appuppdatering. Om du upptäcker att en app innehåller en antifunktion som
F-Droid inte känner till, rapportera den gärna. Du kan skicka den via e-post
till [team@f-droid.org](mailto:team@f-droid.org) eller öppna ett ärende här:
[gitlab.com/fdroid/fdroiddata/issues](https://gitlab.com/fdroid/fdroiddata/issues).



## Bakgrunden till F-Droids definition av antifunktioner

Free Software Foundation (FSF) har en liknande idé, som också kallas
”Anti-Features”. [”Antifunktioner säljs till kunder som funktioner men är
grundläggande eller oundvikliga aspekter av system som bara kan tas bort
eller undanhållas genom tekniska
insatser”](https://www.fsf.org/blogs/community/antifeatures). Ett annat sätt
att se på antifunktioner är att de är [”funktionalitet som en
teknikutvecklare tar betalt av användare för att
utelämna”](https://www.fsf.org/bulletin/2007/fall/antifeatures/). F-Droids
definition inspirerades ursprungligen av FSF:s, men vår definition har med
åren utvecklats till något annat.
