#!/usr/bin/env python3
"""Compare ranked drafts with the complete English descriptions."""
import json,re,textwrap
from pathlib import Path
from ddtp_queue_correct_worker import sha
from ddtp_send_parallel import validate
from ddtp_structure_gate import structure_issues
from ddtp_surface_language import issues
from ddtp_autonomous_intake import write_json
root=Path(__file__).resolve().parent
qt='Qt är ett plattformsoberoende ramverk för C++-program. En av Qts främsta egenskaper är dess omfattande uppsättning widgetar som tillhandahåller grundläggande grafisk funktionalitet.'
T={
'libdata-entropy-perl':('Perl-modul för hantering av entropi (slumpmässighet)',[
'Data::Entropy håller reda på ett aktuellt val av entropikälla. Algoritmer som behöver entropi kan använda den källa som modulen anger, så att entropikällobjekt inte behöver skickas runt uttryckligen. Det är praktiskt eftersom en hel programkörning vanligen använder en enda entropikälla och en uttrycklig parameter för källan därför sällan skulle ändras. Det finns också en förvald entropikälla, så att ingen källa behöver konfigureras uttryckligen.',
'Om ingen källa anges används som standard Rijndael (AES) i räknarläge (se Data::Entropy::RawSource::CryptCounter och Crypt::Rijndael), med en nyckel från Perls inbyggda rand-funktion. Detta ger en dataström som ser ut som koncentrerad entropi men i själva verket har högst lika mycket entropi som rand-funktionens startvärde. Under en enskild körning är det kryptografiskt svårt att upptäcka korrelationen mellan delar av pseudoentropiströmmen. Om mer verklig entropi behövs måste en annan entropikälla konfigureras.',
'Denna modul är föråldrad.',
'För de flesta ändamål, inklusive kryptografi och säkerhet, är moduler som Crypt::URandom, Crypt::SysRandom eller Crypt::PRNG mer än tillräckliga.']),
'libecore-con1t64':('Ecore-funktioner för nätverksanslutningar',[
'Ecore är ett bibliotek med hjälpfunktioner. Det tillhandahåller abstraktioner för att hantera timers, markeringar, Xdnd, händelseloopar och mycket mer. Stora delar av Ec ores funktionalitet implementeras i externa moduler.'.replace('Ec ores','Ecores'),
'Detta ingår i Enlightenment Foundation Libraries (EFL).',
'Detta paket innehåller Ecore Connection Library, som tillhandahåller enkla mekanismer för kommunikation mellan program via tillförlitliga uttag.']),
'libqt5multimediaquick5':('Qt 5 Multimedia Quick-modul',[
qt,'Detta paket innehåller API:er för att spela upp och spela in medier samt hantera mediesamlingar med Quick-modulen.']),
'mbrola':('Flerspråkig talsyntes i programvara',[
'Mbrola är Thierry Dutoits fonemiserare för flerspråkig talsyntes. De olika difondatabaserna distribueras i separata paket, men av licensskäl får de endast användas tillsammans med Mbrola. Läs copyrightinformationen för detaljer.',
'Mbrola tillhandahåller inte fullständig text-till-tal-omvandling. Det är en talsyntes som sammanfogar difoner. Den tar emot en lista med fonem tillsammans med prosodisk information, fonemens längd och en styckvis linjär beskrivning av tonhöjden, och producerar 16-bitars linjära talprover vid difondatabasens samplingsfrekvens.',
'Använd Mbrola tillsammans med Freephone, cicero eller espeak för att få fullständig text-till-tal-omvandling på engelska.']),
'moc':('Konsolljudspelare baserad på ncurses',[
'moc (music on console) är en helskärmsspelare som utformats för att vara kraftfull och lätt att använda.',
'Filformat som stöds är MP3, OGG Vorbis, FLAC, OPUS, WAVE, SPEEX, Musepack (MPC), AIFF, AU och andra mindre populära format som stöds av libsndfile. Stöd för nya format utvecklas.',
'Andra funktioner är en enkel mixer, färgteman, sökning i menyn (spellistan eller en katalog) som i Midnight Commander med M-s, konfigurerbar generering av titlar från taggar, valfri konvertering av teckenuppsättningar för filtaggar via iconv() samt utmatning via OSS eller ALSA.']),
'netplan-generator':('Deklarativ nätverkskonfiguration för olika bakändar vid start',[
'Netplan läser nätverkskonfiguration i YAML som skrivits av administratörer, installerare, instanser av molnavbilder eller andra systeminstallationer. Tidigt under systemstarten skapar det sedan bakändsspecifika konfigurationsfiler i /run för att överlämna kontrollen över enheterna till en viss nätverksdemon.',
'Bakändar som för närvarande stöds är networkd och NetworkManager.',
'Detta paket tillhandahåller en systemd-generator för att konfigurera olika nätverksdemoner vid systemstart.']),
'r-cran-expm':('Matrisexponentialfunktion, logaritm med mera',[
'Beräkning av matrisers exponentialfunktion, logaritm, kvadratrot och relaterade storheter med traditionella och moderna metoder.']),
'uim-mozc':('Universell inmatningsmetod – stödpaket för Mozc',[
'Uim är ett modulbibliotek för inmatningsmetoder som stöder olika skriftsystem och kan fungera som gränssnitt för flera inmatningsmetoder, däribland Anthy, Canna och SKK för japanska, Pinyin för kinesiska, Byeoru för koreanska och M17n för många andra språk. De flesta funktionerna är implementerade i Scheme, vilket gör det enkelt och flexibelt.',
'Detta paket innehåller ett hjälpprogram för uim med stöd för den japanska inmatningsmetoden Mozc.']),
'courier-pop':('Courier e-postserver – POP3-server',[
'E-postöverföringsagenten Courier (MTA) är en integrerad e-post- och grupparbetsserver baserad på öppna standardprotokoll som ESMTP, IMAP, POP3, LDAP, TLS och HTTP. Courier tillhandahåller ESMTP, IMAP, POP3, webbmail och e-postlistor inom ett enda enhetligt ramverk.',
'Detta paket tillhandahåller Couriers POP3-demon. Den stöder endast e-post som lagras i Maildir-format.',
'POP3 över TLS hanteras av den vanliga POP3-demonen tillsammans med TLS-omslaget.']),
'firefox-esr-l10n-lt':('Litauiskt språkpaket för Firefox ESR',[
'Firefox ESR är en kraftfull och utbyggbar webbläsare med stöd för modern webbteknik.',
'Detta paket innehåller den litauiska översättningen av Firefox ESR.']),
'kapptemplate':('Generator för programmallar',[
'KAppTemplate är ett skalskript som skapar den grund som behövs för att utveckla flera typer av program, däribland program baserade på KDE:s utvecklingsplattform.',
'Det skapar byggsystemets konfiguration och tillhandahåller exempelkod för ett enkelt program.',
'Detta ingår i modulen KDE Software Development Kit.']),
'libclass-dbi-abstractsearch-perl':('Abstraherar Class::DBI:s SQL med SQL::Abstract',[
'Class::DBI::AbstractSearch är en insticksmodul för Class::DBI som kopplar in modulen SQL::Abstract i Class::DBI.',
'Class::DBI tillhandahåller ett praktiskt abstraktionslager för en databas. Det ger ett enkelt lager för mappning mellan databastabeller och objekt, men kan också användas för att implementera flera mer avancerade databasfunktioner på programnivå i stället för i databasen.',
'SQL::Abstract tillhandahåller metoder för att generera abstrakt SQL från Perl-datastrukturer.']),
'libfelix-gogo-runtime-java':('Körningspaket för Apache Felix Gogo',[
'Apache Felix Gogo är ett delprojekt till Apache Felix som implementerar OSGi RFC 147, vilken beskriver ett standardskal för OSGi-baserade miljöer.',
'Körningspaketet för delprojektet Gogo implementerar kärnfunktionerna för kommandobearbetning.']),
'libpocl2t64':('Biblioteket Portable Computing Language',[
'Portable Computing Language är en implementation av OpenCL-standarden med öppen källkod som enkelt kan anpassas till nya målplattformar. Ett av projektets mål är att förbättra prestandaportabiliteten för OpenCL-program och undvika behovet av manuella målspecifika optimeringar. En ”native”-målplattform ingår, vilket gör att OpenCL-kärnor kan köras på värddatorns CPU.',
'Detta paket tillhandahåller kärnan i PoCL.']),
'libstdc++6-arm64-cross':('GNU:s standardbibliotek för C++ v3 (arm64)',[
'Detta paket innehåller ett ytterligare körningsbibliotek för C++-program som byggts med GNU-kompilatorn.',
'libstdc++-v3 är en fullständig omskrivning av föregångaren libstdc++-v2, som ingick till och med g++-2.95. Den första versionen av libstdc++-v3 kom i g++-3.0.',
'Detta paket innehåller filer för arm64-arkitekturen, avsedda för en korskompileringsmiljö.']),
'python3-gdbm':('Beroendepaket för alla gdbm-moduler som stöds i Python 3',[
'GNU dbm-databasmodul för Python 3.x. Installera detta om du vill skapa eller läsa GNU dbm-databasfiler med Python. Debian delar ut gdbm-modulen från Pythons standardbibliotek för att minska beroendeavtrycket.',
'Paketet beror för närvarande på python3.14-gdbm och python3.15-gdbm.',
'Paketet tvingar inte fram installation av alla Python-tolkar som stöds, utan säkerställer bara att modulerna är tillgängliga.'])
}
def formatted(parts):
 out=[]
 for p in parts:
  lines=[]
  for line in p.splitlines():
   m=re.match(r'( +)([*+-]) (.*)',line)
   if m:
    lines.append(textwrap.fill(m[3],78,initial_indent=m[1]+m[2]+' ',subsequent_indent=' '*(len(m[1])+2),break_on_hyphens=False))
   else:lines.append(textwrap.fill(line,75,initial_indent=' ',subsequent_indent=' ',break_on_hyphens=False))
  out.append('\n'.join(lines))
 return '\n .\n'.join(out)
rows=[]
for r in json.loads((root/'DDTP-ranked-draft-review-input-040.json').read_text()):
 n=r['package']
 if n not in T:continue
 short,paras=T[n];long=formatted(paras)
 row={k:r[k] for k in ('package','popcon_rank','description_md5','description_id','original_short','original_long','source_sha256')}
 row.update(candidate_short=short,candidate_long=long,language_checked=True,second_pass_checked=True,
  live_source_checked=True,review_stage='yeager_local',advisory_only=True,
  review_note='Compared source paragraphs, lists, technical names and package functions; corrected Swedish wording.')
 validate(row)
 assert sha(row['original_short'],row['original_long'])==row['source_sha256']
 assert not structure_issues(row['original_long'],long),(n,structure_issues(row['original_long'],long))
 assert not issues(row),(n,issues(row))
 rows.append(row)
write_json(root/'DDTP-ranked-curated-040.json',rows)
print('Curated',len(rows))
