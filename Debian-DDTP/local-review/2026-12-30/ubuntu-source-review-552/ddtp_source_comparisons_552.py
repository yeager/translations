"""Contextual comparisons against cached Debian descriptions."""
from ddtp_source_comparisons_446 import wrap, bullets
P='\n .\n'
REVIEW={
'renderd':('Demon som renderar kartrutor med Mapnik',
 wrap('mod_tile är ett system för att tillhandahålla rasterrutor, till exempel för användning i en rullbar karta. Det kombinerar effektiv cachelagring med dynamisk rendering vid behov. Tack vare den dynamiska renderingen behöver bara en liten del av alla rutor lagras på disk, vilket minskar resursbehovet. Samtidigt gör cachelagringsstrategin det möjligt att tillhandahålla rutor med hög prestanda och hantera flera tusen förfrågningar per sekund.')+P+
 wrap('Det här paketet innehåller demonen renderd, som med biblioteket Mapnik skapar ”metarutor” för de förfrågningar om kartrutor som mod_tile skickar.')),
'sirikali':('Hantera användarens krypterade volymer',
 wrap('Sirikali tillhandahåller ett grafiskt gränssnitt (GUI) i Qt/C++ för cryfs, gocryptfs, securefs och encfs, så att användaren kan skapa, montera och avmontera krypterade volymer.')),
'soapysdr0.8-module-audio':('Stöd för ljudenheter i SoapySDR',
 wrap('SoapyAudio-projektet tillhandahåller en SoapySDR-modul för att använda mjukvarudefinierade radioenheter som är anslutna via ljudgränssnitt.\nDet använder hamlib för att styra avstämning och andra funktioner när det är tillgängligt.')),
}
for suffix, name, project, device in [
 ('bladerf','bladeRF','Soapy bladeRF','nuand bladeRF'),
 ('hackrf','HackRF','Soapy HackRF','den öppna HackRF-enheten'),
 ('redpitaya','RedPitaya','Soapy Red Pitaya','Red Pitayas HF-kanaler')]:
 target = ('sända och ta emot via '+device if suffix=='redpitaya' else 'använda '+device+' för sändning och mottagning')
 REVIEW['soapysdr0.8-module-'+suffix]=(name+'-stöd för SoapySDR',
  wrap(project+'-projektet tillhandahåller en modul för hårdvarustöd i SoapySDR. Alla program som använder SoapySDR för att kommunicera med mjukvarudefinierad radioutrustning kan med denna modul '+target+'.'))
REVIEW.update({
'softflowd':('Flödesbaserad analys av nätverkstrafik',
 wrap('Softflowd är en flödesbaserad analysator för nätverkstrafik som kan exportera data i Ciscos NetFlow-format. Softflowd följer trafikflöden med viss tillståndsinformation genom att lyssna på ett nätverksgränssnitt eller läsa en paketfångstfil. Flödena kan rapporteras via NetFlow till en insamlingsvärd eller sammanfattas i softflowd självt.')),
'ssh-import-id':('Hämta en offentlig SSH-nyckel och installera den lokalt på ett säkert sätt',
 wrap('Verktyget kontaktar en offentlig nyckelserver på ett säkert sätt (som standard Launchpad.net, men även Github.com stöds), hämtar en eller flera användares offentliga nycklar och lägger till dem i den aktuella användarens fil ~/.ssh/authorized_keys.')),
'trac':('Utökad wiki och ärendehantering för programutvecklingsprojekt',
 wrap('Trac använder ett minimalistiskt arbetssätt för webbaserad hantering av programvaruprojekt. Målet är att hjälpa utvecklare att skriva bra programvara utan att vara i vägen. Trac ska påverka teamets etablerade utvecklingsprocess och policyer så lite som möjligt. Det tillhandahåller ett gränssnitt mot Subversion (eller andra versionshanteringssystem), en integrerad wiki och praktiska rapportfunktioner. Trac tillåter wikiformatering i ärendebeskrivningar och incheckningsmeddelanden och skapar länkar och smidiga referenser mellan fel, uppgifter, ändringsuppsättningar, filer och wikisidor. En tidslinje visar alla aktuella och tidigare projekthändelser i ordning, vilket gör det enkelt att få en överblick över projektet och följa framstegen. Färdplanen visar kommande milstolpar.')),
'trickle':('Bandbreddsbegränsare i användarrymden',
 wrap('Trickle är en frivillig, samarbetsbaserad bandbreddsbegränsare. Det arbetar helt i användarrymden och är mycket enkelt att använda.')+P+wrap('Den enklaste tillämpningen är att begränsa programmens bandbreddsanvändning.')),
'x265':('Kodare för H.265/HEVC-videoströmmar',
 wrap('x265 är en kommandoradskodare för att skapa videoströmmar i H.265/High Efficiency Video Coding (HEVC).')+P+
 wrap('x265 stöder följande funktioner:')+'\n'+bullets([
 'Rekursion med fyrträd för fullständig prediktion och transformering',
 'Adaptiv placering av B-rutor',
 'B-rutor som referenser och godtycklig rutordning',
 'CABAC (kontextbaserad adaptiv binär aritmetisk kodning) för entropikodning',
 'Alla typer av intrablock',
 'Alla inter-P-partitioner',
 'Alla inter-B-partitioner från 64x64 ned till 8x4',
 'Viktad prediktion för P-sektioner',
 'Flera referensrutor',
 'Identifiering av scenbyten',
 'Parallell kodning på flera processorer'], '*')),
'armagetronad-common':('Gemensamma filer för Armagetron Advanced-paketen',
 wrap('Armagetron Advanced är ett 3D-spel baserat på ljuscykelkapplöpningen i 1980-talsfilmen ”Tron”.')+P+
 wrap('Du styr en ljuscykel som bara kan svänga i steg om 90 grader, lämnar en fast vägg efter sig och inte kan stoppas. Målet är att överleva längst av alla spelare genom att inte köra in i några väggar.')+P+
 wrap('Det här paketet innehåller de gemensamma konfigurationsfilerna och dokumentationen för paketen armagetronad och armagetronad-dedicated.')),
})
