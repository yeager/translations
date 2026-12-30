"""Locally compared descriptions in Popcon order."""
from ddtp_source_comparisons_446 import wrap, paras, bullets
N=chr(10)
P=N+' .'+N
REVIEW={
 'sysprof': ('Systemomfattande Linux-profilerare',
  wrap('Sysprof är en samplingsbaserad CPU-profilerare som använder ptrace i Linux-kärnan för att profilera hela systemet, inte bara ett enskilt program. Sysprof hanterar delade bibliotek och program behöver inte kompileras om. De behöver inte ens startas om.')+
  P+wrap('Det har följande funktioner:')+N+bullets([
   'Profilerar alla processer som körs, inte bara ett enskilt program',
   'Har ett enkelt grafiskt gränssnitt','Visar tiden som tillbringats i varje gren av anropsträdet',
   'Profiler kan läsas in och sparas'])),
 'elpa-lv': ('Alternativt ekofält',
  wrap('Paketet tillhandahåller `lv-message`, avsett att användas i stället för `message` när halvbeständiga ledtrådar behövs, så att ekofältet inte störs.')),
 'libmime-encwords-perl': ('Perl-gränssnitt för kodade ord enligt RFC 2047',
  wrap('MIME::EncWords är en modul med flera verktyg för att koda och avkoda godtycklig text i formatet RFC 2047 (tidigare RFC 1522). MIME-standarden låter användare representera tecken i valfri teckenuppsättning med hjälp av särskilda sekvenser som:')+
  P+'  =?ISO-8859-1?Q?Keld_J=F8rn_Simonsen?='+P+
  wrap('Det finns flera moduler för att hantera dessa särskilda teckensekvenser. Den här modulen liknar MIME::Words mest och har ett liknande gränssnitt, vilket gör uppgraderingen relativt smidig, samtidigt som den följer ovanstående RFC:er striktare. Den är flexiblare än MIME::WordDecoder eftersom tecken kan mappas till valfri kodning, inte bara den lokala systemrepresentationen.')),
 'libhash-ordered-perl': ('Perl-implementation av en ordnad hashklass',
  wrap('Hash::Ordered implementerar en ordnad hash, vilket innebär att den kopplar nycklar till värden som en Perl-hash men behåller nycklarna i en konsekvent ordning. Eftersom den implementeras som ett objekt och hanteras med metodanrop är den mycket långsammare än en Perl-hash. Det är kostnaden för att behålla ordningen.')+
  P+wrap('Jämfört med andra implementationer av ordnade hashar är Hash::Ordered dock optimerad för att hämta och ange enskilda element och är vanligen snabbare även för de flesta andra uppgifter. Se Hash::Ordered::Benchmarks för närmare uppgifter.')),
 'libtext-unaccent-perl': ('Funktioner för att ta bort accenttecken med UTF-16 som mellanformat',
  wrap('Text::Unaccent är en modul med funktioner för att ta bort accenttecken från en sträng. Strängen été blir till exempel ete. Indatasträngens teckenuppsättning anges som ett argument. Indata konverteras till UTF-16 med iconv(3), accenttecknen tas bort och resultatet konverteras tillbaka till den ursprungliga teckenuppsättningen. Kommandot iconv -l i GNU/Linux visar alla teckenuppsättningar som stöds.')),
 'python3-distutils-extra': ('Utökningar av byggsystemet för Python 3',
  wrap('Paketet tillhandahåller ytterligare funktioner för Pythons distutils och setuptools. De gör det enkelt att integrera gettext, ikoner och GNOME-dokumentation i bygg- och installationsprocessen.')+
  P+wrap('Det tillhandahåller också en ”auto”-modul med ett automatiskt byggsystem som försöker göra det du avser. Om du följer konventionerna behöver du inte skriva setup.cfg, POTFILES.in eller MANIFEST.in. setup.py behöver bara innehålla paketets metadata, till exempel projektnamn och version.')),
 'vdeplug': ('Virtuell distribuerad Ethernet – modulär virtuell kontakt för VDE',
  wrap('VDE ger flexibelt stöd för att skapa virtuella nätverk som följer Ethernet-standarden. Biblioteket vdeplug kan likt en Ethernet-kontakt användas för att ansluta virtuella maskiner, namnrymder, IoTh-processer (Internet of Threads) eller VDE-verktygskommandon till virtuella nätverk.')+
  P+wrap('Biblioteket använder insticksmoduler för att stödja flera VDE-implementationer och vara öppet för ny utveckling inom virtuella nätverk.')+
  P+wrap('Flera insticksmoduler ingår som standardtillägg till biblioteket, till exempel:')+N+bullets([
   'vde: anslut till äldre vde_switch (från vde2) eller till virtuella nätverksuttag, se nedan',
   'vxvde: implementerar distribuerade virtuella växlar (en Local Area Cloud)',
   'tap: anslut till ett tuntap-gränssnitt','udp: UDP-tunnling','ptp: punkt-till-punkt-anslutning',
   'vxlan: kontakten blir en VTEP för vxlan','cmd: strömma nätverksflödet till ett kommando',
   'hub: kontakten implementerar en hubb','switch: kontakten implementerar en växel'],'-')+
  P+wrap('En kontakt kan tillhandahålla virtuella nätverksuttag där andra kontakter kan anslutas med vde-modulen.')+
  P+wrap('Paketet innehåller vissa VDE-verktyg, inklusive vde_plug.')),
 'libplack-middleware-fixmissingbodyinredirect-perl': ('Plack::Middleware som ger omdirigeringssvar en kropp',
  wrap('Plack::Middleware::FixMissingBodyInRedirect anger en minimal svarskropp för omdirigeringssvar när ingen redan har angetts. Det kan till exempel vara användbart när en användare har stängt av automatisk omdirigering.')),
 'r-pkg-team-core-architecture': ('Arkitekturbegränsning för R-paket i Debian',
  wrap('Metapaketet r-pkg-team-core-architecture definierar de arkitekturer som Debians R-paketeringsteam stöder. De flesta r-cran-*-paket och alla r-bioc-*-paket är beroende av det, vilket säkerställer att R-ekosystemet i Debian bara distribueras på arkitekturer som har utvärderats och testats ordentligt.')+
  P+wrap('Begränsningen finns eftersom många porteringsproblem historiskt bara kunde lösas av Debians R-paketeringsteam genom att stänga av regressionstester. Det ledde till sämre kvalitet, ökat underhåll av korrigeringar och störningar vid rutinuppdateringar. Undantag finns för centrala tjänstepaket i R:s beroendegraf eller paket som underhålls av team med dokumenterat goda resultat inom programvaruteknik, till exempel rlib.')+
  P+wrap('Vi ber porterare som vill distribuera hela R-paketsamlingen på en ny arkitektur att först bygga och testa hela paketuppsättningen utanför Debians huvudarkiv med ett anpassat r-pkg-team-core-architecture-paket. Sammanställ resultaten, identifiera de viktigaste felklasserna och samordna arbetet med den bredare R-gemenskapen och Debians R-paketteam så att de flesta problemen kan lösas uppströms innan distribution i Debian aktiveras.')+
  P+wrap('Viktigaste fördelarna:')+P+bullets([
   'För användare: säkerställer att distribuerade r-cran-*- och r-bioc-*-paket uppfyller samma kvalitetskrav som på de vanligaste arkitekturerna amd64 och arm64.',
   'För porterare: ger kontroll över när arbete ska läggas på att portera R-paket och möjliggör bättre prioritering.',
   'För Debians R-paketteam: minskar arbetet med korrigeringar och förbättrar kontrollen över tiden som läggs på porteringsproblem.',
   'För releaseteamet: minskar förseningar vid migrering till testing och vid övergångar samt höjer kvaliteten på Stable-utgåvan.',
   'För R-gemenskapen: uppmuntrar organiserad och fokuserad rapportering av arkitekturspecifika problem.',
   'För det bredare Linux-ekosystemet: prioriterar korrigeringar uppströms till nytta även för andra distributioner.'],'o')),
 'fonts-uralic': ('TrueType-teckensnitt för uraliska språk med kyrillisk skrift',
  wrap('De uraliska teckensnitten innehåller ytterligare bokstäver som används i de flesta uraliska språk med ryskbaserade skriftsystem: chantiska (alla dialekter), komi, mansi (utan markering av långa vokaler), mari, nenetsiska, selkupiska och udmurtiska. Teckensnitten stöder också altaiska, tjuktjiska, evenska, evenkiska, korjakiska och nanajiska.')+
  P+wrap('Teckensnittslista:')+N+bullets([
   'Bookman Uralic (normal, fet, kursiv)','Chancery Uralic – dekorativt kalligrafiskt teckensnitt',
   'Gothic Uralic (normal, fet) – linjärt teckensnitt likt Futura',
   'Mono Uralic (normal) – fast teckenbredd likt Courier',
   'Palladio Uralic (normal, fet, kursiv) – stil lik Palatino',
   'Roman Uralic (normal, fet, kursiv) – stil lik Times',
   'Sans Uralic (normal, fet, kursiv, fet kursiv) – linjärt teckensnitt likt Helvetica',
   'Sans Condensed Uralic (normal, fet) – smal version av Sans Uralic',
   'Schoolbook Uralic (normal, fet, kursiv)'],'*')+
  P+wrap('Teckensnitten täcker teckenuppsättningarna ISO10646-1 och CP1251.')),
}
_s,_l=REVIEW['libtext-unaccent-perl']
REVIEW['libtext-unaccent-perl']=('Funktioner för att ta bort accenttecken med UTF16 som mellanformat',_l)
_s,_l=REVIEW['vdeplug']
REVIEW['vdeplug']=(_s,_l.replace(P+' En kontakt',N+' En kontakt'))
_s,_l=REVIEW['r-pkg-team-core-architecture']
_a,_b=_l.split(P+'  o ',1)
import re
_b=re.sub(r'\n(?=  o )',P,_b)
REVIEW['r-pkg-team-core-architecture']=(_s,_a+P+'  o '+_b)
