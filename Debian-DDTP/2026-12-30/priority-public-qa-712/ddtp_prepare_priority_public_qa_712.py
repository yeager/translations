#!/usr/bin/env python3
"""Build a read-only QA batch from the exact observed public translations."""
import json
from pathlib import Path
from ddtp_autonomous_intake import write_json
from ddtp_queue_correct_worker import sha

ROOT=Path(__file__).resolve().parent

def main():
    rows=[]
    for r in json.loads((ROOT/'DDTP-priority-public-audit-712.json').read_text()):
        if not r['published'] or sha(r['public_short'],r['public_long'])!=r['public_sha256']:
            raise ValueError('Public snapshot differs')
        if sha(r['original_short'],r['original_long'])!=r['source_sha256']:
            raise ValueError('Source snapshot differs')
        # The public HTML adds one display-space to each line.
        long='\n'.join(line[1:] if line.startswith(' ') else line
                       for line in r['public_long'].splitlines())
        rows.append(dict(package=r['package'],description_id=r['description_id'],
            source_sha256=r['source_sha256'],original_short=r['original_short'],
            original_long=r['original_long'],candidate_short=r['public_short'].strip(),
            candidate_long=long,public_sha256=r['public_sha256'],advisory_only=True))
    write_json(ROOT/'DDTP-priority-public-qa-712.json',rows)
    print('Prepared',len(rows),'public snapshots for QA')

if __name__=='__main__':main()
