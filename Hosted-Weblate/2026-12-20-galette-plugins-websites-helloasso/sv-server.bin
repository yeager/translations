---
title: Galette HelloAsso
description: Insticksmodul för betalning av medlemsavgifter och donationer med HelloAsso
---

> **Obs** — HelloAsso vänder sig främst till **franska** föreningar och ideella
> organisationer.

Insticksmodulen ger

* ett betalningsformulär,
* en betalningshistorik,
* automatisk registrering av bidrag i Galette när betalningar har bekräftats.

![Betalningsformulär som visas för användare som *inte är
inloggade*](images/form-public.jpg)

> **Obs** — Din Galette-instans måste vara offentligt tillgänglig med ett
> giltigt SSL-certifikat.

## Installation

Hämta först insticksmodulen:

* [Hämta senaste
  HelloAsso-insticksmodulen!](https://github.com/galette-plugins/plugin-helloasso/releases/latest)
* [Hämta nattbygget av
  HelloAsso-insticksmodulen!](https://galette.eu/download/plugins/galette-plugin-helloasso-dev.tar.bz2)

Packa upp det hämtade arkivet i Galettes katalog `plugins`. Under Linux kan du
till exempel ersätta *{url}* och *{version}* med motsvarande värden:

```
$ cd /var/www/html/galette/plugins
$ wget {url}
$ tar xjvf galette-plugin-helloasso-{version}.tar.bz2
```

## Initiera databasen

Insticksmodulen behöver flera tabeller i databasen för att fungera. Se [Galettes
gränssnitt för
insticksmoduler](https://doc.galette.eu/en/master/plugins/index.html#plugins-managment).

Klart, *HelloAsso*-insticksmodulen är installerad. :)

## Använda insticksmodulen

När insticksmodulen installerats läggs gruppen *Helloasso* till i Galettes meny
när en användare är inloggad. Administratörer och personal kan då ange
inställningarna och visa betalningshistoriken.

![Insticksmodulens meny](images/menu.jpg)

Betalningsformuläret finns bland Galettes offentliga sidor.

Bara *inloggade* användare kan betala bidrag *som förlänger medlemskapet*
(medlemsavgifter).

![Betalningsformulär som visas för inloggade användare](images/form.jpg)

Besökare som *inte är inloggade* kan bara betala bidrag *utan
medlemsförlängning* (donationer). Då skapas inget bidrag automatiskt i Galette.
Betalningen visas bara i insticksmodulens betalningshistorik med värdet ”Ingen”
i kolumnen ”Medlem”.

![Betalningshistorik](images/history.jpg)

## Inställningar

![Inställningar](images/settings.jpg)

### Konfiguration

* **Återanrops-URL som ska anges i HelloAsso**: ange denna URL i fältet *"Mon
  URL de callback"* i avsnittet ”Intégrations et API” på föreningens
  HelloAsso-konto.
* **Aktivera testläge**: skapa först ett testkonto på
  [helloasso-sandbox.com](https://www.helloasso-sandbox.com). Sedan kan du
  kontrollera hur insticksmodulen fungerar utan att göra riktiga nätbetalningar.

  > **Varning** — Använd aldrig riktiga kreditkortsnummer i detta läge, bara
  > testkort. Se listan i [Stripes
  > dokumentation](https://docs.stripe.com/testing#cards) eller [Worldlines
  > dokumentation](https://docs.sips.worldline-solutions.com/fr/cartes-de-test.html).

* **Din organizationSlug**: du hittar den i webbläsarens adressfält när du är
  inloggad på föreningens HelloAsso-konto. Det är den första delen av kontots
  URL-sökväg. I URL:en `https://admin.helloasso.com/{organizationSlug}/accueil`
  är det till exempel *{organizationSlug}*.
* **Ditt clientId**: du hittar det i fältet *"Mon clientID"* i avsnittet
  ”Intégrations et API” på föreningens HelloAsso-konto.
* **Ditt clientSecret**: du hittar det i fältet *"Mon clientSecret"* i avsnittet
  ”Intégrations et API” på föreningens HelloAsso-konto.

![Avsnittet ”Intégrations et API” på
HelloAsso-kontot](images/helloasso-account.jpg)

* **Godta SEPA-överföringar**: som standard erbjuds bara kreditkortsbetalningar
  i HelloAssos formulär. Aktivera alternativet om du också vill erbjuda
  SEPA-överföringar.
* **Bidragstyper**: i tabellen kan du inaktivera de [bidragstyper som
  konfigurerats i
  Galette](https://doc.galette.eu/en/master/usermanual/contributions.html#contributions-types)
  och som du inte vill erbjuda som betalningsorsak i formuläret.

  *Bidragstyper med beloppet noll eller utan angivet belopp erbjuds inte som
  betalningsorsak i formuläret, även om de inte är markerade som inaktiva i
  tabellen.*

  > **Obs** — En beskrivning som visas under varje betalningsorsak kan anges i
  > [Galettes konfiguration av
  > bidragstyper](https://doc.galette.eu/en/master/usermanual/contributions.html#contributions-types).

> **Obs** — Du kan bestämma vilka som får använda betalningsformuläret i
> Galettes inställningar. Välj önskat alternativ i [inställningarna för
> offentliga sidors
> synlighet](https://doc.galette.eu/en/master/usermanual/preferences.html#parameters).

### Anslutningsstatus

Skärmen visar om insticksmodulen är korrekt konfigurerad och ansluten till
HelloAsso.

![HelloAssos anslutningsstatus](images/status.jpg)
