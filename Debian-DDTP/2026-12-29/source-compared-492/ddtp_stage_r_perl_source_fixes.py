#!/usr/bin/env python3
"""Stage source-compared R and Perl descriptions with technical names intact."""
import ddtp_stage_library_source_fixes as staging

staging.FIXES = {
    'libtest-output-perl': (
        'Perl-modul för att testa stdout- och stderr-meddelanden',
        ['Test::Output tillhandahåller ett enkelt gränssnitt för att testa utdata som skickas till STDOUT eller STDERR. Flera verktyg ingår för att ge den som testar så stor flexibilitet som möjligt.',
         'Test::Output kopplar STDOUT och STDERR med Test::Output::Tie, som också tillhandahålls av paketet.'],
        'Perl-modulernas namn och STDOUT/STDERR har bevarats.'),
    'r-cran-kernlab': (
        'GNU R-paket för kärnbaserad maskininlärning',
        ['Paketet kernlab tillhandahåller kärnbaserade maskininlärningsmetoder för klassificering, regression, klustring, nyhetsdetektering, kvantilregression och dimensionsreduktion. Bland annat ingår supportvektormaskiner, spektral klustring, kärn-PCA, Gaussprocesser och en QP-lösare.'],
        'Metoderna, inklusive novelty detection, har jämförts med källan.'),
    'r-cran-misctools': (
        'GNU R – diverse verktyg och hjälpprogram',
        ['Många av dem underlättar arbete med matriser, till exempel att infoga rader eller kolumner, skapa symmetriska matriser eller kontrollera semidefinithet. Andra verktyg underlättar arbete med regressionsmodeller, till exempel att extrahera standardfel, hämta antalet skattade parametrar eller beräkna R²-värden.'],
        'Matrisoperationerna, standardfel och R-kvadrat har kontrollerats.'),
    'r-cran-rcpptoml': (
        "Rcpp-bindningar till tolken för Tom's Obvious Markup Language",
        ["Konfigurationsformatet TOML, som står för Tom's Obvious Markup Language, är ett format som lämpar sig väl för både mänsklig redigering och vanliga användningsområden för maskinläsbara format. Det beskrivs på <https://toml.io/en/>. Paketet använder Rcpp för att ansluta tolken toml++, skriven av Mark Gillard, till R."],
        'TOML:s fullständiga namn, Rcpp, toml++ och länken har bevarats.'),
}

if __name__ == '__main__':
    staging.main()
