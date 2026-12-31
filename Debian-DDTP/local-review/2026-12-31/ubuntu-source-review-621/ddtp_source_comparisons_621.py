"""Contextual Swedish translations of cached Debian descriptions."""
from ddtp_source_comparisons_446 import wrap, bullets
P='\n .\n'
REVIEW={
'ruby-liquid':('Ruby-bibliotek för att rendera säker HTML och säkra e-postmallar',
 wrap('Liquid är en säker mallmotor för slutanvändare som inte evaluerar kod. Den har enkel märkning, ger vackra resultat och kan användas för att formge såväl e-post som HTML.')+P+
 wrap('Det utvecklades för användning i webbprogram med Ruby on Rails och integreras sömlöst som insticksmodul, men fungerar också utmärkt som fristående bibliotek.')),
'ruby-mercenary':('Lättviktigt och flexibelt bibliotek för kommandoradsprogram i Ruby',
 wrap('Mercenary är ett lättviktigt och flexibelt bibliotek för att skriva kommandoradsprogram i Ruby.')),
'ruby-pathutil':('Snabbare implementation av Pathname i ren Ruby med extra funktioner',
 wrap('Pathutil försöker vara en snabbare implementation av Pathname i ren Ruby. Det uppstod ur ett behov av att åtgärda grundläggande problem med Pathname, som känslighet för åsidosättningar av join, behov av automatisk kodning och normalisering (för exempelvis Jekyll) samt möjligheten att utföra andra säkra operationer i inkapslad form, som att kopiera filer och mappar med symboliska länkar endast om de härstammar från den angivna rotkatalogen.')),
'ruby-progressbar':('Bibliotek för förloppsindikatorer i text för Ruby',
 wrap('Ruby/ProgressBar är ett bibliotek för förloppsindikatorer i text för Ruby. Det kan visa förloppet i procent, staplar i olika format, förfluten tid och beräknad återstående tid.')),
'ruby-terminal-table':('Enkelt ASCII-tabellbibliotek med många funktioner',
 wrap('Det här paketet innehåller en snabb och enkel generator för ASCII-tabeller med många funktioner, skriven i Ruby.')),
'sdcv':('StarDict för konsolen',
 wrap('sdcv är ett enkelt textbaserat verktyg för att arbeta med ordböcker i StarDicts format.')+P+
 wrap('Det stöder interaktion på kommandoraden såväl som interaktivt läge med readline.')),
'spampd':('SMTP/LMTP-proxydemon baserad på SpamAssassin',
 wrap('spampd är en SMTP/LMTP-server som är avsedd att kopplas in i en MTA:s bearbetningskedja (till exempel som innehållsfilter). Den är skriven i Perl och använder ramverket Net::Server. Den är avsedd att filtrera skräppost på systemnivå (vanligen för alla användare). Om du förlitar dig på användarspecifik konfiguration eller användarspecifika Bayes-databaser passar spampd inte för dig.')+P+
 wrap('Den främsta fördelen med spampd jämfört med vanlig SpamAssassin (både direkt och via spamd) är att den inte behöver läsa in alla nödvändiga Perl-moduler vid varje anrop eller starta ett C-program för varje meddelande den tar emot. Jämfört med att använda spamc/spamd kan spampd vanligtvis ge en prestandaökning på 25 % med enbart lokala tester.')+P+
 wrap('Fördelen med spampd jämfört med amavisd-new är att den använder SpamAssassins ursprungliga huvudtaggar, som är mer utförliga än de taggar som amavisd-new tillhandahåller. Det gör det enklare att filtrera i e-postklienten och finjustera SpamAssassin.')),
'tcplay':('Implementation av TrueCrypt och VeraCrypt baserad på dm-crypt',
 wrap('tcplay är en fri (BSD-licensierad), stabil och i stort sett fullfjädrad implementation av TrueCrypt (inklusive flera nyckelfiler, chifferserier osv.).')+P+
 wrap('Den här implementationen stöder mappning (öppning) av både systemvolymer och vanliga TrueCrypt-volymer samt öppning av dolda volymer och öppning av en yttre volym medan en dold volym skyddas. Det finns också stöd för att skapa volymer, inklusive dolda volymer osv.')+P+
 wrap('Eftersom tcplay använder dm-crypt utnyttjar det allt tillgängligt hårdvarustöd för kryptering och dekryptering när volymen har mappats.')+P+
 wrap('Det här paketet innehåller den körbara filen tcplay, som kan skapa, fråga efter, mappa och hantera TrueCrypt- och VeraCrypt-volymer.')),
'texmacs-texmf':('Vetenskaplig WYSIWYG-textredigerare med TeX-typsnitt – TeXMF',
 wrap('GNU TeXmacs är en fri vetenskaplig textredigerare som inspirerats av både typsättningsprogrammet TeX och redigeraren GNU Emacs.')+P+
 wrap('Redigeraren låter dig skriva strukturerade dokument via ett användarvänligt WYSIWYG-gränssnitt (what-you-see-is-what-you-get). Användaren kan skapa nya stilar. Programmet implementerar högkvalitativa typsättningsalgoritmer och TeX-typsnitt som hjälper dig att skapa professionellt utformade dokument.')+P+
 wrap('Den höga typsättningskvaliteten gäller även automatiskt genererade formler, vilket gör TeXmacs lämpligt som gränssnitt för datoralgebrasystem (CAS), till exempel SageMath, Maxima och PARI/GP. TeXmacs stöder också utökningsspråket Guile/Scheme, så att du kan anpassa gränssnittet och skriva egna tillägg till redigeraren.')+P+
 wrap('Det här paketet tillhandahåller TeXMF-relaterat material.')),
'tzdata-legacy':('Tidszonsdata för TAI minus tio sekunder',
 wrap('Det här paketet innehåller data som krävs för att implementera standardiserad lokal tid för många representativa platser runt om i världen. Det uppdateras regelbundet för att återspegla ändringar som politiska organ gör av tidszonsgränser, UTC-avvikelser och regler för sommartid.')+P+
 wrap('Det här paketet innehåller tidszoner räknade i internationell atomtid med ett avdrag på 10 sekunder (TAI-10s) i /usr/share/zoneinfo/right. Detta är den nuvarande rekommenderade inställningen från IBM för maskinvaruklockor i IBMs stordatorer, som använde GMT fram till införandet av UTC 1972 då TAI låg 10 sekunder före UTC. IBM övergick till klockor som går i atomtidens takt och införde avdraget på 10 sekunder för att undvika ett tidsbrott.')+P+
 wrap('Det här paketet innehåller också äldre symboliska länkar för tidszoner som inte följer den nuvarande regeln att använda geografisk region (kontinent eller ocean) och stadsnamn.')+P+wrap('Du behöver inte det här paketet om du är osäker.')),
}
