#!/usr/bin/env python3
"""Stage source-compared fixes for the next four Swedish drafts."""
import ddtp_stage_library_source_fixes as staging

staging.FIXES = {
    'r-cran-strucchange': (
        'GNU R-paket för skattning av strukturella förändringar i regression',
        ['Paketet används för att testa, datera och övervaka strukturella förändringar i linjära regressionssamband. strucchange innehåller tester och metoder från ramverket för generaliserade fluktuationstester och från ramverket för F-test (Chow-test). Det omfattar metoder för att anpassa, rita och testa fluktuationsprocesser, till exempel CUSUM, MOSUM och rekursiva eller rörliga skattningar, respektive F-statistik. Inkommande data kan övervakas i realtid med hjälp av fluktuationsprocesser.',
         'Brytpunkter i regressionsmodeller med strukturella förändringar kan slutligen skattas tillsammans med konfidensintervall. Metoder för att visualisera data betonas genomgående.'],
        'Paketnamnet strucchange, testfamiljerna och brytpunkternas konfidensintervall har kontrollerats.'),
    'r-cran-urlchecker': (
        'Kör CRAN:s URL-kontroller i äldre R-versioner',
        ['Tillhandahåller de verktyg för URL-kontroll som finns i R 4.1 och senare som ett paket för äldre R-versioner. Det använder också samtidiga förfrågningar och kan därför vara mycket snabbare än de sekventiella versionerna.'],
        'Versionsgränsen och skillnaden mellan samtidiga och sekventiella förfrågningar har kontrollerats.'),
    'reprepro': (
        'Verktyg för att skapa Debianpaketarkiv',
        ['reprepro hanterar ett arkiv med Debianpaket (.deb, .udeb, .dsc med flera). Det lagrar filer som antingen läggs in manuellt eller hämtas från ett annat arkiv som delvis speglas i en gemensam pool/-hierarki. Hanterade paket och filer lagras i en Berkeley DB, så ingen databasserver behövs. Det går att kontrollera signaturer för speglade arkiv och skapa signaturer för de genererade paketindexen.',
         'Paketet innehåller också hjälpverktygen changestool och rredtool.'],
        'Verktygsnamn, filändelser, pool och Berkeley DB har bevarats.'),
    'libecore-fb1': (
        'Ecore-funktioner för framebuffer-skärmar',
        ['Ecore är ett bibliotek med hjälpfunktioner. Det tillhandahåller abstraktioner för att hantera timers, markeringar, Xdnd, händelseloopar och mycket mer. Mycket av Ecores funktionalitet implementeras i externa moduler.',
         'Detta är en del av Enlightenment Foundation Libraries (EFL).',
         'Paketet innehåller Ecores funktioner för framebuffer-systemet.'],
        'EFL:s namn, Xdnd och funktionerna för framebuffer-systemet har kontrollerats.'),
}

if __name__ == '__main__':
    staging.main()
