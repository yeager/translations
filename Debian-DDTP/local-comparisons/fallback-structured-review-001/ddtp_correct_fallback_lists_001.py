#!/usr/bin/env python3
"""Ten source-grounded advisory list corrections; never submit automatically."""
import json
import textwrap
from pathlib import Path
from ddtp_queue_correct_worker import sha
from ddtp_structure_gate import structure_issues

ROOT=Path(__file__).resolve().parent
WRAP=dict(width=79,break_long_words=False,break_on_hyphens=False)
def para(s):return textwrap.fill(s,initial_indent=' ',subsequent_indent=' ',**WRAP)
def listing(intro,bullets,mark='*'):
 return para(intro)+'\n'+'\n'.join(textwrap.fill(s,initial_indent='  '+mark+' ',subsequent_indent='    ',**WRAP) for s in bullets)

CORRECTIONS={
'xfce4-power-manager':('strömhanterare för skrivbordsmiljön Xfce',[
 'Med den här strömhanteraren för Xfce kan användare av bärbara datorer ställa in separata strömprofiler för batteridrift och nätdrift. Användare av stationära datorer kan åtminstone ändra DPMS-inställningar och CPU-frekvensen i inställningsdialogen.',
 ('Funktioner:', ['Batteriövervakning','Inställningar för processorns frekvens','DPMS-inställningar för bildskärmen','Vänteläge och viloläge','Reglering av LCD-skärmens ljusstyrka','Styrning av lock-, vilo- och strömbrytare'])]),
'podman':('verktyg för att hantera containrar och poddar',[
 'Podman (POD MANager) är ett verktyg för att hantera containrar, avbildningar, volymer monterade i containrarna samt poddar bestående av grupper av containrar.',
 ('Podman och libpod erbjuder i stora drag följande:',[
 'Stöd för flera format för containeravbildningar, däribland OCI- och Dockeravbildningar.',
 'Fullständig hantering av avbildningar: hämta dem från olika källor (med tillit och verifiering), skapa dem (med Containerfile eller Dockerfile eller genom att spara en container) och skicka dem till register och andra lagringssystem.',
 'Fullständig hantering av containrars livscykel: skapa dem från en avbildning eller ett uppackat rotfilsystem, köra dem, skapa kontrollpunkter, återställa dem med CRIU och ta bort dem.',
 'Fullständig hantering av containrars nätverk med Netavark.',
 'Stöd för poddar, alltså grupper av containrar som delar resurser och hanteras tillsammans.',
 'Stöd för att köra containrar och poddar utan rootbehörighet eller andra förhöjda rättigheter.',
 'Resursisolering för containrar och poddar.',
 'Stöd för ett Dockerkompatibelt kommandoradsgränssnitt (CLI) som kan köra containrar både lokalt och på fjärrsystem.',
 'Ingen hanteringsdemon, vilket ger bättre säkerhet och lägre resursförbrukning vid inaktivitet.',
 'Stöd för ett REST-API med både ett Dockerkompatibelt gränssnitt och ett förbättrat gränssnitt för avancerade Podmanfunktioner.',
 'Stöd för körning på Windows och Mac via virtuella maskiner som körs av podman machine.']),
 'Podman är ett alternativ till Docker som inte kräver någon demon.']),
'gnutls-bin':('GNU TLS-biblioteket – kommandoradsverktyg',[
 'GnuTLS är ett portabelt bibliotek som implementerar protokollen Transport Layer Security (TLS 1.0, 1.1, 1.2 och 1.3) och Datagram Transport Layer Security (DTLS 1.0 och 1.2).',
 ('GnuTLS har stöd för:',[
 'Validering av certifikatkedjor samt DANE och tillit vid första användningen.',
 'Online Certificate Status Protocol (OCSP).',
 'Metoder med publika nycklar, däribland RSA och elliptiska kurvor, samt metoder för lösenords- och nyckelautentisering såsom protokollen SRP och PSK.',
 'Starka krypteringsalgoritmer, däribland AES och Camellia.',
 'CPU-stödd kryptografi med instruktionsuppsättningarna VIA PadLock och AES-NI.',
 'HSM-enheter och kryptografiska token via PKCS #11.'],'-'),
 'Det här paketet innehåller ett kommandoradsgränssnitt till GNU TLS-biblioteket. Det kan användas för att upprätta säkra anslutningar från exempelvis skalskript, felsöka anslutningsproblem och hantera certifikat.',
 ('Användbara verktyg:',[
 'TLS-terminering: gnutls-cli, gnutls-serv',
 'Hantering av nycklar och certifikat: certtool, ocsptool, p11tool',
 'Hantering av autentiseringsuppgifter: srptool, psktool'],'-')]),
'libserd-0-0':('lättviktigt bibliotek för RDF-syntax',[
 'Serd är ett lättviktigt C-bibliotek för RDF-syntax som kan läsa och skriva Turtle och NTriples.',
 'Serd är inte avsett att vara ett universalverktyg för RDF-syntax. Det passar i stället program med begränsade resurser och situationer där en enkel läsare och skrivare med få beroenden är idealisk, till exempel LV2-värdar eller insticksmoduler.',
 ('Serd är:',[
 'Litet: Serd är implementerat med mindre än 2500 rader standard-C-kod.',
 'Portabelt och utan externa beroenden: Serd använder bara C-standardbiblioteket och är därför ett lättviktigt beroende i alla avseenden.',
 'Snabbt och resurssnålt: Serd och det medföljande verktyget serdi kan strömma förkortad Turtle. Många andra verktyg måste först bygga en intern modell för att kunna förkorta data och kan därför inte strömma dem. Serd kan med andra ord serialisera om en obegränsad mängd Turtle med en fast mängd minne och bevara förkortningarna i indata.',
 'Standardenligt och vältestat: Serd följer specifikationerna för Turtle, NTriples och URI. Dess omfattande testsvit innehåller alla normativa exempel från Turtle-specifikationen, alla vanliga exempel från URI-specifikationen samt ytterligare tester för Serd. Testsviten har över 96 procents kodtäckning räknat i rader och körs utan minnesfel eller minnesläckor.'])]),
'libuutil3linux':('Solaris-verktygsbibliotek för användarutrymmet på Linux',[
 ('Det här biblioteket tillhandahåller flera stödfunktioner för ZFS på Linux:',[
 'libspl: Solaris Porting Layers bibliotek för användarutrymmet. Dess API:er gör det möjligt att köra Solaris-kod för användarutrymmet i en Linuxmiljö med förhållandevis små ändringar.',
 'libavl: ett bibliotek för hantering av balanserade binära träd enligt Adelson-Velskii och Landis.',
 'libefi: ett bibliotek för Extensible Firmware Interface som används för GUID-partitionering av diskar.',
 'libshare: integrering av tjänsterna NFS, SMB och iSCSI med ZFS.'])]),
'i965-va-driver':('VAAPI-drivrutin för Intel G45 och HD Graphics',[
 'VA-API (Video Acceleration API) möjliggör maskinvaruaccelererad avkodning och kodning av video vid olika behandlingssteg (VLD, IDCT, rörelsekompensation med mera) för vanliga kodningsstandarder: MPEG-2, MPEG-4 ASP/H.263, MPEG-4 AVC/H.264 och VC-1/WMV3. Gränssnittet gör det möjligt att fullt ut använda avkodningsfunktionerna i dagens grafikprocessorer.',
 ('Det här paketet innehåller drivrutinens bakände för avkodning och kodning av video på Intel G45-kretsuppsättningar och Intel HD Graphics i Intel Core-processorfamiljen. Följande plattformar stöds:',[
 'Cantiga, Intel GMA 4500MHD (GM45)','Ironlake, Intel HD Graphics för 2010 års Intel Core-processorer','Sandy Bridge, Intel HD Graphics för 2011 års Intel Core-processorer','Ivy Bridge','Haswell','Broadwell','Skylake','Kaby Lake','Coffee Lake','Cannon Lake'])]),
'libswresample7':('FFmpeg-bibliotek för ljudomsampling och ommatrisering – körningsfiler',[
 'FFmpeg är ett ledande ramverk för multimedia som kan avkoda, koda, omkoda, multiplexera, demultiplexera, strömma, filtrera och spela upp nästan allt som människor och maskiner har skapat. Det stöder allt från mycket gamla och ovanliga format till de senaste.',
 ('Det här biblioteket utför högt optimerad ljudomsampling, ommatrisering och konvertering av samplingsformat. Det hanterar närmare bestämt följande:',[
 'Omsampling ändrar ljudets samplingsfrekvens, till exempel från 44 100 Hz till 8 000 Hz. Omvandling från en hög till en låg samplingsfrekvens medför informationsförlust. Det finns flera alternativ och algoritmer för omsampling.',
 'Ommatrisering ändrar kanaluppsättningen, till exempel från stereo till mono. Om inkommande kanaler inte kan mappas till utgående strömmar medför processen informationsförlust eftersom olika förstärkningsfaktorer och mixning används. Särskilda alternativ möjliggör även andra ljudomvandlingar, till exempel utsträckning och utfyllnad.',
 'Formatkonvertering ändrar typen av samplingsvärden, till exempel från 16-bitars heltal med tecken till 8-bitars heltal utan tecken eller flyttal. Den hanterar också ompackning från ett sammanflätat format, där värden från olika kanaler ligger blandade i samma buffert, till ett planärt format, där varje kanals värden lagras i en egen buffert eller ett eget plan.']),
 'Det här paketet innehåller filer som behövs vid körning.']),
'libmad0':('Bibliotek för avkodning av MPEG-ljud',[
 'MAD är en avkodare för MPEG-ljud. Den stöder för närvarande bara MPEG-1-standarden men implementerar alla tre ljudlagren fullt ut: Layer I, Layer II och Layer III. Det sistnämnda kallas ofta MP3.',
 ('MAD har följande särskilda egenskaper:',[
 'Beräkningar utförs till 100 procent med fastpunktstal (heltal).',
 'En helt ny implementation baserad på standarden ISO/IEC 11172-3.'],'-')]),
'libtorrent-rasterbar2.0t64':('C++-bibliotek för BitTorrent från Rasterbar Software',[
 'BitTorrent-bibliotek från Rasterbar Software (Arvid Norberg). libtorrent-rasterbar är ett C++-bibliotek som är avsett att vara ett bra alternativ till andra BitTorrent-implementationer.',
 ('De viktigaste målen med libtorrent-rasterbar är:',[
 'Att använda processorn effektivt','Att använda minnet effektivt','Att vara mycket lätt att använda']),
 'Det här paketet innehåller det delade bibliotek som behövs för att köra libtorrent-rasterbar.']),
'qt6-qpa-plugins':('Qt 6-insticksmoduler för QPA',[
 'Qt är ett plattformsoberoende programramverk för C++. Dess främsta egenskap är det stora utbudet av grafiska komponenter som ger standardfunktioner för grafiska användargränssnitt (GUI).',
 ('Det här paketet innehåller följande insticksmoduler:',[
 'Insticksmodulen uioTouch','Insticksmodulen VNC'])]),
}

def build():
 source={r['package']:r for r in json.loads((ROOT/'DDTP-fallback-structured-advisory-002.json').read_text())}
 result=[]
 for name,(short,sections) in CORRECTIONS.items():
  row=source[name]
  parts=[listing(*s) if isinstance(s,tuple) else para(s) for s in sections]
  long='\n .\n'.join(parts)
  if structure_issues(row['original_long'],long):
   raise ValueError(f'{name}: structure mismatch: {structure_issues(row["original_long"],long)}')
  item=dict(row,local_short=short,local_paragraphs=parts,
    candidate_short=short,candidate_long=long,structured_candidate_long=long,
    structured_source_sha256=row['source_sha256'],structured_candidate_sha256=sha(short,long),
    language_checked=True,second_pass_checked=False,advisory_only=True,
    provenance='manual English-Swedish correction of exact signed fallback; independent review pending')
  result.append(item)
 return result
if __name__=='__main__':
 out=ROOT/'DDTP-fallback-structured-reviewed-001-v4.json'
 out.write_text(json.dumps(build(),ensure_ascii=False,indent=2)+'\n')
 print(out,len(build()))
