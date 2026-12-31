"""Contextual comparisons against cached Debian descriptions."""
from ddtp_source_comparisons_446 import wrap, bullets
P='\n .\n'
REVIEW={
'slurm':('Nätverksgränssnittsövervakare i realtid',
 wrap('Slurm har följande funktioner:')+'\n'+bullets([
 'Trafikstatistik i realtid uppdelad på inkommande och utgående trafik',
 'Valfri kombinerad vy','Kan övervaka alla slags nätverksgränssnitt',
 'Visar detaljerad statistik om gränssnittet','Utseendet kan anpassas med teman'],'*')),
 'talk':('Chatta med en annan användare',
 wrap('Talk är ett visuellt kommunikationsprogram som kopierar rader från din terminal till en annan användares terminal.')+P+
 wrap('För att kunna prata lokalt behöver du installera paketet talkd.')),
'aspell-cy':('Walesisk ordlista för GNU Aspell',
 wrap('Det här paketet innehåller alla filer som behövs för att lägga till stöd för kymriska i GNU Aspells stavningskontroll.')),
'biometric-driver-community-multidevice':('Drivrutiner för biometrisk autentisering för flera enheter',
 wrap('Gemenskapsutvecklade drivrutiner för flera enheter för biometrisk autentisering. Drivrutinerna använder libfprint för biometrisk identifiering.')+P+
 wrap('Det här paketet stöder följande enheter:')+'\n'+
 wrap('upekts, uru4000, aes4000, aes2501, upektc, aes1610, fdu2000, vcom5s, upeksonly, vfs101, vfs301, aes2550, aes1660, aes2660, aes3500, upektc_img, etes603, vfs5011, vfs0050, elan.')),
'brightd':('Demon som reglerar LCD-skärmars ljusstyrka dynamiskt',
 wrap('Idén kommer från hur Mac-datorer fungerar. Om användaren är inaktiv en viss tid tonas skärmen automatiskt ned. Demonprogrammet är utformat för IBM/Lenovo ThinkPad men fungerar med alla skärmar som kan styras via /sys/class/backlight/.')),
'chkboot':('Upptäcker skadliga ändringar i startfiler',
 wrap('chkboot är en uppsättning skript som visar en avisering i konsolen eller det grafiska gränssnittet när startfiler har manipulerats.')+P+
 wrap('Verktyget är avsett för krypterade diskar. För att operativsystemet ska kunna starta måste delar av startprocessen vara okrypterade. chkboot kontrollerar att dessa filer inte har ändrats mellan omstarter.')+P+
 wrap('Eftersom skripten och de data de skapar lagras på diskens krypterade del upptäcks alla försök att ändra startpartitionen mellan omstarter.')+P+
 wrap('Observera att verktyget inte är effektivt mot rootkit som döljer alla ändringar av startfiler eller hindrar chkboot från att fungera korrekt.')),
'claws-mail-vcalendar-plugin':('Insticksmodul för vCalendar-meddelanden i Claws Mail',
 wrap('vCalendar-insticksmodulen för Claws Mail hanterar vCalendar-meddelanden (mötesdelen av vCalendar-formatet). Den visar sådana e-postmeddelanden i ett lättläst format, låter dig skapa och skicka möten och skapar en virtuell mapp med möten som du skickat eller tagit emot.')+P+
 wrap('Funktionaliteten liknar den som Evolution tillhandahåller för dessa meddelanden.')),
'cubicsdr':('Mjukvarudefinierad radiomottagare',
 wrap('CubicSDR är ett plattformsoberoende program för mjukvarudefinierad radio som låter dig navigera i radiospektrumet och demodulera signaler du hittar. Det innehåller för närvarande flera vanliga analoga demoduleringsmetoder som AM och FM och kommer att få stöd för digitala lägen.')+P+
 wrap('CubicSDR använder SoapySDR för åtkomst till SDR-hårdvara och stöder därmed all hårdvara som det finns en SoapySDR-modul för.')),
'electric-fence':('Felsökningsverktyg för malloc(3)',
 wrap('Electric Fence är en felsökare som använder maskinvarustöd för virtuellt minne för att upptäcka ogiltiga minnesåtkomster. Den kan upptäcka två vanliga programmeringsfel, programvara som går utanför gränserna för ett minnesområde allokerat med malloc() och programvara som kommer åt ett minnesområde som frigjorts med free().')+P+
 wrap('Till skillnad från andra felsökare för malloc() upptäcker Electric Fence både läsningar och skrivningar och stannar vid och anger den exakta instruktion som orsakar felet. Det är dock inte lika grundligt som Purify.')+P+
 wrap('För att felsöka ett program måste det länkas med Electric Fences bibliotek eller använda dynamisk länkning. README.Debian förklarar detta i detalj.')),
'elpa-yasnippet':('Mallsystem för Emacs',
 wrap('YASnippet (yet another snippet extension for Emacs) är ett mallsystem för Emacs. Det låter dig skriva en förkortning och automatiskt expandera den till funktionsmallar.')+P+
 wrap('Språkmallar ingår för C, C++, C#, Perl, Python, Ruby, SQL, LaTeX, HTML, CSS med flera.')),
'erlang-diameter':('Erlang/OTP-implementation av protokollet i RFC 6733',
 wrap('Gränssnitt med vilket en användare skapar en tjänst som skickar och tar emot meddelanden med Diameter-protokollet enligt RFC 6733.')),
'erlang-odbc':('Erlang/OTP-gränssnitt till SQL-databaser',
 wrap('Erlangs ODBC-program tillhandahåller ett gränssnitt för åtkomst till relationella SQL-databaser från Erlang.')),
}
