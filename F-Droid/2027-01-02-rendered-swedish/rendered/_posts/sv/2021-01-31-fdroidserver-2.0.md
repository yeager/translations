---
author: eighthave
layout: post
title: '<tt>fdroidserver</tt> 2.0'
---

_fdroidserver_ är den centrala samlingen verktyg för att bygga appar, skanna
dem efter problem eller [antiegenskaper]({{ site.baseurl
}}/docs/Anti-Features), samla de resulterande filerna i förråd och publicera
dem för omvärlden. I dag släpptes en stor uppdatering med ett stort antal
ändringar och förbättringar som länge varit på väg. Först och främst
utvecklar den här versionen vår tio år gamla samling verktyg och knep för
Android-appar till en verktygslåda med ett API, inklusive en kärna av
[funktioner med stabilt
gränssnitt](https://gitlab.com/fdroid/fdroidserver/blob/master/fdroidserver/__init__.py).
Det möjliggör många nya användningar, som [automatiserade förråd utan
grafiskt
gränssnitt](https://gitlab.com/guardianproject/wind-repo/-/blob/master/scripts/fdroid-update-ersatz.py)
eller
[_issuebot_](https://gitlab.com/fdroid/issuebot/-/blob/master/issuebot.py).
Det går nu också att utöka kommandoradsgränssnittet med de nya
[insticksmodulerna](https://gitlab.com/fdroid/fdroidserver/-/blob/master/examples/fdroid_fetchsrclibs.py).
Apparnas metadatafiler är nu enbart [YAML]({% post_url
2019-09-11-yaml-metadata %}), så de utgör ett eget API och kan enkelt läsas
och skrivas med valfritt standardbibliotek för YAML. Det föredragna formatet
för förrådets konfigurationsfil är nu också YAML (_config.yml_).

F-Droid är tio år gammalt, så den här versionen inriktades också på
modernisering. Programvara som utvecklas och används i tio år samlar
oundvikligen på sig kvarlevor och teknisk skuld. Vi tog tillfället i akt att
ta bort mycket som var trasigt, oanvänt eller saknade underhåll. Därför
finns det några bakåtinkompatibla ändringar som beskrivs i
ändringsloggen. Vi hoppas att allt detta gör det mycket lättare för nya
bidragsgivare att komma igång och bidra på ett värdefullt sätt, samtidigt
som det fungerar bättre för befintliga bidragsgivare.

Sist men inte minst är detta den första versionen av _fdroidserver_ som har
fullständigt stöd för
[lokalisering](https://hosted.weblate.org/projects/f-droid/fdroidserver/).
Version 2.0 levereras med tibetanska, tyska, engelska, spanska, franska,
ungerska, italienska, koreanska, norskt bokmål, polska, brasiliansk
portugisiska, europeisk portugisiska, ryska, albanska, turkiska, ukrainska,
förenklad kinesiska och traditionell kinesiska.


## Ändringslogg

Den här ändringsloggen tar upp särskilda höjdpunkter och detaljer. För en
fullständigare översikt, se [milstolpen
2.0](https://gitlab.com/fdroid/fdroidserver/-/milestones/10).

### Tillagt
* `fdroid update` lägger till donationslänkar utifrån uppströmsprojektets
  _FUNDING.yml_
  ([!754](https://gitlab.com/fdroid/fdroidserver/merge_requests/754))
* Stabilt, offentligt API för de mest användbara funktionerna
  ([!798](https://gitlab.com/fdroid/fdroidserver/merge_requests/798))
* Läs in med valfritt YAML-bibliotek och använd med API:et, utan att längre
  behöva en egen parser
  ([!826](https://gitlab.com/fdroid/fdroidserver/merge_requests/826))
  ([!838](https://gitlab.com/fdroid/fdroidserver/merge_requests/838))
* _config.yml_ ger ett säkert, enkelt och standardiserat
  konfigurationsformat
  ([!663](https://gitlab.com/fdroid/fdroidserver/merge_requests/663))
* Konfigurationsalternativ kan anges via miljövariabler med syntaxen
  `keystorepass: {env: keystorepass}`
  ([!669](https://gitlab.com/fdroid/fdroidserver/merge_requests/669))
* Lägg till SHA256 i filnamnet för förrådets grafik
  ([!669](https://gitlab.com/fdroid/fdroidserver/merge_requests/669))
* Stöd för srclibs-metadata i YAML-format
  ([!700](https://gitlab.com/fdroid/fdroidserver/merge_requests/700))
* Kontrollera srclibs- och appmetadatafiler med yamllint
  ([!721](https://gitlab.com/fdroid/fdroidserver/merge_requests/721))
* Lagt till ett insticksmodulssystem för att lägga till underkommandon till
  `fdroid`
  ([!709](https://gitlab.com/fdroid/fdroidserver/merge_requests/709))
* `fdroid update`, `fdroid publish` och `fdroid signindex` fungerar nu med
  SmartCard-HSM:er, särskilt NitroKey HSM
  ([!779](https://gitlab.com/fdroid/fdroidserver/merge_requests/779))
  ([!782](https://gitlab.com/fdroid/fdroidserver/merge_requests/782))
* `fdroid update` stöder Triple-T Gradle Play Publisher v2.x
  ([!683](https://gitlab.com/fdroid/fdroidserver/merge_requests/683))
* Översatt till bo de es fr hu it ko nb_NO pl pt pt_BR pt_PT ru sq tr uk
  zh_Hans zh_Hant

### Rättat
* Smidigare process för att signera APK-filer med `apksigner`
  ([!736](https://gitlab.com/fdroid/fdroidserver/merge_requests/736))
  ([!821](https://gitlab.com/fdroid/fdroidserver/merge_requests/821))
* `apksigner` används som standard i nya förråd
* Alla delar utom _build_ och _publish_ fungerar utan Android SDK
  ([!821](https://gitlab.com/fdroid/fdroidserver/merge_requests/821))
* Description: skickas nu oförändrat till klienterna, utan HTML-konvertering
  ([!828](https://gitlab.com/fdroid/fdroidserver/merge_requests/828))
* Många förbättringar av skanning efter proprietär kod och spårare
  ([!748](https://gitlab.com/fdroid/fdroidserver/merge_requests/748))
  ([!844](https://gitlab.com/fdroid/fdroidserver/merge_requests/844))
* `fdroid mirror` skapar nu fullständiga, fungerande lokala spegelförråd
* Åtgärda att byggloggar försvinner vid distribution
  ([!685](https://gitlab.com/fdroid/fdroidserver/merge_requests/685))
* Undvik krascher när systemets teckenkodning inte kan hämtas
  ([!671](https://gitlab.com/fdroid/fdroidserver/merge_requests/671))
* checkupdates: UpdateCheckIngore respekteras nu korrekt
  ([!659](https://gitlab.com/fdroid/fdroidserver/merge_requests/659),
  [!660](https://gitlab.com/fdroid/fdroidserver/merge_requests/660))
* Behåll YAML-metadata när omskrivningen misslyckas
  ([!658](https://gitlab.com/fdroid/fdroidserver/merge_requests/658))
* import: `template.yml` stöder nu att utelämna värden
  ([!657](https://gitlab.com/fdroid/fdroidserver/merge_requests/657))
* build: distribuera byggloggar med rsync
  ([!651](https://gitlab.com/fdroid/fdroidserver/merge_requests/651))
* `fdroid init` skapar PKCS12-nyckellager, stödet för Java-versioner före 8
  tas bort
  ([!801](https://gitlab.com/fdroid/fdroidserver/-/merge_requests/801))
* Tolka versionskoder som anges hexadecimalt
  ([!692](https://gitlab.com/fdroid/fdroidserver/-/merge_requests/692))
* Större omstrukturering av centrala delar av koden för att följa Pythons
  idiom bättre
  ([!756](https://gitlab.com/fdroid/fdroidserver/-/merge_requests/756))
* `fdroid init` fungerar nu när det installerats med pip

### Borttaget
* Tog bort allt stöd för metadata i _.txt_- och _.json_-format
  ([!772](https://gitlab.com/fdroid/fdroidserver/-/merge_requests/772))
* Tog bort stödet för Debian 8 _jessie_ och 9 _stretch_
* Tog bort stödet för Ubuntu-versioner äldre än bionic 18.04
* Tog bort `fdroid server update` och `fdroid server init`. Använd `fdroid
  deploy`
* `fdroid dscanner` togs bort.
  ([!711](https://gitlab.com/fdroid/fdroidserver/-/merge_requests/711))
* `make_current_version_link` är nu avaktiverat som standard
* Tog bort konfigurationsalternativet `force_build_tools`
  ([!797](https://gitlab.com/fdroid/fdroidserver/-/merge_requests/797))
* Tog bort konfigurationsalternativet `accepted_formats`. Nu stöds bara
  _.yml_-filer
  ([!818](https://gitlab.com/fdroid/fdroidserver/-/merge_requests/818))
* `Provides:` togs bort som metadatafält
  ([!654](https://gitlab.com/fdroid/fdroidserver/-/merge_requests/654))
* Ta bort oanvända `latestapps.dat`
  ([!794](https://gitlab.com/fdroid/fdroidserver/-/merge_requests/794))
