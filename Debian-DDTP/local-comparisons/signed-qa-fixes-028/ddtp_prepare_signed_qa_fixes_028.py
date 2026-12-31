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
REPLACEMENTS={
 'libdevmapper1.02.1':('användarutrymmesbibliotek för Linuxkärnans Device Mapper',
    [('volymhantering. Kunskapen om\n  enheternas underliggande indelning finns i användarutrymmet. Den är därför\n  användbar både för LVM, programvaru-RAID och andra drivrutiner som skapar',
      ('volymhantering. Informationen om de underliggande enheternas struktur '
       'finns i användarutrymmet. Det gör drivrutinen användbar för såväl LVM och '
       'programvaru-RAID som andra drivrutiner som skapar'))]),
}

def main():
    release=json.loads((ROOT/'DDTP-signed-qa-status.json').read_text())['release_sha256']
    out=[]
    for inv in sorted((ROOT/'.ddtp-signed-qa'/release).glob('DDTP-signed-qa-inventory-???.json')):
        raw=inv.read_bytes()
        for old in json.loads(raw):
            name=old['package']
            if name not in REPLACEMENTS:continue
            assert sha(old['original_short'],old['original_long'])==old['source_sha256']
            assert not requires_scope_review(old['original_short'],old['original_long'])
            assert not RISK.search(old['original_short']+' '+old['original_long'])
            short,changes=REPLACEMENTS[name]
            long=old['candidate_long']
            for before,after in changes:
                if long.count(before)!=1:raise ValueError('Replacement differs: '+name)
                import textwrap
                after=textwrap.fill(after,width=72,subsequent_indent='  ',
                                    break_long_words=False,break_on_hyphens=False)
                after=after.replace('volymhantering. ', 'volymhantering.\n  ', 1)
                long=long.replace(before,after)
            row=dict(old,candidate_short=short,candidate_long=long,
                signed_previous_sha256=candidate_sha(old),previous_sha256=candidate_sha(old),
                signed_inventory=inv.name,signed_inventory_sha256=hashlib.sha256(raw).hexdigest(),
                release_sha256=release,advisory_only=True,language_checked=True,second_pass_checked=False,
                review_note='Clarified device layout as the structure of the underlying devices.' )
            validate(row)
            assert not structure_issues(row['original_long'],row['candidate_long'])
            assert not issues(row)
            out.append(row)
    assert {r['package'] for r in out}==set(REPLACEMENTS)
    with (ROOT/'DDTP-signed-qa-fixes-028.json').open('x') as f:
        json.dump(out,f,ensure_ascii=False,indent=2);f.write('\n')
    print('Prepared',len(out),'signed corrections')

if __name__=='__main__':main()
