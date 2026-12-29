#!/usr/bin/env python3
"""Stage source-compared library descriptions with technical names preserved."""
import ddtp_stage_library_source_fixes as staging

staging.FIXES = {
    'kdeedu-data': (
        'Datafiler för KDE:s utbildningsprogram',
        ['Paketet innehåller de arkitekturoberoende datafilerna för KDE:s utbildningsprogram.',
         'Paketet ingår i KDE:s utbildningsmodul.'],
        'Arkitekturoberoende data och modulens namn har kontrollerats.'),
    'python3-subprocess-tee': (
        'Alternativ till subprocess.run som fungerar som tee (Python 3.x)',
        ['Paketet tillhandahåller ett direkt utbytbart alternativ till subprocess.run som fångar utdata samtidigt som det skriver ut dem i realtid, precis som tee.',
         'Paketet innehåller modulen för Python 3.x.'],
        'subprocess.run och tee samt samtidig infångning och utskrift har kontrollerats.'),
    'python3-ubjson': (
        'Kodare och avkodare för Universal Binary JSON för Python 3',
        ['Kodaren och avkodaren för Universal Binary JSON bygger på specifikationens utkast 12. Det är tänkt att fungera ungefär som Pythons inbyggda JSON-modul.',
         'Detta är paketet för Python 3.'],
        'Specifikationsutkastet och Python-versionen har kontrollerats.'),
    'libedje1': (
        'EFL-verktyg för layout och animering',
        ['Edje är ett bibliotek för grafisk layout och animering som hanterar animerade, storleksändringsbara, komprimerade och skalbara teman. Det är temamotorn bakom Enlightenment.',
         'Detta ingår i Enlightenment Foundation Libraries (EFL).'],
        'Edje, Enlightenment och EFL samt temamotorns funktion har kontrollerats.'),
    'libethumb1': (
        'EFL för att skapa miniatyrbilder',
        ['Ethumb använder Evas för att skapa miniatyrbilder av angivna filer. API:et ger stora möjligheter att anpassa de skapade filerna och hjälper också till att följa FreeDesktop.Org Thumbnail Specification.',
         'Det tillhandahåller även en D-Bus-server för att minska kostnaden för att skapa och hantera miniatyrbilder. Ethumb-Client skapar miniatyrbilder genom att kommunicera med en server för miniatyrbilder via standardprotokollet D-Bus.',
         'Detta ingår i Enlightenment Foundation Libraries (EFL).',
         'Paketet innehåller biblioteket för D-Bus-servern.'],
        'Evas, D-Bus, Ethumb-Client och specifikationens namn har kontrollerats.'),
    'r-cran-here': (
        'GNU R – enklare sätt att hitta filer',
        ['Konstruerar sökvägar till filer i ett GNU R-projekt. Ange en fils relativa sökväg i projektet med `i_am()`. Använd funktionen `here()` som ett direkt utbytbart alternativ till `file.path()` så hittar den alltid filerna relativt projektets rotkatalog.'],
        'Funktionsnamnen och förhållandet till projektets rotkatalog har kontrollerats.'),
    'ruby-childprocess': (
        'Ruby-bibliotek för att styra externa program som körs i bakgrunden',
        ['Biblioteket syftar till att vara en enkel och tillförlitlig lösning för att styra externa program som körs i bakgrunden på olika kombinationer av Ruby och operativsystem.',
         'Koden kommer ursprungligen från gemen selenium-webdriver men bör vara användbar som fristående bibliotek.'],
        'Ruby, operativsystem och ursprunget i selenium-webdriver har kontrollerats.'),
    'libcache-cache-perl': (
        'Hanterade cacheminnen för beständig information',
        ['Cache-modulerna är avsedda att hjälpa utvecklare att lagra data beständigt under en angiven tid. Ofta används de i webbprogram för att lagra data lokalt och undvika upprepade, kostsamma anrop till fjärrdatorer eller databaser. Cache::Cache har också använts för sitt enkla gränssnitt för att dela data mellan körningar av ett program eller anrop av ett CGI-liknande skript, eller som en lättanvänd abstraktion av filsystemet eller delat minne.'],
        'Cache::Cache, lagringstid och delning mellan körningar har kontrollerats.'),
}
if __name__ == '__main__':
    staging.main()
