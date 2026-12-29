#!/usr/bin/env python3
"""Stage two EFL descriptions compared directly with their English sources."""
import ddtp_stage_library_source_fixes as staging

staging.FIXES = {
    'libelput1': (
        'EFL-abstraktion för libinput',
        ['Elput är ett abstraktionslager för biblioteket libinput. Andra delsystem, som ecore_fb och ecore_drm, kan använda det för att kommunicera med libinput utan att behöva duplicera koden i varje delsystem.',
         'Detta är en del av Enlightenment Foundation Libraries (EFL).'],
        'Elput och EFL är egennamn. Delsystemen och syftet med abstraktionslagret har jämförts med källan.'),
    'libecore-drm2-1': (
        'Ecore-funktioner för DRM',
        ['Ecore är ett bibliotek med hjälpfunktioner. Det tillhandahåller abstraktioner för att hantera timers, markeringar, Xdnd, händelseloopar och mycket mer. Mycket av Ecores funktionalitet implementeras i externa moduler.',
         'Detta är en del av Enlightenment Foundation Libraries (EFL).',
         'Paketet innehåller Ecores omslagsbibliotek och hjälpfunktioner för användning av DRM och virtuella terminaler.'],
        'Ecore, EFL, DRM och virtuella terminaler har kontrollerats mot källan.'),
}

if __name__ == '__main__':
    staging.main()
