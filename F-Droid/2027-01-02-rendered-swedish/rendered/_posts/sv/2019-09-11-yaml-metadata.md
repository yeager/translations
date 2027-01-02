---
author: uniqx
authorWebsite: https://chaos.social/@uniq
layout: post
title: 'Vi moderniserar vår appdatabas'
---

Vi har en databas med strukturerad information om alla appar vi
distribuerar. Arkitekturen består av vanliga textfiler i ett
versionshanteringssystem. Det är kärnan i våra datadrivna system för att
bygga och distribuera appar. Du kanske redan har hört någon nämna [F-Droid
Data](https://gitlab.com/fdroid/fdroiddata). Ibland kallar vi detta också
appmetadata.

Till en början använde vi ett eget domänspecifikt språk (DSL) för att lagra
metadatafilerna med Git för versionshantering. Vårt eget språk liknar, föga
förvånande, det populära språket YAML. Därför började vi för ett år sedan
stödja lagring av appmetadata i filformatet `.yml`.

Nu avvecklar vi helt stödet för metadata i `.txt`-format. Vårt fantastiska
paketeringsteam är nästan klart med att flytta hela databasen till `.yml`.

För att göra det enkelt fortsätter vi att leverera ett praktiskt
underkommando som gör det smidigt att konvertera de föråldrade
metadatafilerna i `.txt`-format till `.yml`:

```
$ fdroid rewritemeta --to yml
```

På lång sikt kan vi, när stödet för `.txt`-metadata har tagits bort, bli av
med en stor mängd källkod. Det förenklar underhållet avsevärt och gör det
lättare för nya bidragsgivare att komma in i arbetet. Det går också snabbare
att lägga till nya funktioner och det blir enklare att skapa verktyg och
arbeta med CI, granskning, mätvärden och så vidare.

Dessutom blir vår databas mer tillgänglig för alla. Vi hoppas att
utvecklare, entusiaster och forskare kommer att ta fram intressanta
tredjepartsverktyg, användningsfall eller studier.

Vi tackar [Izzy](https://gitlab.com/IzzySoft) och
[Bubu](https://gitlab.com/Bubu) för migreringen av vår databas samt
[Hans](https://gitlab.com/eighthave) och [mig
(uniqx)](https://gitlab.com/uniqx) för att ha implementerat stöd för
YAML-metadata.
