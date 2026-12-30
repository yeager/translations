"""Contextual comparisons against cached Debian descriptions."""
from ddtp_source_comparisons_446 import wrap, bullets
P='\n .\n'
REVIEW={
'aspell-ga':('Irländsk ordlista (Gaeilge) för GNU Aspell',
 wrap('Det här paketet innehåller alla filer som behövs för att lägga till stöd för iriska (Gaeilge) i GNU Aspells stavningskontroll.')),
'aspell-he':('Hebreisk ordlista för aspell',
 wrap('Det här paketet innehåller alla filer som behövs för att lägga till stöd för hebreiska i aspells stavningskontroll.')),
'b3sum':('Kommandoradsverktyg för att beräkna BLAKE3-hashvärden',
 wrap('Liknar md5sum och sha256sum.')+P+wrap('BLAKE3 är en kryptografisk hashfunktion som är mycket snabbare än MD5, SHA-1, SHA-2, SHA-3 och BLAKE2, som till skillnad från MD5 och SHA-1 även är säker mot längdförlängning och till skillnad från SHA-2 är mycket lätt att parallellisera.')),
'claws-mail-address-keeper':('Adresslagringsinsticksmodul för Claws Mail',
 wrap('Den här insticksmodulen gör det möjligt att spara utgående adresser i en angiven mapp i adressboken. Adresser sparas bara om de saknas i adressboken för att undvika oönskade dubbletter.')+P+
 wrap('Det går också att välja vilka brevhuvudfält som genomsöks efter adresser, ett eller flera av ”To”, ”Cc” och ”Bcc”.')),
'dcm2niix':('Nyare konverterare från DICOM till NIfTI',
 wrap('dcm2niix är efterföljaren till dcm2nii, ett populärt verktyg för att konvertera bilder från de komplicerade format som skannertillverkare använder (DICOM, PAR/REC) till det enklare NIfTI-formatet som används av många vetenskapliga verktyg. Det fungerar för alla modaliteter (CT, MRI, PET, SPECT) och sekvenstyper.')),
'ddate':('Konvertera gregorianska datum till discordianska datum',
 wrap('Visar det discordianska datumet för ett angivet datum. Den discordianska kalendern blev populär genom trilogin ”Illuminatus!” av Robert Shea och Robert Anton Wilson.')),
'dysk':('Hämta information om monterade filsystem',
 wrap('Ett kommandoradsverktyg för att hämta information om filsystem, exempelvis typ, storlek och använt utrymme. Som df, fast bättre.')+P+
 wrap('Som standard visas informationen i en tabell som är lätt att läsa. Med dysk kan du filtrera filsystem efter kolumnvärden och exportera resultatet som JSON eller CSV.')+P+
 wrap('Tidigare känt som lfs.')),
'fonts-materialdesignicons-legacy':('Ikonfont från Material Design (äldre versioner 5 och 6)',
 wrap('Ikonfonten från gruppen Pictogrammers är en samling Material Design-ikoner som kan användas i många olika projekt. Det här paketet innehåller versionerna 5.9.55 och 6.9.96 av fonten i TTF- och WOFF2-format samt tillhörande CSS- och SCSS-filer.')+P+
 wrap('Alla varumärkesikoner har tagits bort från paketet på grund av licensproblem.')),
'fonts-smc-manjari':('Manjari-font för malayalamskrift',
 wrap('Det här paketet tillhandahåller fonten Manjari för malayalamskrift, som främst används i delstaten Kerala. Fonten utvecklas av SMC-gemenskapen.')),
'gcovr':('Hanterar sammanställning av täckningsinformation från gcov',
 wrap('Kommandot gcovr tillhandahåller ett verktyg för att köra kommandot gcov och sammanfatta resultat om kodtäckning. Kommandot är inspirerat av Python-paketet coverage.py, som tillhandahåller ett liknande verktyg i Python. gcovr kan också ses som ett kommandoradsalternativ till verktyget lcov, som kör gcov och skapar utdata i HTML.')),
'gengetopt':('Genererar en mall för main.c',
 wrap('gengetopt läser en fil med en gränssnittsbeskrivning och skriver en fil som innehåller en funktion för att tolka kommandoraden. gengetopt stöder långa och korta flaggor, 11 parametertyper (inklusive flag, int, double, string och function call) samt ett användningsmeddelande.')),
'gnome-video-trimmer':('Enkelt grafiskt program (GUI) för förlustfri klippning av videofiler',
 wrap('Video Trimmer är ett lättanvänt grafiskt program för att klippa videofiler. Det gör detta utan att koda om videon och undviker därmed all kvalitetsförlust i processen.')+P+
 wrap('Video Trimmer är ett GNOME Circle-program.')),
}
