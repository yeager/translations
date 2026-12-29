#!/usr/bin/env python3
"""Stage source-compared statistical and kernel-image descriptions."""
import ddtp_stage_library_source_fixes as staging

staging.FIXES = {
    'r-cran-gower': (
        "GNU R – Gowers avstånd",
        ['Beräknar Gowers avstånds- eller likhetskoefficient mellan poster. Beräknar de n bäst matchande posterna. Kärnalgoritmerna körs parallellt på system som stöder OpenMP.'],
        'Gowers koefficient, de n bästa matchningarna och OpenMP har kontrollerats.'),
    'r-cran-hardhat': (
        'Verktyg för att bygga modelleringspaket',
        ['Det är svårt att bygga modelleringspaket. Mycket arbete går vanligtvis åt till att implementera en ny metod så att den är effektiv, snabb och korrekt, medan användargränssnittet ofta får mindre uppmärksamhet. Ett bra gränssnitt kräver specialkunskaper om S3-metoder och formler som en genomsnittlig paketutvecklare kanske saknar. Målet med hardhat är att underlätta utvecklingen av nya modelleringspaket genom att tillhandahålla funktioner för förbehandling, prediktion och validering av indata.'],
        'S3-metoder, formler och de tre funktionerna har jämförts med källan.'),
    'r-cran-gsl': (
        'GNU R-gränssnitt till GNU Scientific Library',
        ['Ett R-gränssnitt till specialfunktionerna och kvasislumptalsgeneratorerna i GNU Scientific Library (http://www.gnu.org/software/gsl/).'],
        'Quasi random numbers återges som kvasislumptal. Biblioteksnamnet och länken har bevarats.'),
    'systemd-ukify': (
        'Verktyg för att bygga Unified Kernel Images',
        ['Paketet tillhandahåller ukify, ett skript som kombinerar en kärnavbildning, en initrd med en kommandorad och eventuellt PCR-mätningar och andra metadata till en Unified Kernel Image (UKI).'],
        'Namnen ukify och UKI samt initrd och PCR-mätningar har bevarats.'),
    'r-cran-spatstat.linnet': (
        'Funktioner för linjära nätverk i paketfamiljen spatstat',
        ['Definierar typer av rumsliga data på ett linjärt nätverk och tillhandahåller funktioner för geometriska operationer, dataanalys och modellering av data på linjära nätverk i paketfamiljen spatstat. Det innehåller definitioner och stöd för linjära nätverk, bland annat skapande av nätverk, geometriska mätningar, topologisk sammanhängande struktur, geometriska operationer som att infoga och ta bort hörn, skära ett nätverk med ett annat objekt och redigera nätverk interaktivt. Datatyper som definieras på nätverk omfattar punktmönster, pixelbilder, funktioner och tesselationer. Utforskande metoder omfattar kärnskattning av intensitet på ett nätverk, K-funktioner och parkorrelationsfunktioner på nätverk, simuleringshöljen, avstånd till närmaste granne och avstånd till tomt utrymme samt skattning av relativ risk med korsvaliderat val av bandbredd. Formella hypotestester av slumpmässiga mönster (chi-två, Kolmogorov-Smirnov, Monte Carlo, Diggle-Cressie-Loosmore-Ford, Dao-Genton, tvåstegs Monte Carlo) och tester av kovariateffekter (Cox-Berman-Waller-Lawson, Kolmogorov-Smirnov, ANOVA) stöds också. Parametriska modeller kan anpassas till punktmönsterdata med funktionen lppm(), som liknar glm(). Hittills har endast Poissonmodeller implementerats. Modellerna kan bero på kovariater och markeringar. Modeller anpassas med maximum likelihood. Anpassade punktprocessmodeller kan simuleras automatiskt. Formella hypotestester av en anpassad modell stöds (likelihoodkvottest, analys av devians, Monte Carlo-tester), liksom grundläggande verktyg för modellval (stepwise(), AIC()) och variabelval (sdr). Verktyg för validering av den anpassade modellen omfattar simuleringshöljen, residualer, residualdiagram och Q-Q-diagram, diagnostik av hävstång och inflytande, partiella residualer och diagram över tillagda variabler. Slumpmässiga punktmönster på ett nätverk kan genereras med flera olika modeller.'],
        'Funktionsnamn, hypotesprov, modellval och statistiska termer har jämförts med källan.'),
}

if __name__ == '__main__':
    staging.main()
