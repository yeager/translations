#!/usr/bin/env python3
"""Stage direct source comparisons for speech and data descriptions."""
import ddtp_stage_library_source_fixes as staging

staging.FIXES = {
    'flite': (
        'Liten och snabb talsyntesmotor för körning',
        ['Flite är en liten och snabb talsyntesmotor för körning. Det är det senaste tillskottet till samlingen fria verktyg för talsyntes som omfattar University of Edinburghs Festival Speech Synthesis System och Carnegie Mellon Universitys FestVox-projekt med verktyg, skript och dokumentation för att bygga syntetiska röster. Flite behöver dock inget av dessa system för att köras.',
         'För närvarande stöder det endast engelska och indiska språk.',
         'Paketet innehåller körbara filer och dokumentation.'],
        'Festival, FestVox, oberoendet vid körning och språkstödet har kontrollerats.'),
    'python3-distributed': (
        'Dask för distribuerad beräkning i Python 3',
        ['Dask.distributed är ett lättviktsbibliotek för distribuerad beräkning i Python. Det utökar både concurrent.futures och dask-API:erna för måttligt stora kluster.',
         'Detta är versionen för Python 3.'],
        'Biblioteks- och API-namnen samt klusterstorleken har kontrollerats.'),
    'liblrm2t64': (
        'Återanvändbara klusterbibliotek – liblrm2t64',
        ['Paketet innehåller hjälpbiblioteket lrm från cluster-glue, paketet med återanvändbara klusterkomponenter.',
         'Installera detta paket om du vill använda klusterhanteraren pacemaker.'],
        'Biblioteket lrm, cluster-glue och klusterhanteraren pacemaker har kontrollerats.'),
    'python3-ansible-compat': (
        'Kompatibilitetsfunktioner för Ansible',
        ['Ett Python-paket innehåller funktioner som underlättar arbete med olika versioner av Ansible 2.9 och senare.'],
        'Källans versionsgräns och funktionernas syfte har kontrollerats.'),
}
if __name__ == '__main__':
    staging.main()
