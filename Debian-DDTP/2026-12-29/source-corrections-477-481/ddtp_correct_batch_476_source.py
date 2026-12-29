#!/usr/bin/env python3
"""Replace unsent batch 476 revisions after direct English/Swedish comparison."""
import fcntl
import json
import time
from ddtp_autonomous_intake import write_json
from ddtp_package_flags import flag
from ddtp_queue_correct_worker import candidate_sha, sha
from ddtp_workbench_semantic_stage import ROOT, EVIDENCE, stage, append

FIXES = {
    'prometheus-alertmanager': (
        'hantera och leverera varningar som skapas av Prometheus',
        ' Alertmanager hanterar varningar som skickas av klientprogram som\n Prometheus-servern. Det tar bort dubbletter, grupperar varningarna och\n dirigerar dem till rätt mottagarintegration, exempelvis e-post, PagerDuty\n eller OpsGenie. Det hanterar också tystning och hämning av varningar.',
        'Deduplicering, gruppering, dirigering, tystning och hämning återges enligt källan.'),
    'g++-mingw-w64-x86-64-win32': (
        'GNU C++-kompilator för MinGW-w64, Win64/Win32',
        ' MinGW-w64 tillhandahåller en utvecklings- och körningsmiljö för 32- och\n 64-bitars Windows-program (x86 och x64) med Windows API och GNU Compiler\n Collection (gcc).\n .\n Detta paket innehåller C++-kompilatorn med stöd för korskompilering till\n 64-bitars MinGW-w64-mål och trådmodellen Win32.',
        'Threading model betyder trådmodell. Arkitekturer och mål har jämförts med källan.'),
    'mumble': (
        'Krypterad VoIP-klient med låg latens',
        ' Mumble är ett röstchattprogram för spel med hög kvalitet och låg latens.\n Det erbjuder brusreducering, krypterade anslutningar för både röst och\n snabbmeddelanden, automatisk förstärkningsreglering och ljud med låg\n latens och stöd för flera ljudstandarder. Mumble har en överlagring i\n spelet som är kompatibel med de flesta öppna och kommersiella\n 3D-program. Mumble är enbart en klient och använder ett icke-standardiserat\n protokoll. En särskild server behövs för att prata med andra användare.\n Serverfunktionen tillhandahålls av paketet "mumble-server".',
        'Automatic gain control är automatisk förstärkningsreglering. Brusreducering, överlagring och serverkrav har kontrollerats.'),
    'gir1.2-totem-1.0': (
        'GObject-introspektionsdata för mediaspelaren Totem',
        ' Totem är en enkel men funktionsrik mediaspelare för GNOME som kan läsa\n ett stort antal filformat.\n .\n Detta paket innehåller introspektionsdata för mediaspelaren Totem.\n .\n Data kan användas av paket som använder GIRepository-formatet för att\n generera dynamiska bindningar.',
        'Källans introspection data, GIRepository och dynamiska bindningar återges med tydlig syftning.'),
    'r-cran-forecast': (
        'Prognosfunktioner för tidsserier och linjära modeller',
        ' Metoder och verktyg för att visa och analysera prognoser för univariata\n tidsserier, inklusive exponentiell utjämning med tillståndsmodeller och\n automatisk ARIMA-modellering.',
        'Univariate betyder univariat. Metoderna och ARIMA har jämförts med källan.'),
}

def main():
    with (ROOT / '.ddtp-workbench-stage.lock').open('a') as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        batch = ROOT / 'DDTP-archive-yeager-reviewed-476.json'
        old = {r['package']: r for r in json.loads(batch.read_text())}
        evidence = {r['package']: r for r in json.loads(EVIDENCE.read_text())}
        journal = ROOT / 'DDTP-archive-yeager-submissions.jsonl'
        receipts = {r['package']: r for r in map(json.loads, journal.read_text().splitlines())}
        path = ROOT / 'DDTP-archive-replacements.json'
        manifest = json.loads(path.read_text())
        jobs = []
        for name, (short, long, note) in FIXES.items():
            if name in manifest or evidence[name]['batch'] != batch.name:
                continue
            row = old[name]
            if receipts.get(name, {}).get('status') in ('attempt_started', 'saved_verified'):
                raise ValueError(name + ': reconcile prior write first')
            if sha(row['original_short'], row['original_long']) != row['source_sha256']:
                raise ValueError(name + ': source mismatch')
            revised = dict(row, candidate_short=short, candidate_long=long)
            old_hash, new_hash = candidate_sha(row), candidate_sha(revised)
            if old_hash == new_hash or evidence[name]['candidate_sha256'] != old_hash:
                raise ValueError(name + ': revision mismatch')
            flag(name, 'manual_hold', 'Incorrect Swedish superseded by source-compared revision.',
                 row['source_sha256'], old_hash)
            manifest[name] = dict(old_batch=batch.name, old_candidate_sha256=old_hash,
                source_sha256=row['source_sha256'], new_candidate_sha256=new_hash, note=note)
            entry = dict(package=name, source_sha256=row['source_sha256'],
                candidate_sha256=new_hash, item=revised, status='compared',
                protocol='local-assistant-source-v1', manual_note=note,
                compared_at=time.time(), timestamp=time.time(), origin=batch.name)
            jobs.append((revised, entry))
        if jobs:
            write_json(path, manifest)
            stage(jobs)
            for _, entry in jobs:
                append(entry)
        print('Source-compared replacements prepared', len(jobs))

if __name__ == '__main__':
    main()
