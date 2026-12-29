#!/usr/bin/env python3
"""Stage directly source-compared fixes for six local drafts."""
import fcntl
import json
import textwrap
import time
from ddtp_package_flags import flag
from ddtp_queue_correct_worker import candidate_sha, sha
from ddtp_workbench_semantic_stage import ROOT, LOG, EVIDENCE, complete_records, stage, append

FIXES = {
    'r-cran-pkgdown': (
        'Skapa statisk HTML-dokumentation för ett GNU R-paket',
        ['Skapa en användbar och tilltalande webbplats från ett källkodspaket. pkgdown konverterar dokumentation, vinjetter, README och annat till HTML så att information om paketet enkelt kan delas på nätet.'],
        'Webbplats, vinjetter, README och HTML har jämförts med källan.'),
    'r-cran-rsqlite': (
        'R-drivrutin med databasgränssnitt för SQLite',
        ['Paketet bäddar in SQLite-motorn i R och tillhandahåller ett gränssnitt som följer DBI-paketets krav. Paketet byggs med det SQLite-paket som distribueras i Debian, inte med kopian i CRAN-paketet.'],
        'DBI-gränssnittet och skillnaden mellan Debians SQLite och CRAN-kopian återges.'),
    'libecore-audio1': (
        'Ecore-funktioner för ljuduppspelning och inspelning',
        ['Ecore är ett bibliotek med hjälpfunktioner. Det tillhandahåller abstraktioner för att hantera timers, markeringar, Xdnd, händelseloopar och mycket mer. Mycket av Ecores funktionalitet implementeras i externa moduler.',
         'Detta paket innehåller Ecore-omslaget och hjälpfunktionerna för ljuduppspelning och inspelning.'],
        'Timers, selections, Xdnd och händelseloopar har kontrollerats mot källan.'),
    'r-cran-spatstat.sparse': (
        'Glesa tredimensionella arrayer och verktyg för linjär algebra',
        ['Definierar glesa tredimensionella arrayer och stöder standardoperationer på dem. Paketet innehåller också hjälpfunktioner för matrisberäkningar som är vanliga inom statistiken, till exempel kvadratiska former.'],
        'Sparse arrays återges som glesa arrayer och linear algebra som linjär algebra.'),
    'r-cran-spatstat.explore': (
        'Explorativ dataanalys för spatstat-familjen',
        ['Funktioner för explorativ dataanalys och icke-parametrisk analys av rumsliga data, främst rumsliga punktmönster, i paketfamiljen spatstat. Analys av rumsliga data på ett linjärt nätverk omfattas av det separata paketet spatstat.linnet.',
         'Metoderna omfattar ruträkning, K-funktioner och deras simuleringshöljen, närmaste grannavstånd och statistik för tomrum, Fry-diagram, parkorrelationsfunktioner, kärnutjämnad intensitet, skattning av relativ risk med korsvaliderat bandbreddsval, märkeskorrelationsfunktioner, segregationsindex, diagnostik av märkesberoende och kärnskattningar av kovariateffekter. Formella hypotestest av slumpmässiga mönster (chi-två, Kolmogorov-Smirnov, Monte Carlo, Diggle-Cressie-Loosmore-Ford, Dao-Genton, tvåstegs Monte Carlo) och test av kovariateffekter (Cox-Berman-Waller-Lawson, Kolmogorov-Smirnov, ANOVA) stöds också.'],
        'Analysmetoder, testnamn och undantaget för linjära nätverk har jämförts med källan.'),
    'r-cran-spatstat.random': (
        'Slumpmässig generering av rumsliga data för spatstat-familjen',
        ['Funktioner för slumpmässig generering av rumsliga data i paketfamiljen spatstat. Skapar slumpmässiga rumsliga punktmönster enligt enkla regler (fullständig rumslig slumpmässighet, Poisson, binomial, slumpmässigt rutnät, systematiskt och celler), slumpmässiga förändringar av mönster (förtunning, slumpmässig förskjutning, jitter) och simulerade realisationer av slumpmässiga punktprocesser. Dessa omfattar enkel sekventiell inhibition, Matern-modeller, Neyman-Scott-klusterprocesser (med direkta, Brix-Kendall- eller hybridalgoritmer), log-Gaussiska Cox-processer, produktbaserade shot noise-klusterprocesser och Gibbs-punktprocesser (med Metropolis-Hastings-algoritmen för födelse, död och förskjutning, alternerande Gibbs-sampling eller perfekt simulering genom koppling från det förflutna). Skapar även slumpmässiga rumsliga linjesegmentmönster, tessellationer och bilder (slumpbrus och mosaiker). Generering på ett linjärt nätverk omfattas av det separata paketet spatstat.linnet.'],
        'Punktprocesser, simuleringsmetoder och paketnamnet spatstat.linnet har jämförts med källan.'),
}

def main():
    with (ROOT / '.ddtp-workbench-stage.lock').open('a') as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        staged = {r['package'] for r in json.loads(EVIDENCE.read_text())}
        prior = {r['package']: r for r in complete_records(LOG) if r.get('item')}
        jobs = []
        for name, (short, paras, note) in FIXES.items():
            if name in staged:
                continue
            old = prior[name]['item']
            if sha(old['original_short'], old['original_long']) != old['source_sha256']:
                raise ValueError(name + ': source changed')
            if '\n .\n' not in old['original_long']:
                paras = [' '.join(paras)]
            long = '\n .\n'.join(textwrap.fill(p, 79, initial_indent=' ',
                    subsequent_indent=' ', break_long_words=False, break_on_hyphens=False)
                    for p in paras)
            row = dict(old, candidate_short=short, candidate_long=long)
            if candidate_sha(row) == candidate_sha(old):
                raise ValueError(name + ': unchanged')
            flag(name, 'manual_hold', 'Superseded after direct source comparison.',
                 old['source_sha256'], candidate_sha(old))
            entry = dict(package=name, source_sha256=row['source_sha256'],
                candidate_sha256=candidate_sha(row), item=row, status='compared',
                protocol='local-assistant-source-v1', manual_note=note,
                origin=LOG.name, compared_at=time.time(), timestamp=time.time())
            jobs.append((row, entry))
        if jobs:
            stage(jobs)
            for _, entry in jobs:
                append(entry)
        print('Source-compared drafts', len(jobs))

if __name__ == '__main__':
    main()
