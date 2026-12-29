#!/usr/bin/env python3
"""Stage the source-compared Ecore input method description."""
import ddtp_stage_library_source_fixes as staging

staging.FIXES = {
    'libecore-imf1': (
        'Ecore-funktioner för ramverket för inmatningsmetoder',
        ['Ecore är ett bibliotek med hjälpfunktioner. Det tillhandahåller abstraktioner för att hantera timers, markeringar, Xdnd, händelseloopar och mycket mer. Mycket av Ecores funktionalitet implementeras i externa moduler.',
         'Detta är en del av Enlightenment Foundation Libraries (EFL).',
         'Paketet innehåller Ecores modul för ramverket för inmatningsmetoder och Evas hjälpfunktioner för den.'],
        'Ecore, Evas och EFL har bevarats. Modulen och hjälpfunktionerna har jämförts med källan.'),
}

if __name__ == '__main__':
    staging.main()
