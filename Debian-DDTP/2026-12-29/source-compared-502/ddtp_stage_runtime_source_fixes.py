#!/usr/bin/env python3
"""Stage source-compared APR and Transmission descriptions."""
import ddtp_stage_library_source_fixes as staging

staging.FIXES = {
    'transmission-qt': (
        'Lättviktsklient för BitTorrent (Qt-gränssnitt)',
        ['Transmission är en samling lättviktsklienter för BitTorrent i form av ett grafiskt gränssnitt, ett kommandoradsgränssnitt och en bakgrundstjänst. Alla varianter har ett mycket enkelt och intuitivt gränssnitt som bygger på en effektiv, plattformsoberoende bakomliggande komponent.',
         'Detta paket innehåller den fristående Qt-klienten.'],
        'De tre formerna, gränssnittet och den fristående Qt-klienten har jämförts med källan.'),
    'libaprutil1-dev': (
        'Apache Portable Runtime Utility Library – headerfiler för utveckling',
        ['APR är Apaches Portable Runtime Library, ett stödbibliotek som ger ett förutsägbart och enhetligt gränssnitt till underliggande plattformsspecifika implementationer.',
         'APR Util är ett verktygsbibliotek byggt ovanpå APR som tillhandahåller databasåtkomst, XML-tolkning och andra användbara funktioner.',
         'Detta paket innehåller headerfiler för utveckling med APR Util.'],
        'APR och APR Util, deras inbördes förhållande och headerfiler har jämförts med källan.'),
}
if __name__ == '__main__':
    staging.main()
