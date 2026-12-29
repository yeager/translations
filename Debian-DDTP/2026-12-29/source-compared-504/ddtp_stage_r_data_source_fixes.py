#!/usr/bin/env python3
"""Stage direct source comparisons for R data and EFL descriptions."""
import ddtp_stage_library_source_fixes as staging

staging.FIXES = {
    'r-cran-bdsmatrix': (
        'GNU R-rutiner för symmetriska blockdiagonala matriser',
        ['Paketet tillhandahåller en R-klass för symmetriska blockdiagonala matriser. De kan hanteras ungefär som vanliga matriser men den totala minnesförbrukningen kan vara betydligt mindre.',
         'Det innehåller också en lösare för sådana matriser och rutiner för generaliserad Cholesky-uppdelning av både symmetriska och symmetriska blockdiagonala matriser.'],
        'Matristyperna, lösaren och Cholesky-uppdelningen har kontrollerats.'),
    'r-cran-ncdf4': (
        'GNU R-gränssnitt till datafiler i Unidatas netCDF-format',
        ['Ett högnivågränssnitt i R till datafiler som skrivits med Unidatas netCDF-bibliotek (version 4 eller tidigare). Filerna är binära, plattformsoberoende och innehåller metadata utöver själva datauppsättningarna. Med paketet kan man enkelt öppna netCDF-filer (version 4 eller ”klassisk” version 3) och läsa datauppsättningar. Det går också att skapa nya netCDF-dimensioner, variabler och filer i version 3 eller 4 samt bearbeta befintliga netCDF-filer.'],
        'Formatnamnet, versionerna och skillnaden mellan läsning och skapande har kontrollerats.'),
    'r-cran-pracma': (
        'Praktiska numeriska matematikfunktioner för GNU R',
        ['Paketet tillhandahåller ett stort antal funktioner för numerisk analys, linjär algebra, numerisk optimering, differentialekvationer och tidsserier samt några välkända speciella matematiska funktioner. Där det är lämpligt används MATLAB:s funktionsnamn för att förenkla portering.'],
        'Samtliga matematiska områden och MATLAB-namnens syfte har kontrollerats.'),
    'libosgi-compendium-java': (
        'Java-API för OSGi – Compendium-modul',
        ['OSGi är ett modulsystem och en tjänsteplattform för programmeringsspråket Java. Specifikationen Compendium definierar standardtjänsterna som bygger på OSGi-ramverket, till exempel Declarative Services, Configuration Admin, Event Admin, Metatype och Servlet Whiteboard.',
         'Paketet innehåller API:et för varje Compendium-tjänst som en separat artefakt samt JAR-filen osgi.cmpn som samlar dem alla.'],
        'Tjänstenamnen, separata artefakter och den samlande JAR-filen har kontrollerats.'),
    'libethumb-client-bin': (
        'Hjälpprogram för EFL:s ethumb',
        ['Ethumb använder Evas för att skapa miniatyrbilder av angivna filer. API:et ger stora möjligheter att anpassa de skapade filerna och hjälper också till att följa FreeDesktop.Org Thumbnail Specification.',
         'Det tillhandahåller även en D-Bus-server för att minska kostnaden för att skapa och hantera miniatyrbilder. Ethumb-Client skapar miniatyrbilder genom att kommunicera med en server för miniatyrbilder via standardprotokollet D-Bus.',
         'Detta ingår i Enlightenment Foundation Libraries (EFL).',
         'Paketet tillhandahåller hjälpprogrammet ethumbd och den tillhörande D-Bus-tjänstfilen som används internt av libethumb-client.'],
        'Hjälpprogrammet ethumbd och tjänstfilens användare har kontrollerats.'),
    'libethumb-client1': (
        'EFL-klient för ethumb',
        ['Ethumb använder Evas för att skapa miniatyrbilder av angivna filer. API:et ger stora möjligheter att anpassa de skapade filerna och hjälper också till att följa FreeDesktop.Org Thumbnail Specification.',
         'Det tillhandahåller även en D-Bus-server för att minska kostnaden för att skapa och hantera miniatyrbilder. Ethumb-Client skapar miniatyrbilder genom att kommunicera med en server för miniatyrbilder via standardprotokollet D-Bus.',
         'Detta ingår i Enlightenment Foundation Libraries (EFL).',
         'Paketet innehåller D-Bus-klientbiblioteket.'],
        'Skillnaden mellan D-Bus-klienten och servern samt Evas har kontrollerats.'),
    'libmarc-xml-perl': (
        'Perl-bibliotek för åtkomst till MARC-data kodade som XML',
        ['MARC::XML är ett tillägg till distributionen Marc::Record för att arbeta med MARC21-data kodade som XML. XML-kodningen använder schemat MARC21slim från Library of Congress. När MARC-XML installeras läggs stöd för det ytterligare filformatet automatiskt till för användning med MARC::Batch.'],
        'Modulnamnen, schemat och filformatets stöd för MARC::Batch har kontrollerats.'),
}
if __name__ == '__main__':
    staging.main()
