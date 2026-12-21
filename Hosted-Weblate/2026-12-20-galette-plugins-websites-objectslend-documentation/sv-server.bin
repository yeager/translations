---
title: Dokumentation
description: Utlåning och uthyrning av föremål
---

Med insticksmodulen kan medlemmar låna, reservera och lämna tillbaka föreningens
föremål, och personalen kan hantera dem:

* en katalog med bilder som kan filtreras efter kategori och tillgänglighet,
* en sida per föremål med detaljer, tillgänglighetskalender och historik,
* lån under några dagar eller reservation för senare, med valfritt pris och
  deposition,
* förfrågningar som personalen godkänner eller avslår om ni vill godkänna lånen,
* e-post till låntagare med påminnelser om återlämning och försenade lån,
* försenade lån, statistik och CSV-exporter för personalen,
* utskrivbara föremålskort med en QR-kod till föremålets sida.

> **Obs** — Sidan beskriver ObjectsLend 3.0 för Galette 1.4.
> 
> Uppgraderar du från en äldre version? Läs [Uppgradering till
> 3.0](#upgrading-to-30) först.

## Installation

Hämta först insticksmodulen:

* [Hämta senaste
  ObjectsLend-insticksmodulen!](https://github.com/galette-plugins/plugin-objectslend/releases/latest)
* [Hämta nattbygget av
  ObjectsLend-insticksmodulen!](https://galette.eu/download/plugins/galette-plugin-objectslend-dev.tar.bz2)

Packa upp det hämtade arkivet i Galettes katalog `plugins`. Under Linux kan du
till exempel ersätta `{url}` och `{version}` med rätt värden:

```bash
$ cd /var/www/html/galette/plugins
$ wget {url}
$ tar xjvf galette-plugin-objectslend-{version}.tar.bz2
```

## Initiera databasen

Insticksmodulen behöver flera tabeller i databasen för att fungera. Se [Galettes
gränssnitt för
insticksmoduler](https://doc.galette.eu/en/master/plugins/index.html#plugins-managment).

Klart, ObjectsLend-insticksmodulen är installerad :)

## Komma igång

När insticksmodulen installerats läggs gruppen `Objects lend` till i Galettes
meny. Inställningarna finns under `Plugin settings` i menyn `Configuration`.

1. Ange [inställningarna](#preferences): vilka som får låna och hur.
2. Skapa kategorierna via `Object categories` i insticksmodulens inställningar.
3. Lägg till föremålen via `Objects list`.

För att bekanta dig med insticksmodulen kan du också läsa in exempeldata. Så
länge det inte finns några föremål lägger en knapp längst ned i inställningarna
till kategorier, förvaringsplatser och föremål samt lån till befintliga
medlemmar.

> **Varning**
> 
> Läs inte in exempeldata i en instans du använder på riktigt. Lånen skulle
> visas i medlemmarnas historik.

## Föremål

### Kategorier

Föremål delas in i kategorier. En kategori kan ha en bild och ett antal
**lånedagar** som används för att föreslå återlämningsdatum. Utan det föreslås
två dagar.

![Formuläret för en kategori](images/3.0/category_edit.png)

### Lägg till ett föremål

Bara namnet är obligatoriskt. Tomma fält visas inte i listor och på sidor.

![Formuläret för ett föremål](images/3.0/object_edit.png)

* **Pris** är föremålets värde. Medlemmarna ser det inte.
* **Lånepris** är vad låntagaren betalar, antingen en gång eller, med **Pris per
  hyresdag**, för varje dag. Både första och sista dagen räknas. Från den 16:e
  till den 18:e betalas tre dagar.
* **Deposition** visas före lånet och personalen påminns om att lämna tillbaka
  den när föremålet återlämnas. Den registreras aldrig som bidrag.
* **Mått** är fritext. Ange även enheten.
* **Förvaringsplats** anger var föremålet finns. Platser skapas via
  `Storage locations` i insticksmodulens meny och behövs bara om föremål
  förvaras på flera ställen.
* **Under underhåll**: föremålet kan för närvarande inte lånas ut (reparation,
  rengöring, saknad del ...), men kan reserveras för senare.
* **Aktiv**: avmarkera när föremålet tas ur bruk (sålt, bortgivet, förstört
  ...). Det kan inte längre lånas men historiken behålls.

Utöver huvudbilden kan ett föremål ha upp till 8 andra bilder som visas på dess
sida.

Beloppen använder valutan i Galettes inställningar.

### Föremålslista

Medlemmarna ser en kortkatalog med en knapp för att låna, reservera eller lämna
tillbaka varje föremål.

![Katalogen som en medlem ser den](images/3.0/catalogue.png)

Personalen ser en tabell med fler detaljer. Alla kan växla mellan vyerna med
knapparna ovanför listan.

![Tabellen som personalen ser den](images/3.0/list.png)

### Föremålets sida

Klicka på ett föremåls namn för att öppna sidan med egenskaper, bilder och en
kalender över upptagna dagar. Personalen ser också historik och siffror för de
senaste tolv månaderna.

![Ett föremåls sida som personalen ser den](images/3.0/object.png)

### Föremålskort

Ett PDF-kort för föremålet kan skrivas ut från tabellen eller föremålets sida.
QR-koden leder till föremålets sida. Fäst kortet på föremålet och skanna det för
att låna eller lämna tillbaka föremålet.

![Ett utskrivet kort med QR-kod](images/3.0/card.png)

## Låna

### Låna eller reservera

Välj första dagen och återlämningsdagen genom att skriva dem eller använda
kalendern. Upptagna dagar kan inte väljas. Beloppet uppdateras när du ändrar
datumen.

![Låna ett föremål](images/3.0/borrow.png)

* Om första dagen är i dag lånas föremålet ut direkt.
* Om den ligger senare blir föremålet **reserverat**. Det går även när föremålet
  är utlånat eller under underhåll.

En reservation hämtas ut från och med första dagen med knappen **Låna nu**. Då
betalas den också. En reservation som ingen hämtar ut blockerar inte längre
föremålet efter sista dagen.

Personalen väljer medlemmen som får låna föremålet och kan ändra beloppet.

### Mina lån

Medlemmarna hittar sina utlånade föremål, reservationer och återlämnade föremål
på en enda sida från kontrollpanelen eller insticksmodulens meny. Där kan de
lämna tillbaka ett föremål och avboka en reservation.

![En medlems lån](images/3.0/borrowings.png)

Personalen kan öppna samma sida för valfri medlem med **Lånade föremål** på
medlemskortet.

### Förfrågningar

Om personalen måste godkänna lån skickar medlemmarna en förfrågan i stället för
att låna direkt. Dagarna de frågar efter hålls reserverade tills personalen
svarar via `Requests to accept` i insticksmodulens meny:

![Förfrågningar som väntar på svar](images/3.0/requests.png)

* en godkänd förfrågan blir en reservation som medlemmen hämtar från och med
  första dagen,
* en avslagen förfrågan frigör dagarna. Eventuell motivering skickas till
  medlemmen.

### Försenade lån

Ett föremål är försenat från dagen efter planerad återlämning. Personalen ser
antalet försenade föremål i insticksmodulens meny tillsammans med listan. Från
föremålets sida kan de skicka en påminnelse till låntagaren om e-post är
aktiverat.

## E-post

Låntagare får e-post

* när de lånar eller reserverar ett föremål,
* när personalen godkänner eller avslår deras förfrågan,
* dagen före planerad återlämning,
* dagen efter om föremålet inte lämnats tillbaka och sedan en gång i veckan.

Texterna kan ändras via `Emails content` i menyn `Configuration`. E-post måste
vara aktiverat i Galette och medlemmarna behöver en e-postadress.

Återlämningspåminnelser och förseningsmeddelanden skickas av ett kommando som
körs **en gång om dagen** från Galettes katalog. Exempel med en cron-uppgift
varje dag kl. 8.00:

```
0 8 * * * cd /var/www/html/galette && php bin/console objectslend:reminders
```

> **Obs**
> 
> Eftersom e-postmeddelandena innehåller en länk till föremålet måste instansens
> adress anges i Galettes avancerade konfiguration. Annars avbryts kommandot med
> ett fel.

## Statistik och exporter

Namnposten `Lend statistics` visar lån över tid, de mest utlånade föremålen, dem
ingen lånat, försenade återlämningar samt föremålen och deras värde per
kategori.

![Statistiken](images/3.0/statistics.png)

* **Lån**: knappen på statistiksidan exporterar lånen för vald period som CSV.
* **Föremål**: markera dem i tabellen och välj sedan att exportera dem som CSV
  eller skriva ut listan.

## Inställningar

Inställningarna finns i menyn `Configuration` under `Plugin settings`, sedan
`Objects lend`.

![Insticksmodulens inställningar](images/3.0/preferences.png)

* **Medlemmar får låna**: när alternativet är avstängt lånar bara personalen ut
  föremål och tar emot dem.
* **Personalen godkänner förfrågningar**: medlemmarna frågar efter ett föremål
  och personalen godkänner eller avslår.
* **Skicka e-post till låntagare**: se [E-post](#emails).
* **Villkor**: medlemmarna måste godkänna dem vid varje lån. Lämna tomt om inget
  ska godkännas.
* **Skapa bidrag**: när ett prissatt föremål lånas registreras beloppet som ett
  bidrag från medlemmen med vald typ och text. Typen måste vara en donation,
  inte en medlemsavgift.
* **Maximal bildstorlek**: lämna 0 för att följa Galettes inställningar.

## Behörigheter

Insticksmodulen lägger till fyra behörigheter utöver Galettes:

| Behörighet                                                    | Tilldelas som standard |
| ------------------------------------------------------------- | ---------------------- |
| Skapa, redigera och skriva ut föremål                         | personal               |
| Låna ut föremål till medlemmar, ta emot dem och se historiken | personal               |
| Hantera föremålskategorier och förvaringsplatser              | personal               |
| Ta bort föremål, kategorier och förvaringsplatser             | administratörer        |

På den här sidan betyder ”personal” alla som har motsvarande behörighet.
Inställningarna är bara för administratörer.

## För utvecklare

Andra insticksmoduler kan reagera när ett föremål efterfrågas, reserveras, lånas
eller lämnas tillbaka. Se [händelserna i
README](https://github.com/galette-plugins/plugin-objectslend#events).

## Uppgradering till 3.0

Föremål, lån och bilder behålls, men vissa data konverteras och andra tas bort.

> **Varning**
> 
> **Säkerhetskopiera databasen före uppgraderingen**. Utan den kan du inte
> återgå till föregående version.

### Före uppgraderingen

* Uppgradera Galette till 1.4.
* Kontrollera att Galette kan skriva till bildkatalogen. Bilder som bara fanns i
  databasen skrivs dit under uppgraderingen. Om det misslyckas stannar de i
  databasen och du kan köra uppgraderingen igen.

### Statusarna har tagits bort

Statusarna blandade förvaringsplatser, lånetyper och reparationer. De
konverteras:

| Före                                                 | Efter                                                                     |
| ---------------------------------------------------- | ------------------------------------------------------------------------- |
| Flera statusar ”i lager” används                     | Förvaringsplatser. Varje föremål placeras där det senast fanns            |
| En enda status ”i lager” används                     | Ingenting: det finns ingen plats att välja                                |
| Föremål utlånat till en medlem                       | Fortfarande lånat av denna medlem                                         |
| Föremål ute utan medlem (reparation, försvunnet ...) | Föremål under underhåll                                                   |
| Lånetid för en status                                | Lånedagar för kategorin, om dess föremål alltid lånades med samma lånetid |
| Statusar som aldrig användes                         | Tas bort                                                                  |

### Det som tas bort

* Historikrader utan medlem. De registrerade lagerflyttar, inte lån.
* Visningsinställningar: listor och sidor visar fälten som är ifyllda.
* Miniatyrernas storlek, som nu är fast.
* Villkoren som skrevs i insticksmodulen. Medlemmarna har inget att godkänna
  förrän du skriver egna i inställningarna.

### Priser per dag

Tidigare debiterades ett dagspris bara en gång oavsett längd. Nu debiteras det
**för varje dag**. Kontrollera föremålens priser.

### Efter uppgraderingen

1. Kontrollera föremålen under underhåll. Gör dem tillgängliga igen eller
   inaktivera dem.
2. Kontrollera förvaringsplatserna och kategoriernas lånedagar.
3. Skriv egna villkor om det behövs.
4. Kontrollera vilka som har de nya [behörigheterna](#permissions).
5. E-post till låntagare är aktiverad. Kontrollera texterna och lägg till [det
   dagliga kommandot](#emails), eller inaktivera e-post i inställningarna.
