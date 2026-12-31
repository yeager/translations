#!/usr/bin/env python3
"""Prepare source-bound Swedish corrections for a signed QA findings."""
import hashlib
import json
from pathlib import Path
from ddtp_queue_correct_worker import sha,candidate_sha
from ddtp_send_parallel import validate
from ddtp_structure_gate import structure_issues
from ddtp_surface_language import issues
from ddtp_content_scope import requires_scope_review
from ddtp_local_translate import RISK

ROOT=Path(__file__).resolve().parent
# Paragraphs present in the Swedish text but absent from the exact English source.
REMOVE = {
 'clamav-freshclam': 'Det här paketet hanterar främst systemkontot clamav. Det är knappast användbart utan paketet clamav eller clamav-daemon.',
 'php8.6-imagick': 'Detta är ett tomt paket som beror på standardversionen av PHP.',
}

def main():
    release=json.loads((ROOT/'DDTP-signed-qa-status.json').read_text())['release_sha256']
    out=[]
    for inv in sorted((ROOT/'.ddtp-signed-qa'/release).glob('DDTP-signed-qa-inventory-???.json')):
        raw=inv.read_bytes()
        for old in json.loads(raw):
            name=old['package']
            if name not in REMOVE:continue
            assert sha(old['original_short'],old['original_long'])==old['source_sha256']
            assert not requires_scope_review(old['original_short'],old['original_long'])
            assert not RISK.search(old['original_short']+' '+old['original_long'])
            import re
            short=old['candidate_short']
            parts=re.split(r'\n[ \t]*\.[ \t]*\n',old['candidate_long'])
            matches=[i for i,p in enumerate(parts) if ' '.join(p.split())==REMOVE[name]]
            if len(matches)!=1:raise ValueError('Paragraph differs: '+name)
            parts.pop(matches[0])
            long='\n  .\n'.join(parts)
            row=dict(old,candidate_short=short,candidate_long=long,
                signed_previous_sha256=candidate_sha(old),previous_sha256=candidate_sha(old),
                signed_inventory=inv.name,signed_inventory_sha256=hashlib.sha256(raw).hexdigest(),
                release_sha256=release,advisory_only=True,language_checked=True,second_pass_checked=False,
                review_note='Removed a Swedish paragraph absent from the exact English source.' )
            validate(row)
            assert not structure_issues(row['original_long'],row['candidate_long'])
            assert not issues(row)
            out.append(row)
    assert {r['package'] for r in out}==set(REMOVE)
    with (ROOT/'DDTP-signed-qa-fixes-033.json').open('x') as f:
        json.dump(out,f,ensure_ascii=False,indent=2);f.write('\n')
    print('Prepared',len(out),'signed corrections')

if __name__=='__main__':main()
