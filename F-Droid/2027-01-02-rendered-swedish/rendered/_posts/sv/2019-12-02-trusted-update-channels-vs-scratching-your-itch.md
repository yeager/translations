---
author: eighthave
layout: post
title: 'Betrodda uppdateringskanaler kontra möjligheten att lösa egna problem'
---

En av de fina sakerna med fri programvara är att människor enkelt kan ta ett
fungerande program eller bibliotek och anpassa det som de vill. Vem som
helst kan bidra med felrättningar eller förbättringar, och dessa kan enkelt
delas mellan många människor, projekt och organisationer. Med
distributionssystem som Pythons [pypi](https://pypi.python.org) finns en
uppdateringskanal där betrodda underhållare kan publicera rättningar så att
bibliotekets användare enkelt får uppdateringar. När man talar om
uppdateringskanaler och kod går det inte att undvika att också tala om
människor och förtroende. En viktig del är förtroenderelationen mellan
användaren och underhållaren. Det idealiska systemet för programdistribution
skulle vara en transparent och tillförlitlig kanal mellan programvarans
underhållare och varje slutanvändare.

Eftersom vi talar om kodbibliotek visar sig den naturliga relationen skilja
sig från förtroenderelationen. Den finns mellan användaren och själva
biblioteket, inte underhållarna. Jag använder Requests för att hantera HTTP,
inte @nateprewitts förgrening. Min _setup.py_ innehåller en referens till
`'requests'`, inte till de underhållare som jag litar på ska hålla
biblioteket uppdaterat.

Det har förekommit fall där bibliotek [tagits
över](https://www.zdnet.com/article/backdoor-code-found-in-11-ruby-libraries/)
och [använts](https://www.theregister.co.uk/2018/07/12/npm_eslint/) för att
sprida skadlig kod. I [ett annat
fall](https://www.theregister.co.uk/2018/11/26/npm_repo_bitcoin_stealer/)
erbjöd sig någon att ta över ett populärt bibliotek och lade sedan in
skadlig kod i det. Om det är alltför enkelt för underhållare att lämna över
ett bibliotek till någon annan kommer det att missbrukas. Om det är för
svårt att lämna över dem kommer många värdefulla bibliotek att överges eller
förgrenas. Att behöva kontrollera förgreningar innebär en extra kostnad för
bibliotekens användare, så helst skulle det alltid finnas en betrodd
underhållare.

För stora projekt som Requests eller distributioner som Debian finns en process för att säkerställa att nya underhållare gör rätt. Det finns också många små bibliotek som är mycket värdefulla, till exempel [apache_log_parser](https://github.com/rory/apache-log-parser) eller [pymtp](https://pypi.org/project/PyMTP/). I dessa fall är kostnaden för en ordentlig överlämningsprocess till en ny underhållare ganska stor jämfört med den totala arbetsinsats som bibliotekets författare lagt ned. Det kan också röra sig om en ensam underhållare som nu har för mycket annat arbete.

I F-Droid handlar granskningen av sammanslagningsförfrågningar för appar, så
kallade _fdroiddata_, också om att bedöma huruvida förtroenderelationen
förändras. Utöver detta behöver man säkerställa att den nya koden fungerar,
att den fortfarande är fri programvara och att alla antiegenskaper är
korrekt markerade. Det är särskilt viktigt att få granskningen rätt eftersom
många appar i F-Droid uppdateras automatiskt utan att kärnbidragsgivarna
granskar dem.

Alla utvecklare måste ta hänsyn till dessa förtroendefrågor vid ett antal
viktiga tillfällen i programvaruutvecklingen, bland annat

* när de lägger till ett bibliotek i en programvara
* när de hjälper en ny underhållare att ta över befintlig programvara
* när de granskar ändringar av källkodsarkivets webbadress

Det finns också idéer om hur man bättre kan kartlägga vem man behöver lita
på när man inför programvara. Ett intressant exempel är
[_cargo-crev_](https://dpc.pw/cargo-crev-and-rust-2019-fearless-code-reuse)
för Rusts ekosystem. Det tillhandahåller ett system för att beskriva
betrodda utvecklare och kryptografiskt länka dem till deras granskningar av
programpaket.

