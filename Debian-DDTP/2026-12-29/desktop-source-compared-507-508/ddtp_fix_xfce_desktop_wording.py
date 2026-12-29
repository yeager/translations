#!/usr/bin/env python3
"""Replace the held Xfce draft's ambiguous laptop wording."""
import fcntl
import json
import time
from pathlib import Path
from ddtp_package_flags import flag
from ddtp_queue_correct_worker import candidate_sha
from ddtp_workbench_semantic_stage import ROOT, stage

def main():
    with (ROOT/'.ddtp-workbench-stage.lock').open('a') as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        rows = json.loads((ROOT/'DDTP-archive-yeager-reviewed-507.json').read_text())
        old = next(r for r in rows if r['package'] == 'xfce4-power-manager-data')
        if 'bärbara användare' not in old['candidate_long'].replace('\n ', ' '):
            raise ValueError('Expected wording missing')
        row = dict(old, candidate_long=old['candidate_long'].replace(
            'bärbara användare', 'användare av bärbara datorer'))
        import textwrap
        parts = row['candidate_long'].split('\n .\n')
        row['candidate_long'] = '\n .\n'.join(textwrap.fill(' '.join(p.split()), 79,
            initial_indent=' ', subsequent_indent=' ', break_long_words=False,
            break_on_hyphens=False) for p in parts)
        flag(old['package'], 'manual_hold', 'Superseded ambiguous laptop wording.',
             old['source_sha256'], candidate_sha(old))
        entry = dict(package=row['package'], source_sha256=row['source_sha256'],
                     candidate_sha256=candidate_sha(row), compared_at=time.time(),
                     manual_note='Bärbara datorer och inställningar för stationära datorer kontrollerade.')
        stage([(row, entry)])

if __name__ == '__main__':
    main()
