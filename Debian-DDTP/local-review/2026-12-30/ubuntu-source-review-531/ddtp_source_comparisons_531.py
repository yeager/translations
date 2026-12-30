"""Contextual comparisons against cached Debian descriptions."""
from ddtp_source_comparisons_446 import wrap,bullets
P='\n .\n'
REVIEW={
'libafflib0t64':('Bibliotek för Advanced Forensic Format',
 wrap('Advanced Forensic Format (AFF) är ett format för lagring av datorforensisk information på disk. Viktiga egenskaper hos AFF är:')+P+
 bullets(['AFF låter dig lagra både datorforensiska data och tillhörande metadata i en eller flera filer.','AFF tillåter digital signering av filer för spårbar beviskedja och långsiktig filintegritet.','AFF låter dig lagra forensiska diskavbilder krypterade och dekryptera dem vid bearbetning. Det gör att diskavbilder med integritetskänsligt material kan lagras på internet.'])),
'libamdhip64-dev':('HIP-körmiljö för AMD-grafikkretsar, headerfiler',
 wrap('Biblioteket libamdhip64 tillhandahåller implementationen av körmiljön Heterogeneous Interface for Portability (HIP) för AMD-grafikkretsar (GPU). Det är ett grundläggande bibliotek som används av nästan alla HIP-program, däribland många högre nivåer av ROCm-beräkningsstacken för grafikkretsar, såsom rocRAND, rocBLAS, rocFFT och rocSPARSE.')+P+
 wrap('Headerfilerna för HIP-körmiljön kan användas för att bygga program för antingen AMD- eller NVIDIA-grafikkretsar beroende på vilken HIP-plattform som definieras. Vid bygge för AMD implementeras HIP-körmiljöns funktioner av biblioteket libamdhip64, medan de vid bygge för NVIDIA definieras som omslag i enbart headerfiler kring CUDA-körmiljöns funktioner.')+P+
 wrap('Det här paketet tillhandahåller headerfiler för HIP-körmiljön.')),
'libapache2-mod-encoding':('Apache2-modul för samverkan med icke-ASCII-filnamn',
 wrap('Den här modulen förbättrar samverkan för filnamn som inte är ASCII i Apache och mod_dav.')+P+
 wrap('Det verkar som att många WebDAV-klienter skickar filnamn i plattformens lokala kodning. Men eftersom mod_dav förväntar sig att allt, även HTTP-begärans rad, är i UTF-8 uppstår ett samverkansproblem.')+P+
 wrap('Enligt den ursprungliga författaren är detta en framtida fråga för en specifikation (RFC?) som standardiserar kodningen i HTTP-begärans rad och HTTP-huvuden. Men livet skulle vara mycket enklare om mod_dav och andra redan i dag (TODAY) kunde hantera olika kodningar som klienterna skickar. Det är precis vad den här modulen gör.')),
'libcrypt-blowfish-perl':('Blowfish-kryptografi för Perl',
 wrap('Det här är Crypt::Blowfish, en XS-baserad implementation av den kryptografiska algoritmen Blowfish som utformades av Bruce Schneier. Den är utformad för att dra full nytta av Crypt::CBC när så önskas. Blowfish-nycklar kan vara upp till 448 bitar (56 byte) långa.')),
'libdbix-introspector-perl':('Modul för att identifiera vilken databas koden är ansluten till',
 wrap('DBIx::Introspector är en modul som brutits ut ur DBIx::Class kod för databasidentifiering. Det mesta av den kod som behöver identifiera vilken databas den är ansluten till förutsätter en entydig koppling mellan databasdrivrutiner och databasmotorer. Tyvärr är verkligheten sällan så enkel. DBD::ODBC används exempelvis vanligen för anslutning till SQL Server, men ODBC kan användas för anslutning till PostgreSQL, MySQL och Oracle. Dessutom är ODBC det vanligaste sättet att ansluta till SQL Server, men det enda är det inte eftersom DBD::ADO också kan användas.')+P+
 wrap('DBIx::Introspector kan identifiera rätt databas eftersom det brutits ut ur en komplex, fungerande kodbas. Dessutom har det skrivits för att vara mycket utbyggbart. Om du behöver identifiera vilken version av en viss databas du är ansluten till är det därför inte svårt.')),
'libjackson2-dataformat-xml-java':('Snabbt och kraftfullt JSON-bibliotek för Java, XML-format',
 wrap('Ett datatillägg till Jackson som ger alternativt stöd för att serialisera POJO (Plain Old Java Objects) som XML och deserialisera XML till POJO. Stödet implementerades ovanpå Stax-API:et (javax.xml.stream) genom att implementera typer från Jacksons centrala Streaming API som JsonGenerator, JsonParser och JsonFactory.')),
'libmoox-singleton-perl':('Modul för att göra en Moo-klass till en singleton',
 wrap('Moox::Singleton är en Role::Tiny-roll som tillhandahåller metoden ”instance” och gör objekt till singletons.')+P+
 wrap('NOTE: Efterföljande anrop till ”instance” returnerar singleton-instansen och ignorerar alla argument. Det skiljer sig från MooseX::Singleton som inte tillåter några argument.')),
'libmousex-strictconstructor-perl':('Mouse-tillägg som låter objektkonstruktorer avbryta vid okända attribut',
 wrap('Att bara läsa in MouseX::StrictConstructor i ditt Perl-paket gör konstruktorn ”strikt”. Om konstruktorn anropas med ett attributargument som klassen inte deklarerar avbryts anropet. Det är ett bra sätt att fånga små skrivfel.')),
}
