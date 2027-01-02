---
author: eighthave
layout: post
title: 'εxodus ETIP – den auktoritativa databasen för att spåra spårare'
---

Det finns en ny berättelse att lägga till listan över hemskheter inom
[övervakningskapitalismen](https://en.wikipedia.org/wiki/Surveillance_capitalism):
USA:s militär [köper spårnings- och
platsdata](https://www.vice.com/en/article/jgqm5x/us-military-location-data-xmode-locate-x)
från företag som spårar många miljoner människor. Användarna måste ha
verkliga möjligheter att lämna de stora teknikbolagens tjänster, [där
spårning
dominerar](https://www.theguardian.com/technology/2017/nov/28/android-apps-third-party-tracker-google-privacy-security-yale-university).
Vi granskar alla appar som skickas till
[_fdroiddata_](https://gitlab.com/fdroid/fdroiddata/merge_requests) för att
hitta spårning och andra ”[antiegenskaper]({{ site.baseurl
}}/docs/Anti-Features/)”. F-Droid är inbyggt i mobilplattformar som
[CalyxOS](https://calyxos.org/), vilka är fria från proprietär programvara
från de stora teknikbolagen. Eftersom vi bara distribuerar fri programvara
har vi hela källkoden att granska. Det gör det mycket lättare att hitta
spårning, även när den oavsiktligt slinker igenom utan apputvecklarens
vetskap, till exempel när ett fritt bibliotek drar in andra beroenden.

Just nu är det effektivaste sättet att automatiskt hitta spårare att söka
efter välkända strängar i det extraherade innehållet i APK-filen. Domännamn
är ett exempel. Om en app skickar data till `google-analytics.com` eller
`facebook.com` är det tydligt att den ägnar sig åt någon form av
spårning. Listorna över välkända strängar måste skapas och hanteras av
människor och sedan samlas in och granskas. [Exodus
Privacy](https://exodus-privacy.eu.org/) skapade sin [Exodus Tracker
Investigation Platform (ETIP)](https://etip.exodus-privacy.eu.org/) för just
detta ändamål. F-Droid, [Yale Privacy
Lab](https://github.com/YalePrivacyLab/tracker-profiles),
[_jawz101_](https://github.com/jawz101/potentialTrackers), Guardian Project
och andra har samordnat sina insatser kring εxodus ETIP som auktoritativ
databas för dessa strängar.


## Söka på den öppna webben efter nyckeluppgifter

Eftersom spårningen främst utförs av företag som försöker skaffa kunder
annonserar och dokumenterar de sina tjänster på webben. Vi lade en del tid
på att söka efter den informationen för att se vad vi kunde hitta. Vi sökte
främst med hjälp av två slags uppgifter, de API-nyckelidentifierare som vi
[extraherade](https://gitlab.com/trackingthetrackers/extracted-features/-/blob/master/axml-meta-data-run)
och ”tio i topp”-listor över företag som tillhandahåller spårning och
närliggande tjänster. Utifrån detta lade vi till över 50 nya tjänsteprofiler
i εxodus ETIP-databasen. Vi lade också till över 100 uppgifter i befintliga
poster, som SDK-identifierarsträngar, länkar till dokumentation och
integritetspolicyer samt information om företagens spårningsmetoder.

Från den undersökningen sparade vi några väl valda löften från utvalda
spårningsföretag

* "Glassbox erbjuder lösningar för analys av kundupplevelsen som inte bara
  berättar vad en kund gör. De visar också varför."
* "Rikta in dig på trafik från alla källor, inklusive de 50 % från den dolda
  webben där tredjepartskakor blockeras, för att öka det tillgängliga
  annonsutrymmet för målgruppsstyrning."
* "Samla in kund- och produktdata i realtid, varifrån som helst"
* "PlaytestCloud kommer att fånga hela spelupplevelsen och gör dig till en
  åskådare med superkrafter."
* "Vi spelar hela tiden in spelarnas skärmar, deras tryckningar och vad de
  har att säga."
* "Vi sammanställer geografiska referensdatamängder i global skala"
* "Gå från segmentering och analys över natten till realtid. Vår DMP
  fungerar under sessionen och ger perfekta matchningsgrader även för
  tillfällig trafik."


## Kartlägg spårare med hjälp av allmänheten

Att spåra spårarna är ett slags arbete som passar mycket bra för
crowdsourcing. Spårningsföretag försvinner och byter namn hela tiden för att
undvika alltför noggrann granskning. Men de måste fortfarande nå ut till
utvecklare för att hitta kunder. Det betyder att vi kan hitta dem. Var med
och leta! Även personer utan tekniska kunskaper kan bidra. När du till
exempel läser nyheter om ett spårningsföretag kan du
[söka](https://etip.exodus-privacy.eu.org/trackers/all) efter det i ETIP. Om
det saknas kan du [skapa ett
ärende](https://github.com/Exodus-Privacy/etip/issues) och be att det läggs
till. Android-utvecklare med lite tid över kan lägga till kodsignaturer,
domännamn och andra viktiga tekniska detaljer i ETIP. De kan också [skriva
enkla
skript](https://gitlab.com/trackingthetrackers/scripts/-/blob/master/find-ga_trackingId.py)
med nya idéer för att upptäcka spårning.

Det finns flera forum där du kan be om hjälp att komma igång. Vi hoppas att
du hör av dig snart!

* [Bidra till Exodus
  Privacy](https://exodus-privacy.eu.org/en/page/contribute/)
* [F-Droids forum](https://forum.f-droid.org)
* [F-Droids chattrum](https://f-droid.org/about/#contact)
* [Guardian Projects kanaler](https://guardianproject.info/contact/)

(_Det här arbetet stöddes av NLnets fond [NGI Zero
PET](https://nlnet.nl/thema/NGIZeroPET.html)._)
