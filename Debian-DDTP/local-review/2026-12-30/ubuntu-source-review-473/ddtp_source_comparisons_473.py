"""Locally compared descriptions in Popcon order."""
from ddtp_source_comparisons_446 import wrap, paras, bullets
N=chr(10)
P=N+' .'+N
REVIEW={
 'libtest-sharedfork-perl': ('Modul för att köra tester i flera processer och slå samman resultaten',
  wrap('Test::SharedFork är en hjälpmodul för tester som bygger på Test::Builder, vilket gäller de flesta testmoduler på CPAN. Den låter utvecklare köra tester parallellt i flera processer och sammanföra resultaten.')),
 'libversion-perl': ('Perl-tillägg för versionsobjekt',
  wrap('Modulen version implementerar versionsobjekt för äldre versioner av Perl och tillhandahåller versionsobjektens API för alla versioner av Perl.')+
  P+wrap('Modulen stöder två olika typer av versionsobjekt som motsvarar de två olika versionsformat som används:')+N+bullets([
   'Decimala versioner: det klassiska flyttalet $VERSION.',
   'Punktseparerade decimala versioner: den modernare formen av versionsangivelse, med 3 eller fler heltal åtskilda av punkter, till exempel v1.2.3.'],'*')),
 'python3-aniso8601': ('Python 3-bibliotek för tolkning av datum och tider',
  wrap('Bibliotek för att tolka följande:')+N+bullets([
   'Tolka en tid och få en datetime.time','Tolka ett datum och få en datetime.date',
   'Tolka ett datum med tid och få en datetime.datetime','Tolka en varaktighet och få en datetime.timedelta',
   'Tolka ett intervall och få en tupel med datum eller datum med tid',
   'Tolka ett upprepat intervall och få en generator för datum eller datum med tid'],'-')),
 'python3-openvswitch': ('Python 3-bindningar för Open vSwitch',
  wrap('Open vSwitch är en produktionsmässig, flerskiktad, programvarubaserad virtuell Ethernet-växel. Den är utformad för att möjliggöra omfattande nätverksautomation genom programmerbara tillägg och stöder samtidigt vanliga hanteringsgränssnitt och protokoll, till exempel NetFlow, IPFIX, sFlow, SPAN, RSPAN, CLI, LACP och 802.1ag. Den är också utformad för att kunna fördelas över flera fysiska servrar på liknande sätt som VMwares vNetwork distributed vswitch eller Ciscos Nexus 1000V.')+
  P+wrap('Paketet innehåller fullständiga Python 3-bindningar för Open vSwitch-databasen.')),
 'btrfsd': ('Liten underhållsdemon för Btrfs',
  wrap('Btrfsd är en resurssnål demon som sköter underhållsuppgifter för Btrfs-filsystem. Den kan:')+
  P+bullets(['Kontrollera upptäckta fel och sända en varning om några hittas, eller vid behov skicka e-post',
   'Utföra en scrub regelbundet om systemet inte drivs med batteri',
   'Vid behov utföra balanseringsåtgärder regelbundet'],'*')+
  P+wrap('Demonen är avsedd för alla system, från en liten bärbar dator till en stor lagringsserver. Om inga Btrfs-filsystem hittas gör den ingenting.')+
  P+wrap('Som standard anropas Btrfsd varje timme via en systemd-timer.')),
 'libawl-php': ('Andrew’s Web Libraries – PHP-verktygsbibliotek',
  wrap('Paketet innehåller Andrew’s Web Libraries, en uppsättning förhoppningsvis resurssnåla bibliotek för olika uppgifter inom webbprogrammering, bland annat:')+N+bullets([
   'Sessionshantering','Användarhantering','Databasposter','Enkel rapportering',
   'Uppdatering av databasscheman','Tolkning av iCalendar'],'-')+
  P+wrap('Det finns viss dokumentation i paketet awl-doc.')),
 'libemail-find-perl': ('Modul för att hitta e-postadresser enligt RFC 822 i klartext',
  wrap('Email::Find är en modul för att hitta en delmängd av e-postadresserna enligt RFC 822 i godtycklig text. Adresserna den hittar behöver inte finnas eller ens faktiskt vara e-postadresser, men de har giltig syntax enligt RFC 822.')+
  P+wrap('Email::Find använder vissa heuristiska metoder för att undvika de mest uppenbara villospåren och falska adresserna, men det finns en gräns för vad som kan göras utan mänsklig hjälp.')),
 'disktype': ('Identifiering av innehållsformat på diskar och diskavbilder',
  wrap('Syftet med disktype är att identifiera innehållsformatet på en disk eller diskavbild. Det känner till vanliga filsystem, partitionstabeller och startkoder. Programmet kan användas för forensisk analys.')+
  P+wrap('Från och med version 9 känner disktype till följande format:')+
  P+(' Filsystem:'+N+'    FAT12/FAT16/FAT32/exFAT'+N+'    NTFS'+N+'    HPFS'+N+
  '    MFS, HFS, HFS Plus'+N+'    ISO9660 (inklusive Joliet, El Torito)'+N+
  '    UDF'+N+'    ext2/ext3'+N+'    ext4 (korrigering från CVS uppströms)'+N+
  '    btrfs (korrigering från CVS uppströms)'+N+'    Minix'+N+'    ReiserFS'+N+
  '    Reiser4'+N+'    Linux romfs'+N+'    Linux cramfs'+N+'    Linux squashfs'+N+
  '    UFS (vissa varianter)'+N+'    SysV FS (vissa varianter)'+N+'    JFS'+N+
  '    XFS'+N+'    F2FS'+N+'    Amiga FS/FFS'+N+'    Amiga SFS'+N+'    Amiga PFS'+N+
  '    BeOS BFS'+N+'    QNX4 FS'+N+'    3DO CD-ROM FS'+N+'    Veritas VxFS'+N+'    Xbox DVD-filsystem')+
  P+(' Partitionering:'+N+'    DOS/PC-typ'+N+'    EFI GPT'+N+'    Apple'+N+
  '    Amiga ”Rigid Disk”'+N+'    ATARI ST (AHDI3)'+N+'    BSD disklabel'+N+
  '    Fysiska Linux RAID-diskar'+N+'    Fysiska Linux LVM1-volymer'+N+
  '    Fysiska Linux LVM2-volymer'+N+'    Solaris SPARC disklabel'+N+'    Solaris x86 disklabel (vtoc)')+
  P+(' Övriga strukturer:'+N+'    Delat Debian-disketthuvud'+N+'    Linux swap')+
  P+(' Diskavbilder:'+N+'    Rå CD-avbild (.bin)'+N+'    Virtual PC-hårddiskavbild'+N+
  '    Apple UDIF-diskavbild (begränsat stöd)')+
  P+(' Starthanterare:'+N+'    LILO'+N+'    GRUB'+N+'    SYSLINUX'+N+'    ISOLINUX'+N+
  '    Linux-kärnan'+N+'    FreeBSD loader'+N+'    Windows/MS-DOS loader'+N+
  '    BeOS loader, Haiku loader'+N+'    Sega Dreamcast')+
  P+(' Kompressionsformat:'+N+'    gzip'+N+'    compress'+N+'    bzip2')+
  P+(' Arkivformat:'+N+'    tar'+N+'    cpio'+N+'    bar'+N+'    dump/restore')),
 'netconsole': ('Konfigurera Linux netconsole dynamiskt',
  wrap('Netconsole är en Linux-kärnmodul som skickar alla kärnloggmeddelanden över nätverket till en annan dator. Den utformades för att vara så omedelbar som möjligt för att kunna logga även de allvarligaste kärnfelen. Den fungerar också i IRQ-kontexter och aktiverar inte avbrott när den skickar paket. På grund av dessa särskilda behov stöds endast IP-nätverk, UDP-paket och Ethernet-enheter.')+
  P+wrap('Paketet innehåller en netconsole-tjänst som dynamiskt konfigurerar netconsole genom att ange en eller flera värdar med namn eller IP-adress.')+
  P+wrap('Dokumentation finns i Linux-kärnans källträd på https://www.kernel.org/doc/Documentation/networking/netconsole.txt')),
 'pulseview': ('Grafiskt gränssnitt för sigroks logikanalysator, oscilloskop och MSO',
  wrap('PulseView är ett grafiskt gränssnitt (GUI) för sigrok som stöder logikanalysatorer, oscilloskop och MSO:er.')+
  P+wrap('Det kan hämta och visa sampel från en enhet som stöds, läsa in och visa inspelningar från befintliga sigrok *.sr-filer samt köra protokollavkodare och visa deras annoteringar.')),
}
_s,_l=REVIEW['disktype']
_parts=_l.split(P)
REVIEW['disktype']=(_s,P.join(_parts[:3])+N+N.join(_parts[3:]))
_s,_l=REVIEW['pulseview']
REVIEW['pulseview']=('GUI för sigroks logikanalysator, oscilloskop och MSO',_l)
