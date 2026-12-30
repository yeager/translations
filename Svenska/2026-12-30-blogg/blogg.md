# Några dagar med svensk fri programvara

Under dagarna kring jul har vi arbetat med svenska översättningar i flera projekt. Arbetet har omfattat allt från apparnas gränssnitt till hjälptexter, paketbeskrivningar och dokumentation. Vi har både kompletterat saknade texter och gått tillbaka till befintliga översättningar för att kontrollera betydelsen.

## Från granskning till insändning

I F-Droids Android-klient sparades elva korrigeringar i Weblate. Ytterligare fyra ändringar skickades som förslag eftersom posterna redan var godkända. För F-Droid Server verifierades två rättningar och för F-Droid Data sex.

I EasyEffects verifierades sammanlagt åtta ändringar. Bland annat fick två filtertyper svenska benämningar från terminologibanken och en hjälptext förklarar nu när en fördröjning används. För PyPA Warehouse översattes sju hjälptexter och i Python Packaging User Guide rättades två poster om begreppet *working set*.

I Shadow var rättningarna av UID- och GID-platshållarna sammanslagna vid kontrollen. En uppföljande [PR](https://github.com/shadow-maint/shadow/pull/1873) med två språkförbättringar var fortfarande öppen.

## Stora kataloger kräver flera slags kontroll

En inventering av Cactis 32 svenska kataloger omfattade 23 086 aktiva poster. I ögonblicksbilden saknade 462 måltext och 194 var markerade för kontroll. Inventeringen visar arbetsmängden och innebär inte att allt redan är rättat.

För F-Droids webbplats arbetade vi lokalt med 2 039 dokumentationsposter och 4 890 inläggsposter. Weblate nekade skapande av svenska språkfiler. Utkasten finns därför arkiverade för fortsatt arbete. Även Repomakers 289 komponentposter finns i ett lokalt granskningsunderlag.

## Verktyg och språklig bedömning

Vi använder l10n-lint, svlang, Hunspell för svenska, terminologibanken och svenska översättningsminnen. Formatkontroller hjälper oss att upptäcka skadade platshållare och andra tekniska problem. Källkoden och sammanhanget behövs fortfarande för att avgöra om en text faktiskt säger rätt sak.

Granskningar och resultat finns i [yeager/translations](https://github.com/yeager/translations). Där framgår också vilka ändringar som har återlästs från Weblate, vilka som är förslag och vilka som ännu bara finns lokalt. Den manuella granskningen har varit riktad och omfattar ännu inte varje rad i de stora katalogerna.
