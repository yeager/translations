"""Contextual comparisons against cached Debian descriptions."""
from ddtp_source_comparisons_446 import wrap, bullets
P='\n .\n'
REVIEW={
'fonts-farsiweb':('Fria TrueType-typsnitt för persiska',
 wrap('Paketet tillhandahåller en standarduppsättning persiska Unicode-typsnitt (farsi), däribland Titr, Nazli, Nazli Bold och Homa.')),
'fonts-pc':('TrueType-konverteringar av PC ROM-typsnitt',
 wrap('Dessa typsnitt kom från versioner av IBM PC och dess kloner under DOS-eran (1981–1994), där de var inbäddade i ROM och användes i textlägen. De tillhandahålls i en form som kan användas av moderna visningsbibliotek. Teckentäckningen har tagits fram genom att kombinera många regionalt sålda språkversioner, med ytterligare tecken som förväntas finnas i dag ritade i respektive typsnitts stil.')+P+
 wrap('Det här paketet innehåller typsnitt från de mest använda maskinerna. Installera fonts-pc-extra för mer ovanliga varianter.')),
'fonts-samyak-mlym':('Samyak, TrueType-typsnitt för malayalam',
 wrap('Det här paketet tillhandahåller Samyak, ett TrueType-typsnitt för språket malayalam (ml), som främst används i den indiska delstaten Kerala.')),
'fonts-smc-raghumalayalamsans':('RaghuMalayalamSans, typsnitt för malayalam',
 wrap('Det här paketet tillhandahåller typsnittet RaghuMalayalamSans för malayalamskrift, som främst används i delstaten Kerala. Typsnittet utvecklas av SMC-gemenskapen.')),
'ibacm':('InfiniBand Communication Manager Assistant (ACM)',
 wrap('IB ACM implementerar och tillhandahåller ett ramverk för namn-, adress- och vägupplösning över InfiniBand. Det är avsett att hantera skalbarhetsproblem vid anslutningsetablering när MPI-program körs på stora kluster. IB ACM tillhandahåller information som behövs för att etablera en anslutning men implementerar inte CM-protokollet. En huvudsaklig användare av ibacm-tjänsten är biblioteket librdmacm.')),
'ihungarian':('Ungersk ordlista för ispell',
 wrap('Det här är den ungerska ordlistan för ispell, skapad av NEMETH Laszlo.')),
'javahelper':('Hjälpskript för paketering av Java-program',
 wrap('Javahelper innehåller flera skript som hjälper till att paketera Java-program.')+P+
 wrap('jh_depends söker i jar-filer för att hitta de paket som de beror på, på samma sätt som dh_shlibdeps. Det lägger också till beroenden av jarwrapper för paket med körbara jar-filer.')+P+
 wrap('jh_classpath registrerar classpath-beroenden för varje jar-fil så att de automatiskt kan läsas in när filen används av andra program.')+P+
 wrap('jh_manifest uppdaterar manifestet i jar-filer enligt en angiven specifikation så att de resulterande filerna fungerar med paket som stöder jarwrapper.')+P+
 wrap('jh_exec söker efter symboliska länkar till jar-filer som ska vara körbara och gör dem körbara.')+P+
 wrap('jh_build bygger jar-filer av Java-filer åt dig.')+P+
 wrap('jh_installlibs installerar bibliotekens jar-filer på rätt platser.')+P+
 wrap('jh_makepkg genererar en mall för ett Java-paket för Debian åt dig.')+P+
 wrap('jh_installeclipse installerar funktioner och insticksprogram som byggts med pde-build.')+P+
 wrap('jh_setupenvironment förbereder en separat byggmiljö för Eclipse-byggen.')+P+
 wrap('jh_generateorbitdir skapar och fyller en orbit-katalog för Eclipse-byggen.')+P+
 wrap('jh_compilefeatures kompilerar Eclipse-funktioner baserat på funktions-id:n.')+P+
 wrap('/usr/share/javahelper/java-vars.mk tillhandahåller ett urval användbara variabler, exempelvis olika JVM-sökvägar och JVM-namnet för arkitekturen.')+P+
 wrap('/usr/share/javahelper/java-arch.sh konverterar Debian-arkitekturnamn till Java-namn för att hitta libjvm.so i byggsystem som inte använder make.')+P+
 wrap('Javahelper tillhandahåller dh-makron så att det kan användas med detta paketbyggsystem.')+P+
 wrap('Observera att vissa Eclipse-hjälpverktyg beror på paket som inte hämtas som standard, ungefär som med devscripts. Du hittar dessa skript i Suggests.')),
'libapache2-mod-ldap-userdir':('Apache-modul som tillhandahåller UserDir-uppslagning via LDAP',
 wrap('Den här modulen implementerar UserDir-kataloguppslagning (~/public_html/) med hjälp av data från en LDAP-katalog.')+P+
 wrap('Det här paketet tillhandahåller modulen för Apache 2-servern.')),
'libatomic-ops-dev':('Bibliotek för atomära operationer (utvecklingsfiler)',
 wrap('Libatomic-ops implementerar en stor samling operationer som var och en kombinerar en valfri atomär minnesoperation med en minnesbarriär. Det implementerar också tillhörande makron för funktionstestning som avgör om en viss operation är tillgänglig på målmaskinvaran, direkt eller genom syntes. Libatomic-ops försöker ersätta olika befintliga filer med liknande mål, eftersom de vanligen inte hanterar skillnader i minnesbarriärernas utformning tillräckligt generellt.')+P+
 wrap('Det här paketet tillhandahåller huvudfiler och dokumentation som utvecklare behöver.')),
'libcrypt-random-source-perl':('Hämta svaga eller starka slumpdata från utbytbara källor',
 wrap('Crypt::Random::Source tillhandahåller implementationer för ett antal byteorienterade källor till slumpdata.')),
'libcss-squish-perl':('Modul för att sammanfoga många CSS-filer till en stor fil',
 wrap('CSS::Squish är en Perl-modul som tar en lista med CSS-filer och sammanfogar dem enligt CSS 2.1-specifikationen, med hänsyn till alla giltiga @import-satser i filerna. Mediespecifika @import-satser hanteras genom att den inkluderade filen placeras i en @media-regel.')+P+
 wrap('Framtida versioner kan innehålla metoder för att komprimera blanktecken och andra delar av själva CSS-koden, men den funktionen stöds ännu inte.')),
'libemail-address-list-perl':('Tolkning av adresslistor som ligger nära RFC-standarden',
 wrap('Email::Address::List tillhandahåller en tolk för e-posthuvudfälten From, To, Cc, Bcc, Reply-To, Sender och tidigare varianter med prefixet Resent- (exempelvis Resent-From).')),
}
