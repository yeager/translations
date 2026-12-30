"""Locally compared descriptions in Popcon order."""
from ddtp_source_comparisons_446 import wrap, paras, bullets
N=chr(10)
P=N+' .'+N
REVIEW={
 'xfconf-gsettings-backend': ('Verktyg för inställningar i Xfce – bakände för GSettings',
  wrap('xfconf innehåller xfconfd och xfconf-query.')+N+bullets([
   'xfconfd hanterar lagringen av Xfces inställningar',
   'xfconf-query låter användaren justera inställningar från kommandoraden'])+
  P+wrap('Paketet innehåller en bakände för GSettings. Den behövs av program som använder GSettings för att ange egna värden och lyssna efter ändringar.')+
  P+wrap('När paketet installeras ändras standardbakänden till xfconf via /etc/X11/Xsession.d/55xfconf.')),
 'connman-gtk': ('Fullständigt grafiskt gränssnitt för ConnMan med systembricka',
  wrap('connman-gtk är ett fullständigt grafiskt gränssnitt (GUI) i GTK3 för ConnMan med stöd för systembrickan.')+
  P+wrap('connman-gtk riktar sig till alla fönsterhanterare och skrivbordsmiljöer. Det fungerar med alla sådana miljöer i Linux som erbjuder en systembricka enligt freedesktop-standarden, till exempel GNOME, KDE, Xfce, i3 och awesome.')+
  P+wrap('Det stöder följande funktioner i ConnMan:s API:')+N+bullets([
   'Aktivera eller inaktivera en teknik (trådbundet, Wi-Fi, Bluetooth, mobilnät, P2P)',
   'Ansluta till eller koppla från en tjänst','Konfigurera en tjänst (IPv4, IPv6, DNS, NTP, proxyservrar)',
   'Dela den aktuella anslutningen'],'*')+
  P+wrap('connman-gtk är avsett att bli den vedertagna ersättaren för connman-ui.')),
 'libjackrabbit-java': ('Implementation av innehållsarkiv (JCR-API)',
  wrap('Apache Jackrabbit implementerar standarderna JSR 170 och 283 för Content Repository for Java Technology API.')+
  P+wrap('NOTE: Det här paketet innehåller ännu inte hela Apache Jackrabbit-stacken, utan bara modulen jackrabbit-webdav för användning med Maven.')),
 'codelite-plugins': ('Kraftfull och resurssnål utvecklingsmiljö – insticksmoduler',
  wrap('CodeLite är en kraftfull och resurssnål utvecklingsmiljö med inriktning på C, C++, PHP och JavaScript. Funktionerna omfattar:')+N+bullets([
   'Generellt stöd för kompilatorer','Inbyggt GDB-stöd','Databasbaserad kodkomplettering',
   'Syntaxfärgning för C/C++, Java, Perl, XML, Makefile, Lua, diff-filer, PHP, JavaScript, Python, HTML och ASP',
   'Kodvikning','Bokmärken','Sök och ersätt','Skapande av doxygen-kommentarer'],'*')+
  P+wrap('Paketet innehåller insticksmodulerna för CodeLite, inklusive formulärdesignern wxCrafter.')),
 'fonts-telu-extra': ('Fria teckensnitt för telugiskrift',
  wrap('Paketet tillhandahåller fria teckensnitt för telugiskrift (te), som används flitigt i de indiska delstaterna Andhra Pradesh och Telangana.')+
  P+wrap('Paketet innehåller följande teckensnitt:')+N+bullets(['Pothana2000','Vemana2000'],'*')),
 'libpod-simple-perl': ('Ramverk för att tolka filer i POD-markering',
  wrap('Pod::Simple är en Perl-modul som tillhandahåller användbara verktyg för att tolka text i markeringsspråket POD (Plain Old Documentation), som vanligen används för att skriva dokumentation för Perl-moduler och skript.')),
 'libstreambuffer-java': ('XML-strömbuffert',
  wrap('En strömbuffert är en strömbaserad representation av en XML-informationsmängd i Java. Strömbuffertar är utformade för att ge mycket effektiva strömbaserade minnesrepresentationer av XML-informationsmängder och för att kunna skapas och bearbetas med alla Java-baserade XML-API:er.')+
  P+wrap('Begreppsmässigt liknar en strömbuffert representationen i Xerces uppskjutna DOM-implementation. Den avgörande skillnaden är att en strömbuffert inte lagrar hierarkisk information som föräldra- och syskonrelationer. Den uppskjutna DOM-implementationen minskar minnesanvändningen när stora XML-dokument tolkas men bara en delmängd behöver bearbetas. Om hela dokumentet gås igenom blir uppskjuten DOM dock dyrare än vanlig DOM i fråga om minne och bearbetning.')+
  P+wrap('Strömbuffertar kan användas som ett effektivt alternativ till DOM när:')+N+bullets([
   'Den mesta eller hela XML-informationsmängden så småningom kommer att gås igenom',
   'Riktad åtkomst till vissa delar av XML-informationsmängden krävs och behöver vara effektiv med hjälp av strömbaserade API:er som SAX eller StAX, eller båda fallen'],'*')),
}
_s,_l=REVIEW['connman-gtk']
REVIEW['connman-gtk']=(_s,_l.replace(N+'  * Aktivera',P+'  * Aktivera'))
_s,_l=REVIEW['codelite-plugins']
REVIEW['codelite-plugins']=('Kraftfull IDE – CodeLite-insticksmoduler',
 _l.replace('utvecklingsmiljö med', 'utvecklingsmiljö (IDE) med'))
_s,_l=REVIEW['connman-gtk']
REVIEW['connman-gtk']=('Grafiskt GUI för ConnMan med systembricka',_l)
_s,_l=REVIEW['codelite-plugins']
_a,_b=_l.split(P,1)
REVIEW['codelite-plugins']=(_s,wrap(' '.join(_a.split(N,1)[0].split()))+N+_a.split(N,1)[1]+P+_b)
