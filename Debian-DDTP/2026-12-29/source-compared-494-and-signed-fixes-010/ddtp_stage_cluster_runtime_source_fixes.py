#!/usr/bin/env python3
"""Stage source-compared cluster and compiler runtime descriptions."""
import ddtp_stage_library_source_fixes as staging

staging.FIXES = {
    'libpils2t64': (
        'Återanvändbara klusterbibliotek – libpils2t64',
        ['Paketet innehåller pils-biblioteket från cluster-glue, paketet med återanvändbara klusterkomponenter.',
         'Installera detta paket om du vill använda klusterhanteraren pacemaker.'],
        'Biblioteks- och paketnamnen pils, cluster-glue och pacemaker har bevarats.'),
    'gcc-mingw-w64-i686-posix-runtime': (
        'GNU Compiler Collection för MinGW-w64, i686/POSIX – körningsbibliotek',
        ['MinGW-w64 tillhandahåller en utvecklings- och körningsmiljö för 32- och 64-bitars Windows-program (x86 och x64) som använder Windows API och GNU Compiler Collection (gcc).',
         'Paketet innehåller de DLL-filer för i686 med POSIX-trådmodellen som används av GCC och program som byggts med GCC. Det tillhandahåller DLL-filerna som används vid byggen och låter paket med Windows-program bero på dem utan att behöva installera hela verktygskedjan.'],
        'Arkitekturerna, trådmodellen och beroendet av DLL-filerna har jämförts med källan.'),
}

if __name__ == '__main__':
    staging.main()
