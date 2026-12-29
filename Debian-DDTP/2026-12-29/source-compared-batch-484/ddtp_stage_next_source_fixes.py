#!/usr/bin/env python3
"""Source-compared corrections for the next Swedish DDTP drafts."""
import ddtp_stage_library_source_fixes as staging

staging.FIXES = {
    'libjansi-java': (
        'Javabibliotek för att skapa och tolka ANSI-escapesekvenser',
        ['Jansi är ett litet Javabibliotek som låter dig formatera konsolens utdata med ANSI-escapesekvenser på alla plattformar.',
         'Jansi upptäcker terminalens ANSI-stöd och abstraherar det. Ett Java-program som använder Jansi kan alltid förutsätta att standardutdata och standardfel stöder ANSI-sekvenser.'],
        'ANSI-sekvenser och standardströmmarna har jämförts med källan.'),
    'r-bioc-biobase': (
        'Biobase: Grundläggande funktioner för Bioconductor',
        ['Funktioner som behövs av många andra paket eller som ersätter R-funktioner.'],
        'Egennamnen Biobase och Bioconductor har bevarats.'),
    'r-cran-lpsolve': (
        'GNU R-paket med lösare för linjär optimering',
        ['Paketet tillhandahåller funktioner för att lösa linjära optimeringsproblem, heltalsproblem och blandade heltalsproblem.'],
        'Linear och integer programs avser optimeringsproblem.'),
    'umbrello': (
        'UML-modelleringsverktyg och kodgenerator',
        ['Umbrello UML Modeller är en redigerare för UML-diagram (Unified Modelling Language) för KDE. Det kan skapa diagram över programvara och andra system i branschstandarden UML och generera kod från UML-diagram i flera programspråk.',
         'Detta paket ingår i modulen KDE Software Development Kit.'],
        'UML, kodgenerering och KDE-modulens namn har kontrollerats.'),
    'ansible-lint': (
        'Lintverktyg för Ansible-spelböcker',
        ['Ansible-spelböcker uttrycker konfiguration, distribution och orkestrering i YAML-format. De kan beskriva en policy som fjärrsystem ska följa eller en följd av steg i en allmän IT-process.',
         'ansible-lint kontrollerar Ansible-spelböcker efter arbetssätt och beteenden som kan förbättras.'],
        'Verktygsnamnet, YAML och spelböckernas funktion har kontrollerats.'),
    'r-cran-reticulate': (
        'Gränssnitt till Python',
        ['Gränssnitt till Pythons moduler, klasser och funktioner. Vid anrop till Python konverteras R:s datatyper automatiskt till motsvarande Python-typer. När värden returneras från Python till R konverteras de tillbaka till R-typer. Kompatibelt med alla versioner av Python från och med 2.7.'],
        'Typkonverteringens båda riktningar och versionsgränsen har kontrollerats.'),
    'r-cran-scatterplot3d': (
        'GNU R-paket för visualisering av multivariata data',
        ['Scatterplot3d är ett GNU R-paket för att visualisera multivariata data i tre dimensioner. Det skapar ett spridningsdiagram i 3D med parallellprojektion. Högre dimensioner, såsom den fjärde och femte, kan delvis visualiseras med exempelvis olika färger, symboltyper eller symbolstorlekar.'],
        'Spridningsdiagram och parallellprojektion har jämförts med källan.'),
    'kea-dhcp-ddns-server': (
        'Tjänst för dynamisk DNS i DHCP',
        ['Kea är en IPv4- och IPv6-DHCP-server utvecklad av Internet Systems Consortium.',
         'Paketet tillhandahåller en tjänst för dynamisk DNS som uppdaterar DNS-mappningar utifrån händelser för DHCP-leasing.'],
        'DHCP-versionerna och DNS-uppdateringarnas koppling till leasing har kontrollerats.'),
    'libeio1': (
        'EFL: Icke-blockerande, flertrådad I/O',
        ['Eio-biblioteket implementerar ett API för asynkron in- och utmatning. Det använder trådar för alla operationer som kan blockera och ger därmed icke-blockerande I/O. Det ska integrera alla funktioner i Ecore_File som kan blockera.',
         'Detta är en del av Enlightenment Foundation Libraries (EFL).'],
        'Trådar, asynkron I/O och identifieraren Ecore_File har kontrollerats.'),
    'libxmmsclient-glib1': (
        'XMMS2 – glib-klientbibliotek',
        ['XMMS2 är en omarbetning av musikspelaren XMMS. Dess klient-servermodell tillåter flera användargränssnitt, även samtidigt, både textbaserade och grafiska. Alla vanliga ljudformat stöds via insticksmoduler. Det har också ett flexibelt mediebibliotek för att organisera musik.',
         'Paketet innehåller ett glib-baserat klientbibliotek skrivet i C.'],
        'Klient-servermodellen, ljudformaten och C-biblioteket har kontrollerats.'),
    'python3-ipywidgets': (
        'Interaktiva komponenter för Jupyter Notebook (Python 3)',
        ['Anteckningsböcker blir levande med interaktiva komponenter. Det gör lärandet engagerande och roligt. Forskare kan enkelt se hur ändrade indata till en modell påverkar resultaten.',
         'Paketet installerar biblioteket för anteckningsböcker i Python 3.'],
        'Notebooks avser Jupyter-anteckningsböcker, inte bärbara datorer.'),
    'python3-memcache': (
        'Memcached-klient i ren Python – Python 3.x',
        ['Programvaran är ett helt Python-baserat gränssnitt till minnescachen memcached. Klienten kan lagra värden på en eller flera memcached-servrar, även på fjärrservrar.',
         'Paketet innehåller modulen för Python 3.x.'],
        'Klientsidan, memcached-servrar och Python-versionen har kontrollerats.'),
    'libstonith1t64': (
        'Återanvändbara klusterbibliotek – libstonith1t64',
        ['Paketet innehåller stonith-biblioteket från cluster-glue, paketet med återanvändbara klusterkomponenter.',
         'Installera detta paket om du vill använda klusterhanteraren pacemaker.'],
        'Paketnamnen cluster-glue och pacemaker har bevarats.'),
}

if __name__ == '__main__':
    staging.main()
