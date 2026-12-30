#!/usr/bin/env python3
"""Correct the Wayland development-header and non-developer descriptions."""
import hashlib,json,re
from pathlib import Path
from ddtp_queue_correct_worker import sha,candidate_sha
from ddtp_queue_review_corrected import canon
from ddtp_send_parallel import validate
from ddtp_structure_gate import structure_issues
from ddtp_surface_language import issues
from ddtp_content_scope import requires_scope_review
from ddtp_local_translate import RISK
ROOT=Path(__file__).resolve().parent
def main():
 release=json.loads((ROOT/'DDTP-signed-qa-status.json').read_text())['release_sha256']
 folder=ROOT/'.ddtp-signed-qa'/release
 obs=json.loads((ROOT/'DDTP-header-public-observations-180.json').read_text())['libwayland-dev']
 matches=[(r,p) for p in folder.glob('DDTP-signed-qa-inventory-???.json')
          for r in json.loads(p.read_text()) if r['package']=='libwayland-dev']
 assert len(matches)==1
 old,path=matches[0]
 assert canon(obs['short_trans'])==canon(old['candidate_short'])
 assert canon(obs['long_trans'])==canon(old['candidate_long'])
 assert sha(old['original_short'],old['original_long'])==old['source_sha256']
 assert not requires_scope_review(old['original_short'],old['original_long'])
 assert not RISK.search(old['original_short']+' '+old['original_long'])
 long=old['candidate_long'].replace('utvecklingshuvudfilerna','headerfilerna')
 long,n=re.subn(r'Utvecklare har\s+sannolikt liten nytta av detta paket\.',
               'Den som inte utvecklar program har sannolikt liten nytta av detta paket.',long)
 assert n==1 and long!=old['candidate_long']
 import textwrap
 long='\n .\n'.join(textwrap.fill(' '.join(p.split()),79,initial_indent=' ',subsequent_indent=' ',
     break_long_words=False,break_on_hyphens=False) for p in re.split(r'\n[ \t]*\.[ \t]*\n',long))
 row=dict(old,candidate_long=long,signed_previous_sha256=candidate_sha(old),
  previous_sha256=candidate_sha(old),signed_inventory=path.name,
  signed_inventory_sha256=hashlib.sha256(path.read_bytes()).hexdigest(),
  release_sha256=release,advisory_only=True,language_checked=True,second_pass_checked=False,
  review_note='Källjämförelse av development headers och non-developers.')
 validate(row)
 assert not structure_issues(row['original_long'],long) and not issues(row)
 dest=ROOT/'DDTP-signed-qa-fixes-020.json'
 if dest.exists():raise FileExistsError(dest)
 dest.write_text(json.dumps([row],ensure_ascii=False,indent=2)+'\n')
 print('Prepared Wayland correction')
if __name__=='__main__':main()
