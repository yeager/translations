"""Contextual Swedish translations of cached Debian descriptions."""
from ddtp_source_comparisons_446 import wrap, bullets
P='\n .\n'
REVIEW={
'fonts-adf-baskervald':('Baskervald-typsnitt från Arkandis Digital Foundry',
 wrap('Det här är typsnittet Baskervald från Arkandis Digital Foundry. Det är en antikvasamling avsedd att efterlikna det nya typsnittet Baskerville.')),
'fstl':('Visare för .stl-filer',
 wrap('fstl är en visare för .stl-filer som ofta används inom stereolitografi, snabb prototyptillverkning, 3D-utskrift och CAM.')+P+
 wrap('Det är optimerat för att snabbt läsa in och rendera modeller med mycket många polygoner.')),
'gir1.2-lightdm-1':('Typelib-fil för liblightdm-1',
 wrap('liblightdm tillhandahåller ett bibliotek för att bygga LightDM-inloggningsskärmar och program.')+P+
 wrap('Det här paketet kan användas av andra paket som använder GIRepository-formatet för att generera dynamiska bindningar för liblightdm.')),
'isag':('Interaktiv graf för systemaktivitet för sysstat',
 wrap('Det här paketet tillhandahåller kommandot isag, som grafiskt visar systemaktivitetsdata lagrade i binära loggar som skapats av sar (i paketet sysstat).')),
'kbibtex-data':('BibTeX-redigerare för KDE – gemensamma data',
 wrap('Ett program för att hantera bibliografidatabaser i BibTeX-format. KBibTeX kan användas fristående men också bäddas in i andra KDE-program (till exempel som bibliografiredigerare i Kile).')+P+
 wrap('KBibTeX kan söka i onlineresurser (till exempel Google Scholar) via anpassningsbara sök-URL:er. Det kan också importera fullständiga datamängder från NCBI PubMed. Det stöder taggning av referenser med nyckelord och hanterar referenser till lokala filer.')+P+
 wrap('BibTeX-filer kan exporteras till formaten HTML, XML, PDF, PS och RTF med ett antal citeringsstilar.')+P+
 wrap('Det här paketet innehåller gemensamma data som behövs av de körbara KBibTeX-programmen.')),
'ldc':('LLVM-kompilator för D',
 wrap('LDC är en portabel kompilator för programmeringsspråket D med moderna funktioner för optimering och kodgenerering.')+P+
 wrap('Det använder den officiella DMD-kompilatorns frontände för att stödja den senaste versionen av D och förlitar sig på LLVM:s kärnbibliotek för kodgenerering.')),
'libagg2t64':('Grafikverktygslådan AntiGrain Geometry – körningsfiler',
 wrap('Anti-Grain Geometry (AGG) är en allmän grafikverktygslåda helt skriven i standardiserad och plattformsoberoende C++. Den kan användas inom många områden av datorprogrammering där högkvalitativ 2D-grafik är en väsentlig del av projektet.')+P+
 wrap('Det här paketet innehåller körningsbibliotek för program som byggts med det delade biblioteket libagg.')),
'libapache2-mod-log-sql-mysql':('Lagra Apache-förfrågningsloggar med SQL – MySQL-gränssnitt',
 wrap('mod_log_sql är en loggningsmodul för Apache som loggar alla förfrågningar till en MySQL-databas.')+P+
 wrap('MySQL-gränssnittet.')),
'libapparmor-dev':('Utvecklingsbibliotek och huvudfiler för AppArmor',
 wrap('libapparmor-dev tillhandahåller utvecklingsbiblioteken och huvudfilerna som behövs för att länka mot libapparmor, samt manualsidor för bibliotekets funktioner.')),
'libbencode-perl':('Perl-modul för BitTorrents serialiseringsformat',
 wrap('Bencode implementerar BitTorrents serialiseringsformat bencode enligt beskrivningen på http://www.bittorrent.org/beps/bep_0003.html')+P+
 wrap('BitTorrent är ett protokoll för att distribuera filer. Det identifierar innehåll med URL:er och är utformat för att integreras sömlöst med webben.')),
'libcgi-session-serialize-yaml-perl':('YAML- och YAML::Syck-stöd för serialiserare i CGI::Session',
 wrap('CGI::Session::Serialize::yaml kan användas av CGI::Session för att serialisera sessionsdata. Det använder YAML eller den snabbare C-implementationen YAML::Syck om den är tillgänglig. YAML-serialiserare finns inte bara för Perl utan också för andra dynamiska språk, som PHP, Python och Ruby, så att lagra sessionsdata i det här formatet gör det enkelt att dela dem mellan olika språk.')+P+
 wrap('YAML är utformat för att vara lätt att tolka för människor såväl som andra programspråk. Det skapar ett format som är lättare att läsa än standardserialiserarens.')),
'libcrypt-x509-perl':('Tolka X.509-certifikat med Perl',
 wrap('Crypt::X509 är en Perl-modul för att tolka X.509-certifikat. Den tillhandahåller metoder för åtkomst till de flesta certifikatelement.')),
}
