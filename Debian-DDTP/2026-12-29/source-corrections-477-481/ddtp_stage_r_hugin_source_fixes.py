#!/usr/bin/env python3
"""Stage targeted source-compared fixes for the R and Hugin drafts."""
import fcntl
import json
import time

from ddtp_queue_correct_worker import candidate_sha, sha
from ddtp_workbench_semantic_stage import ROOT, LOG, EVIDENCE, append, complete_records, stage
from ddtp_autonomous_intake import write_json
from ddtp_package_flags import flag

FIXES = {
    'r-cran-gdata': (
        'GNU R-paket med verktyg för datamanipulation av Greg Warnes med flera',
        ' Detta paket med R-programmeringsverktyg skrevs av Gregory Warnes med\n kodbidrag från Ben Bolker och Thomas Lumley.\n .\n Paketet ingick tidigare i gregmisc-samlingen som paketerades för Debian\n under namnet r-cran-gregmisc.',
        'Källan anger kodbidrag från Bolker och Lumley samt Debian-namnet r-cran-gregmisc. Båda återges här.'),
    'r-cran-gplots': (
        'GNU R-paket med verktyg för att rita datadiagram av Greg Warnes med flera',
        ' Detta paket med R-programmeringsverktyg för att rita datadiagram skrevs av\n Gregory Warnes med kodbidrag från Ben Bolker och Thomas Lumley.\n .\n Paketet ingick tidigare i gregmisc-samlingen som paketerades för Debian\n under namnet r-cran-gregmisc.',
        'Källans plotting data återges som att rita datadiagram. Författare, bidragsgivare och paketnamn har jämförts.'),
    'r-cran-assertthat': (
        'GNU R med enkla för- och eftervillkor',
        ' Assertthat är en utökning av stopifnot() som gör det enkelt att ange\n för- och eftervillkor som koden ska uppfylla och samtidigt ger begripliga\n felmeddelanden så att användarna vet vad de har gjort fel.',
        'Källans pre and post conditions återges som för- och eftervillkor. Funktionsnamnet och felmeddelandenas syfte är bevarade.'),
    'hugin-data': (
        'Program för sammanfogning av panoramabilder – gemensamma datafiler',
        ' Hugin är ett program för att sammanfoga panoramabilder.\n .\n Paketet innehåller de datafiler som behövs av paketen hugin och\n hugin-tools.',
        'Källan beskriver sammanfogning av panoramabilder och anger hugin och hugin-tools. Paketnamnen har återställts ordagrant.'),
}

def main():
    with (ROOT / '.ddtp-workbench-stage.lock').open('a') as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        staged = {r['package'] for r in json.loads(EVIDENCE.read_text())}
        evidence = {r['package']: r for r in json.loads(EVIDENCE.read_text())}
        journal = ROOT / 'DDTP-archive-yeager-submissions.jsonl'
        receipts = {r['package']: r for r in map(json.loads, journal.read_text().splitlines())}
        replacements = ROOT / 'DDTP-archive-replacements.json'
        manifest = json.loads(replacements.read_text())
        latest = {r['package']: r for r in complete_records(LOG) if r.get('item')}
        jobs = []
        for name, (short, long, note) in FIXES.items():
            if name in staged and name != 'r-cran-gdata':
                continue
            if name == 'r-cran-gdata' and name in manifest:
                continue
            prior = latest[name]
            row = dict(prior['item'], candidate_short=short, candidate_long=long)
            if sha(row['original_short'], row['original_long']) != prior['source_sha256']:
                raise ValueError(name + ': source changed')
            if candidate_sha(row) == prior['candidate_sha256']:
                raise ValueError(name + ': unchanged')
            if name in staged:
                old = evidence[name]
                old_hash = old['candidate_sha256']
                if receipts.get(name, {}).get('status') in ('attempt_started', 'saved_verified'):
                    raise ValueError(name + ': prior write requires reconciliation')
                flag(name, 'manual_hold', 'Incorrect Swedish in prior draft; superseded.',
                     row['source_sha256'], old_hash)
                manifest[name] = dict(old_batch=old['batch'], old_candidate_sha256=old_hash,
                    source_sha256=row['source_sha256'], new_candidate_sha256=candidate_sha(row),
                    note=note)
            entry = dict(package=name, source_sha256=row['source_sha256'],
                         candidate_sha256=candidate_sha(row), item=row, status='compared',
                         protocol='local-assistant-source-v1', manual_note=note,
                         origin=LOG.name, compared_at=time.time(), timestamp=time.time())
            jobs.append((row, entry))
        if jobs:
            write_json(replacements, manifest)
            stage(jobs)
            for _, entry in jobs:
                append(entry)
        print('Source-compared corrections processed', len(jobs))

if __name__ == '__main__':
    main()
