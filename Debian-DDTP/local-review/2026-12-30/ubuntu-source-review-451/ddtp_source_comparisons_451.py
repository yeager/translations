"""Locally compared astronomy data, backup and desktop descriptions."""
from ddtp_source_comparisons_446 import wrap,paras,bullets

REVIEW={
 'python3-astropy-iers-data':('IERS-tabeller för jordrotation och skottsekunder för Astropy',
  '\n .\n'.join([
   wrap('Det här paketet tillhandahåller IERS-tabeller för jordrotation och skottsekunder åt paketet astropy.utils.iers.'),
   wrap('Följande IERS-dataprodukter ingår:'),
   bullets(['Bulletin A (IERS_A) uppdateras varje vecka och innehåller historiska data från 1973 samt prognosdata 1 år framåt. Det innehåller jordorienteringsparametrar för x/y-pol och UT1-UTC med tillhörande fel för varje dygn.'],'*'),
   bullets(['Bulletin B (IERS_B) uppdateras varje månad och innehåller data från 1962 fram till tidpunkten då det genereras. Filen innehåller jordens orientering i IERS-referenssystemet, inklusive universell tid, den jordfasta polens koordinater och himmelspolens avvikelser.'],'*'),
   wrap('Paketet tillhandahåller även data om skottsekunder.'),
   wrap('Obs! Paketet är för närvarande avsett att användas från Astropys kärnpaket och är inte avsett för direkt användning av användare.')
  ])),
 'snapraid':('Säkerhetskopieringsprogram för diskmatriser',
  paras('SnapRAID är ett säkerhetskopieringsprogram för diskmatriser. Det lagrar paritetsinformation för dina data och kan återställa dem efter upp till sex diskfel.',
        'SnapRAID är främst avsett för ett mediecenter i hemmet där det finns många stora filer som sällan ändras.',
        'Utöver möjligheten att återställa data efter diskfel har SnapRAID följande funktioner:')+
  '\n .\n'+bullets([
   'Du kan använda diskar som redan är fyllda med filer utan att formatera om dem. Du kommer åt dem som tidigare.',
   'Alla dina data hashberäknas för att säkerställa dataintegriteten och undvika oupptäckta dataskador.',
   'Om för många diskar har gått sönder för att en återställning ska vara möjlig förlorar du bara data på de trasiga diskarna. Alla data på de andra diskarna är säkra.',
   'Om du av misstag tar bort filer på en disk kan du återställa dem.',
   'Diskarna kan ha olika storlek.',
   'Du kan lägga till diskar när som helst.',
   'Programmet låser inte in dina data. Du kan sluta använda SnapRAID när som helst utan att formatera om eller flytta data.',
   'För att komma åt en fil behöver bara en enda disk snurra, vilket sparar ström och minskar ljudnivån.'],'*')+
  '\n .\n'+wrap('SnapRAID:s officiella webbplats är http://www.snapraid.it/')),
 'opam-installer':('Verktyg för installation och avinstallation av Opams .install-filer',
  paras('opam-installer är ett litet verktyg som ingår i Opam och kan tolka Opams .install-filer och utföra lämpliga åtgärder.',
        'OPAM står för OCaml PAckage Manager. Det är avsett för många olika användare och användningsfall och har följande särskilda funktioner:')+
  '\n'+bullets(['Avancerad hantering av beroenden, inklusive versionsvillkor, valfria beroenden och konflikter',
   'Flera förrådsbakänder – HTTP, rsync och git','Enkelt att skapa paket och förråd',
   'Möjlighet att växla mellan olika kompilatorversioner'],'*')),
 'fbreader':('E-boksläsare',
  paras('FBReader är en e-boksläsare.','Viktiga funktioner:')+'\n'+bullets([
   'Stöd för flera öppna e-boksformat – fb2, html, chm, plucker, palmdoc, ztxt, tcr (psion text), rtf, oeb, openreader, mobipocket utan DRM, vanlig text, epub och eReader',
   'Läser direkt från arkiv i tar-, zip-, gzip- och bzip2-format. Ett arkiv kan innehålla flera böcker.',
   'Stöd för en strukturerad vy över din e-bokssamling','Identifierar automatiskt teckenkodningar',
   'Skapar automatiskt en innehållsförteckning',
   'Kommer mellan körningar ihåg den senast öppnade boken och de senaste läspositionerna i alla öppna böcker',
   'Automatisk avstavning, med mönster för flera språk',
   'Söker efter och hämtar böcker från www.feedbooks.com och www.litres.ru',
   'Delvis stöd för CSS i epub-filer'],'*')),
 'libjsonparser1.1':('JSON-tolk med mycket litet resursavtryck, skriven i portabel ANSI C',
  wrap('Det här är en JSON-tolk med mycket litet resursavtryck, skriven i portabel ANSI C. Funktionerna omfattar:')+'\n'+bullets([
   'BSD-licensierad utan beroenden. Lägg bara in C-filen i ditt projekt.',
   'Använder aldrig rekursion eller allokerar mer minne än nödvändigt.',
   'Mycket enkelt API med bekväma operatorer för C++'],'*')),
 'qdirstat':('Katalogstatistik med Qt',
  paras('QDirStat är ett grafiskt program som visar vart diskutrymmet har tagit vägen och hjälper dig att frigöra det.',
        'QDirStat har flera nya funktioner jämfört med KDirStat, bland annat:')+'\n'+bullets([
   'Flerval i både trädet och trädkartan.',
   'Obegränsat antal användardefinierade rensningsåtgärder.',
   'Visar fel från rensningsåtgärder korrekt, tillsammans med deras utdata om så önskas.',
   'Filkategorier (MIME-typer) och deras färger i trädkartan kan nu konfigureras.',
   'Det är enkelt att konfigurera undantagsregler för kataloger.',
   'Oberoende av skrivbordsmiljö och förlitar sig inte längre på KDE eller någon annan specifik miljö.'],'*')),
 'bpytop':('Resursövervakare som visar användning och statistik',
  wrap('En resursövervakare som visar användning och statistik för processor, minne, diskar, nätverk och processer. bpytop har:')+'\n'+bullets([
   'Ett lättanvänt, spelinspirerat menysystem.',
   'Fullt musstöd. Alla knappar med en markerad tangent kan klickas på och mushjulet fungerar i processlistan och menyerna.',
   'Ett snabbt och responsivt gränssnitt där piltangenterna UP och DOWN väljer process.',
   'En funktion som visar detaljerad statistik för vald process.',
   'Möjlighet att filtrera processer med flera filter.',
   'Enkelt byte mellan sorteringsalternativ.',
   'Skicka SIGTERM, SIGKILL och SIGINT till vald process.',
   'En gränssnittsmeny för att ändra alla alternativ i konfigurationsfilen.',
   'En graf för nätverksanvändning med automatisk skalning.',
   'Visar aktuella läs- och skrivhastigheter för diskar'],'*')+
  '\n .\n'+wrap('En Python-portning av bashtop.')),
}
