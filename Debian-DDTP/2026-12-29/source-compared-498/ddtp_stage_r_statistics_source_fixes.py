#!/usr/bin/env python3
"""Stage source-compared R descriptions with statistical terminology corrected."""
import ddtp_stage_library_source_fixes as staging

staging.FIXES = {
    'r-cran-colourpicker': (
        'GNU R-färgväljare för diagram',
        ['Färgväljaren för GNU R kan användas som inmatningskomponent i Shiny-appar eller Rmarkdown-dokument. Den stöder alfaopacitet, egna färgpaletter och många fler alternativ. Verktyget Plot Colour Helper finns som RStudio-tillägg och hjälper dig att välja färger till diagrammen. Ett mer allmänt RStudio-tillägg, Colour Picker, låter dig också välja färger till din R-kod.'],
        'Diagram, alfaopacitet och namnen på RStudio-tilläggen har jämförts med källan.'),
    'r-cran-evd': (
        'GNU R-funktioner för extremvärdesfördelningar',
        ['Utökar simulerings-, fördelnings-, kvantil- och täthetsfunktionerna till univariata och multivariata parametriska extremvärdesfördelningar. Paketet tillhandahåller också anpassningsfunktioner som beräknar maximum likelihood-skattningar för univariata och bivariata maximimodeller samt för univariata och bivariata tröskelmodeller.'],
        'Modelltyperna och maximum likelihood-skattning har jämförts med källan.'),
}

if __name__ == '__main__':
    staging.main()
