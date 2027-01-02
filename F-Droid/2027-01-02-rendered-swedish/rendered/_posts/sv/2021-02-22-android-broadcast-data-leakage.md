---
author: uniqx
layout: post
title: 'Dataläckage via Androids utsändningar'
---

F-Droid har länge öppet varnat användare för potentiella risker med apparna
vi distribuerar. Vårt team fokuserar just nu särskilt på [spårning]({%
post_url 2020-01-16-tracking-the-trackers %}). Vanligtvis är spårningen helt
dold för användarna. I integritetspolicyer beskrivs insamlade data ofta som
metadata, vilket vanligen är en grov förenkling. Metadata avslöjar ofta
följande: vilka du kommunicerar med och hur, dina konsumtionsvanor och din
positionshistorik, men också aktiviteter som att sova, köra bil och gå. Med
lite arbete går det oftast att med rimlig statistisk säkerhet utläsa
politiska åsikter, sexuella preferenser, hälsotillstånd och annat ur
metadata.

När vi undersöker spårning på Android måste vi också titta på flöden av data
och metadata i Android. Det finns några sätt att överföra data mellan appar,
och
[utsändningar](https://developer.android.com/guide/components/broadcasts) är
ett viktigt sådant sätt. Ett typiskt användningsfall vi hittade är att
mediespelare på Android sänder ut information om låten som spelas. Alla
appar på enheten kan prenumerera på dessa utsändningar. Det kan verka
användbart i många sammanhang, men det är ett potentiellt [allvarligt
integritetsläckage](https://pubmed.ncbi.nlm.nih.gov/29587129/).

Vi känner inte till någon integritetsforskning om Androids system för
utsändningar. Därför känner vi inte till hela omfattningen av de data och
metadata som potentiellt kan läcka ut. Vi vet inte heller om det finns
spårare eller annan skadlig programvara som redan utnyttjar dessa data. Vi
lyckades hitta det här, så det är rimligt att anta att andra också kan göra
det. Vi har tagit med detta i vår fortsatta forskning om automatisk
identifiering av spårare och hoppas att artikeln ska öka medvetenheten bland
andra integritetsforskare.
