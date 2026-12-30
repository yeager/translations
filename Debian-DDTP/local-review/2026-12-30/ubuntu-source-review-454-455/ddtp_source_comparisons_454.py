"""Locally compared package development, data and printer descriptions."""
from ddtp_source_comparisons_446 import wrap,paras,bullets

REVIEW={
 'module-assistant':('Verktyg som förenklar skapandet av modulpaket',
  wrap('Verktyget module-assistant, även kallat m-a, hjälper användare och underhållare att hantera externa Linux-kärnmoduler som paketerats för Debian. Det kan:')+
  '\n .\n'+bullets([
   'Förbereda byggmiljön för modulkompilering automatiskt, exempelvis genom att identifiera och installera nödvändig kärnkällkod och huvudfiler',
   'Hämta modulkällkod automatiskt',
   'Konfigurera och hålla reda på externa och lokalt byggda modulpaket',
   'Halvautomatiskt bygga flera moduler för flera kärnversioner'],'*')+
  '\n .\n'+wrap('Det innehåller också infrastruktur för byggskripten i Debians tillhörande modules-source-paket.')),
 'python3-pyotp':('Python-bibliotek för engångslösenord',
  wrap('Det här paketet innehåller ett Python-bibliotek för att generera och verifiera engångslösenord. Det kan användas för att införa tvåfaktorsautentisering (2FA) eller flerfaktorsautentisering (MFA) i webbapplikationer och andra system som kräver inloggning.')+
  '\n .\n'+wrap('Kort om engångslösenord på telefonen:')+'\n .\n'+bullets([
   'Engångslösenord (OTP) bygger på en delad hemlighet som lagras på både telefonen och servern',
   'Engångslösenord kan genereras på en telefon utan internetanslutning',
   'Engångslösenord bör alltid användas som en andra autentiseringsfaktor. Om telefonen försvinner skyddas kontot fortfarande av ett lösenord.',
   'Google Authenticator låter dig lagra flera engångshemligheter och konfigurera dem med en QR-kod så att du slipper skriva in hemligheten'],'*')),
 'libconfig-any-perl':('Modul för att läsa konfiguration från olika filformat',
  paras('Config::Any gör det möjligt för Perl-program och bibliotek att läsa konfigurationsdata från flera filformat. Det stöder XML, YAML, JSON, Apache-liknande konfiguration, Windows INI-filer och även Perl-kod.',
   'Modulen behövs eftersom Perl-program används på många olika plattformar och är integrerade med många system. Systemadministratörer och slutanvändare kan föredra andra konfigurationsformat än utvecklarna. En flexibel läsare för flera format låter användarna välja utan att skapa extra arbete för utvecklarna. Som utvecklare behöver du bara lära dig ett enda gränssnitt för att dra nytta av de olika formaten.',
   'Moduler och paket i Recommends som behövs för respektive filformat:')+
  '\n .\n'+bullets([
   '".cnf", ".conf": Config::General / libconfig-general-perl',
   '".ini": Config::Tiny / libconfig-tiny-perl',
   '".json", ".jsn": Cpanel::JSON::XS, JSON::MaybeXS, JSON::DWIW, JSON::XS, JSON::Syck, JSON::PP, JSON / libcpanel-json-xs-perl eller libjson-maybexs-perl eller libjson-xs-perl eller libjson-pp-perl (tillhandahålls även av perl) eller libjson-perl',
   '".pl", ".perl": inga ytterligare krav',
   '".xml": XML::Simple / libxml-simple-perl',
   '".yml", ".yaml": YAML::XS, YAML::Syck, YAML / libyaml-libyaml-perl'],'*')),
 'python3-tables-lib':('Hierarkisk databas för Python 3 baserad på HDF5 (utökning)',
  paras('PyTables är ett paket för att hantera hierarkiska datamängder och är utformat för att effektivt hantera mycket stora datamängder.',
   'Det bygger på HDF5-biblioteket och NumPy-paketet. Det har ett objektorienterat gränssnitt som tillsammans med C-utökningar för prestandakritiska delar av koden, genererade med Cython, gör det snabbt och mycket lätt att använda för att interaktivt spara och hämta mycket stora datamängder. PyTables optimerar minnes- och diskutnyttjandet så att data tar betydligt mindre plats, mellan 3 och 5 gånger mindre och ännu mindre om data kan komprimeras, än med exempelvis relationsdatabaser eller objektorienterade databaser.',
   'Sammansatta typer (poster) kan användas helt från Python utan att du behöver använda C.',
   'Tabellerna kan både utökas och komprimeras.',
   'I/O buffras, vilket ger snabb in- och utmatning, särskilt med stora tabeller.',
   'Det är enkelt att välja data genom att använda iteratorer över rader i tabeller. Utökad skivning stöds.',
   'Det stöder hela uppsättningen NumPy-objekt.',
   'Det här paketet innehåller utökningen byggd för Pythons version 3.')),
 'gpart':('Gissa en dators partitionstabell och hitta förlorade partitioner',
  paras('Gpart är ett verktyg som försöker återskapa den primära partitionstabellen på en PC-disk när tabellen i sektor 0 är skadad, felaktig eller borttagen.',
   'Det är också bra på att hitta och lista typer, positioner och storlekar för partitioner som tagits bort av misstag, både primära och logiska. Det ger dig den information du behöver för att återskapa dem manuellt med exempelvis fdisk, cfdisk eller sfdisk.',
   'Den uppskattade tabellen kan också skrivas till en fil eller direkt till en diskenhet om du är övertygad om att den är helt korrekt.',
   'Följande filsystems- eller partitionstyper stöds för identifiering:')+
  '\n .\n'+bullets(['BeOS-filsystem','BtrFS-filsystem','Disklabel-systemet för delpartitioner i FreeBSD/NetBSD/386BSD på Intel-plattformar',
   'Linux andra utökade filsystem (Ext2)','MS-DOS FAT12-, FAT16- och FAT32-filsystem',
   'IBM OS/2 High Performance File System','Fysiska Linux LVM- och LVM2-volymer',
   'Linux-sväxlingspartitioner (version 0 och 1)','Minix-filsystem','MS Windows NT/2000-filsystem',
   'QNX 4.x-filsystem','Reiser-filsystemet (version 3.5.X, X > 11)',
   'Sun Solaris på Intel-plattformar använder ett delpartitionssystem på PC-diskar som liknar BSD:s disketiketter',
   'Silicon Graphics journalförda filsystem för Linux'],'*')+
  '\n .\n'+wrap('Gpart är användbart vid dataåterställning och forensiska undersökningar.')),
}

# Preserve the source's single feature-list paragraph.
_short, _long = REVIEW['python3-tables-lib']
_parts = _long.split('\n .\n')
assert len(_parts) == 8
_features = [' '.join(p.split()) for p in _parts[2:7]]
REVIEW['python3-tables-lib'] = (_short, '\n .\n'.join(
    [_parts[0], _parts[1], bullets(_features, '*'), _parts[7]]))
