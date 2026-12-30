"""Locally compared file, desktop, numerical and recording-tool descriptions."""
from ddtp_source_comparisons_446 import wrap,paras,bullets

REVIEW={
 'r-cran-plm':('GNU R-skattare och tester för ekonometriska paneldata',
  wrap('Det här R-paketet gör det enkelt att skatta linjära panelmodeller. Det innehåller funktioner för att skatta många olika modeller och göra robust inferens.')+
  '\n .\n'+wrap('De viktigaste funktionerna för modellskattning är:')+'\n'+bullets([
   'plm: skattare för paneldata med lm på transformerade data',
   'pgmm: skattning med generaliserad momentmetod (GMM) för paneldata',
   'pvcm: modeller med varierande koefficienter för paneldata',
   'pmg: skattare för medelgrupper (MG), avmedelvärdesbildad MG och gemensamma korrelerade effekter (CCEMG)'],'-')+
  '\n .\n'+wrap('Utöver funktionerna för modellskattning erbjuder paketet flera funktioner för statistiska tester av paneldata och panelmodeller.')+
  '\n .\n'+wrap('Det finns också flera funktioner för (robusta) varians-kovariansmatriser. Paketet innehåller dessutom datamängder för att demonstrera funktionerna och återskapa vissa resultat från läroböcker och artiklar.')),
 'nnn':('Fri, snabb och lättanvänd filhanterare',
  wrap('nnn är en förgrening av noice, en mycket snabb och lättviktig terminalfilhanterare med enkla kortkommandon för navigering, filöppning och körning av uppgifter.')+
  '\n .\n'+wrap('Ytterligare funktioner i nnn:')+'\n'+bullets([
   'Visa detaljer om den valda filen (stat, file)',
   'Analysera diskutrymme inom samma filsystem utan att följa symboliska länkar',
   'Visa kataloger först, även vid sortering','Sortera numeriska namn i numerisk ordning',
   'Lista alfabetiskt utan skillnad mellan stora och små bokstäver, i stället för att visa stora bokstäver först',
   'Tangenten - går till den senast besökta katalogen',
   'Gå runt vid den första och sista posten i en katalog',
   'Ingen navigeringsbegränsning med relativa sökvägar',
   'Sortera poster efter filstorlek, störst först','Kortkommando för att kopiera filnamnet'],'-')),
 'r-cran-desolve':('Lösare för begynnelsevärdesproblem för differentialekvationer (ODE, DAE, DDE)',
  wrap('Funktionerna löser begynnelsevärdesproblem för system av ordinära differentialekvationer av första ordningen (ODE), partiella differentialekvationer (PDE), differentialalgebraiska ekvationer (DAE) och fördröjda differentialekvationer. De ger ett gränssnitt till FORTRAN-funktionerna lsoda, lsodar, lsode och lsodes i samlingen ODEPACK, till FORTRAN-funktionerna dvode, zvode och daspk samt till en C-implementation av lösare i Runge-Kutta-familjen med fasta eller variabla tidssteg.')+
  '\n .\n'+wrap('Paketet innehåller rutiner för att lösa ODE som härrör från 1-D-, 2-D- och 3-D-PDE vilka omvandlats till ODE med numeriska differenser.')),
 'python3-numcodecs':('Kodekar för buffertkomprimering och omvandling för Python',
  wrap('Numcodecs är ett Python-paket med kodekar för att komprimera och omvandla buffertar vid datalagring och kommunikation. De omfattar:')+
  '\n .\n'+bullets(['Komprimeringskodekar, exempelvis Zlib, BZ2, LZMA och Blosc.',
   'Filter före komprimering, exempelvis Delta, Quantize, FixedScaleOffset, PackBits och Categorize.',
   'Integritetskontroller, exempelvis CRC32 och Adler32.'],'-')+'\n .\n'+
  wrap('Alla kodekar implementerar samma API, vilket gör att de kan kombineras i bearbetningskedjor på olika sätt.')),
 'python3-identify':('Bibliotek för filidentifiering för Python',
  wrap('Identify är en Python-modul som hämtar information om filer, exempelvis:')+'\n .\n'+bullets([
   'Filtyp (fil, symbolisk länk, katalog)','Läge (är filen körbar?)',
   'Filnamn (främst utifrån filändelsen)','Om filen är körbar läses shebang-raden och tolken identifieras'],'*')),
 'mate-tweak':('Finjusteringsverktyg för MATE-skrivbordet',
  paras('Konfigurerar vissa delar av MATE-skrivbordet som inte exponeras i MATE Control Centers miniprogram.',
        'Inställningar som kan hanteras via MATE Tweak:')+'\n'+bullets([
   'Visa eller dölj standardskrivbordsikoner',
   'Finjustera panelen (ikonernas synlighet i menyer och på knappar, ikonstorlek, knappetiketter, snabbmenyer med mera)',
   'Finjustera fönsterhanteraren'],'-')),
 'vokoscreen-ng':('Lättanvänt verktyg för skärminspelning',
  paras('vokoscreenNG är ett kraftfullt verktyg på många språk för att spela in skärmen, ett område eller ett fönster. Ljud från flera källor kan spelas in. Med det inbyggda kamerastödet kan du göra videon mer personlig. Andra verktyg som systembrickan, förstoringsglaset, nedräkning, timer, Showclick och stöd för Halo hjälper dig vid inspelningen.',
   'Det går att spela in video från datorskärmar, webbkameror, externa kameror med mera. Det grafiska verktyget kan skapa utbildningsvideor, liveinspelningar av webbläsarnavigering, installationshandledningar, inspela videokonferenser och liknande. Du kan spela in enbart video eller video med ljud.',
   'Programmet kan spara filer i vissa format och använda vissa kodekar för video och ljud:')+
  '\n .\n'+bullets(['Video: x264, openh264, H.264 (Intel GPU), MPEG-2 (Intel GPU) och VP8.',
   'Ljud: vorbis, flac, opus, mp3 och aac.','Filformat: mkv, webm, avi, mp4 och mov.'],'-')+
  '\n .\n'+wrap('Obs! För närvarande är openh264 och acc inte tillgängliga i Debian.')+
  '\n .\n'+wrap('vokoscreenNG är en modern fullständig ersättare för vokoscreen, båda skrivna av Volker Kohaupt. Den viktigaste skillnaden är att vokoscreen bygger på ffmpeg, medan vokoscreenNG har skrivits om från grunden och bygger på GStreamer.')),
}

# Preserve the source's paragraph and identifier boundaries.
_s, _l = REVIEW['r-cran-desolve']
REVIEW['r-cran-desolve'] = (_s, _l.replace('\n .\n', ' '))
_s, _l = REVIEW['mate-tweak']
REVIEW['mate-tweak'] = (_s, _l.replace('\n  - Visa', '\n .\n  - Visa'))
_s, _l = REVIEW['vokoscreen-ng']
REVIEW['vokoscreen-ng'] = (_s, _l.replace('Obs! För närvarande', 'NOTE: För närvarande'))
_s, _l = REVIEW['r-cran-desolve']
REVIEW['r-cran-desolve'] = (_s, wrap(' '.join(_l.split())))
