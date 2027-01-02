---
author: eighthave
layout: post
title: 'Decentralisering av distributionen'
---

Guardian Project har fått ett bidrag från [Filecoin Foundation for the
Decentralized Web
(FFDW)](https://www.ffdweb.org/guardian-project-annoucement) för att arbeta
med decentraliserad verifiering av äkthet och distribution (DVD). FFDW:s
uppdrag är att ”säkerställa att mänsklighetens viktigaste information
bevaras för alltid genom att främja utvecklingen av programvara med öppen
källkod och öppna protokoll för decentraliserade nätverk för lagring och
hämtning av data”. Filecoin bygger på IPFS, som är ett ”[distribuerat system
för att lagra och komma åt
filer](https://docs.ipfs.io/concepts/what-is-ipfs/)”. Distributionsdelen av
FFDW-DVD-projektet fokuserar på att förbättra F-Droids fria, öppna och
decentraliserade ekosystem för mobilappar. Utöver den gemensamma
användarupplevelsen på webbplatsen och i den officiella F-Droid-appen
tillhandahåller F-Droid alla delar som behövs för att vem som helst ska
kunna skapa, bygga, bearbeta, publicera, reproducera, återdistribuera och
granska mobilappar.

Det här är viktigt för F-Droids användare eftersom det innebär att de inte
är låsta till F-Droid som ensam leverantör av appar. F-Droid-gemenskapen
måste lyssna på användarna eftersom det går att förgrena hela F-Droid (utom
signeringsnycklarna 🚫Ψ📝🔑😉). Decentralisering är också viktig eftersom varje
användare har särskilda behov och önskemål som kan stå i konflikt med andra
användares. Många vill bara ha fri programvara, medan andra är villiga att
kompromissa på viktiga punkter och ytterligare andra har starka
integritetskrav som strider mot andra användares
favoritfunktioner. Decentraliserade appförråd ger användarna den
flexibiliteten utan att de behöver överge F-Droids huvudsakliga
infrastruktur.

Vi delar oron för appbutikernas modell med slutna trädgårdar. Även om
utformningen kan ha drivits av omsorg om säkerhet och enkelhet har de blivit
en källa till ohämmad kontroll, censur och övervakning. Smarttelefoner är de
flestas främsta datorer och appar är det centrala mobila
verktyget. Centraliserade, låsta telefoner gör i onödan modern datortekniks
fulla möjligheter otillgängliga för större delen av världens
befolkning. FFDW-DVD-projektet ska föra F-Droid närmare fullständigt stöd
för anpassning, urval, spegling, kringgående av censur och direktdelning
mellan användare. Vi kan erbjuda en friare och mindre ömtålig lösning för
att dela verktyg och kunskap med alla. Dessutom ger projektet oss tid att
fokusera på att göra våra processer effektivare och tillförlitligare.

IPFS och Filecoin är centrala för detta uppdrag. IPFS har potential att
utgöra infrastrukturen för hela F-Droids ekosystem. Det är ett
decentraliserat filsystem där filer kan nås via sina
[hashvärden](https://docs.ipfs.io/concepts/hashing/) som sammanställs till
en [innehållsidentifierare
(CID)](https://docs.ipfs.io/concepts/content-addressing/). Det innebär att
varje fils unika signatur kan användas för att hämta filen från IPFS oavsett
var den faktiskt lagras. Den kan finnas i en serverhall eller på den andra
smarttelefonen bredvid dig på en bergstopp. Om IPFS-lagringen går att nå och
innehåller det innehålls-ID du behöver kan filen hämtas. Internet krävs
inte. Om en fil är viktig för dig kan du dessutom
[fästa](https://docs.ipfs.io/how-to/pin-files/) den i din egen IPFS-lagring
eller betala någon annan för att göra det med Filecoin. Så länge någon vill
att en fil ska vara offentligt tillgänglig kan den bevaras i IPFS, även om
den ursprungliga skaparen har tagit bort den.

IPFS fungerar redan nu och används av tjänster som
[archive.org](https://blog.archive.org/2021/04/01/filecoin-foundation-grants-50000-fil-to-the-internet-archive/).
Men det återstår mycket arbete innan det verkligen kan ersätta dagens
metoder för webbhotell och fildistribution. Det innebär att vi kommer att
integrera IPFS i en hybridlösning, och vi rapporterar redan våra
erfarenheter till projektet för att hjälpa till att förbättra IPFS. F-Droid
stöder redan förråd och speglar, och IPFS kommer att passa direkt in i dessa
kanaler. Det ger F-Droids ekosystem ytterligare ett lager av motståndskraft
och flexibilitet.

Eftersom ”den decentraliserade webben” omfattar allt möjligt är det viktigt
att också nämna vad vi
[inte](https://www.theregister.com/2021/12/06/the_dark_equation_of_harm/)
kommer att göra med detta bidrag. Vi undersöker inte NFT:er, blockkedjor,
DAO:er, smarta kontrakt eller närliggande delar av
”[Web3](https://en.wikipedia.org/wiki/Web3)”.


## Finansierat arbete

Arbetet är inriktat på att stärka F-Droids grund samtidigt som det blir
möjligt att lagra förråd i decentraliserad lagring och göra vår plattform
känd som ett användbart alternativ för alla slags användare och
organisationer.

* Bryt ut och se över den centrala klientlogiken för att publicera och
  använda förråd.
* Gör om klientlogiken till bibliotek så att det blir enkelt att bädda in
  förråd i alla appar som behöver dem.
* Lägg till stöd för att spegla förråd på både IPFS och Filecoin.
* Lägg till stöd i F-Droid-klienten för att använda speglar och förråd som
  lagras på IPFS och Filecoin.
* Förbättra F-Droids ”anpassning till egna varumärken”.
* Förbättra F-Droid-klientens befintliga funktioner för ”i närheten” och
  ”appbyte”, bland annat genom kommunikation baserad på libp2p.
* Gör det enklare att publicera och distribuera av multimediainnehåll, som
  dokument, presentationer, foton, videor och kartfiler.
* Uppdatera F-Droids verktyg RepoMaker, som gör det enkelt att välja ut och
  publicera appförråd med några klick, och lägg till stöd för publicering
  till IPFS.
* Utöka åtkomsten till F-Droid-förråd till andra enheter än Android och till
  mobilwebben, inklusive progressiva webbappar och innehåll.
* Skapa ett fullständigt arkiv av förrådet på f-droid.org på IPFS.
* Utöka kontakterna med och stödet till programutvecklare,
  medieorganisationer, teknikföretag och andra för att främja användningen
  av F-Droids plattform för deras programvara, innehåll och enheter
  (exempel: Mozilla skulle enkelt kunna driva en Mozilla-appbutik med alla
  Mozillas kanaler, som utgåvor och nattliga byggen. De skulle också kunna
  ta med ett urval av reproducerbart byggda appar som Mozilla godkänner. Den
  som litar på Mozilla kan då enkelt välja att bara ha tillgång till
  appbutiken med Mozillas urval))


Du kan följa arbetet som finansieras av bidraget genom att titta efter
etiketten `FFDW-DVD` på
[ärenden](https://gitlab.com/groups/fdroid/-/issues?scope=all&state=opened&label_name[]=FFDW-DVD)
och
[sammanslagningsförfrågningar](https://gitlab.com/groups/fdroid/-/merge_requests?scope=all&state=opened&label_name[]=FFDW-DVD)
i GitLab.

Vår första prioritet är att bryta ut klientens centrala delar till
fristående bibliotek. Vi tar tillfället i akt att modernisera indexformatet
och se till att det fungerar bra med IPFS. Arbetet följs med etiketten
`index-v2` på
[ärenden](https://gitlab.com/groups/fdroid/-/issues?scope=all&state=opened&label_name[]=index-v2)
och
[sammanslagningsförfrågningar](https://gitlab.com/groups/fdroid/-/merge_requests?scope=all&state=opened&label_name[]=index-v2).
