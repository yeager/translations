#!/usr/bin/env python3
"""Stage source-compared Hugin, R, EFL and Kea descriptions."""
import ddtp_stage_library_source_fixes as staging

staging.FIXES = {
    'hugin-data': (
        'Gemensamma datafiler för panoramabildsammanfogaren',
        ['Hugin är ett program för att sammanfoga panoramabilder.',
         'Paketet innehåller de datafiler som behövs av paketen hugin och hugin-tools.'],
        'Hugin och hugin-tools har behållits som paketnamn.'),
    'r-cran-gplots': (
        'GNU R-paket med verktyg för att rita data av Greg Warnes med flera',
        ['Detta paket med R-programmeringsverktyg för att rita data skrevs av Gregory Warnes med kodbidrag från Ben Bolker och Thomas Lumley.',
         'Paketet ingick tidigare i samlingen gregmisc, som paketerades för Debian som r-cran-gregmisc.'],
        'Författarna och det tidigare Debian-paketnamnet har kontrollerats.'),
    'r-cran-gdata': (
        'GNU R-paket med verktyg för datamanipulering av Greg Warnes med flera',
        ['Detta paket med R-programmeringsverktyg skrevs av Gregory Warnes med kodbidrag från Ben Bolker och Thomas Lumley.',
         'Paketet ingick tidigare i samlingen gregmisc, som paketerades för Debian som r-cran-gregmisc.'],
        'Författarna och det tidigare Debian-paketnamnet har kontrollerats.'),
    'r-cran-sm': (
        'GNU R-paket för kärnutjämningsmetoder',
        ['Detta CRAN-paket tillhandahåller funktioner och dokumentation för kärnutjämningsmetoder för GNU R. Funktionerna beskrivs i boken "Applied Smoothing Techniques for Data Analysis: The kernel approach with S-Plus illustrations" av Adrian W. Bowman och Adelchi Azzalini, Oxford UP, 1997.'],
        'Bokens titel, författare och utgivningsår har bevarats enligt källan.'),
    'r-cran-assertthat': (
        'GNU R – enkla för- och eftervillkor',
        ['Assertthat är ett tillägg till stopifnot() som gör det enkelt att ange de för- och eftervillkor som koden ska uppfylla. Det ger också begripliga felmeddelanden så att användarna vet vad de har gjort fel.'],
        'Skillnaden mellan villkoren och felmeddelandena har kontrollerats.'),
    'libecore-wl2-1': (
        'Ecore-funktioner för Wayland-skärmar',
        ['Ecore är ett bibliotek med hjälpfunktioner. Det tillhandahåller abstraktioner för att hantera timers, markeringar, Xdnd, händelseloopar och mycket mer. Mycket av Ecores funktionalitet implementeras i externa moduler.',
         'Detta är en del av Enlightenment Foundation Libraries (EFL).',
         'Paketet innehåller Ecores omslags- och hjälpfunktioner för användning av Wayland.'],
        'EFL:s namn, Wayland och omslagsfunktionerna har jämförts med källan.'),
    'kea-ctrl-agent': (
        'REST API-tjänst för Kea DHCP-servern',
        ['Kea är en IPv4- och IPv6-DHCP-server som utvecklas av Internet Systems Consortium.',
         'Paketet tillhandahåller REST API-tjänsteagenten för Kea DHCP.'],
        'Kea, IPv4, IPv6 och tjänsteagentens funktion har jämförts med källan.'),
}

if __name__ == '__main__':
    staging.main()
