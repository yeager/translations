#!/usr/bin/env python3
"""Compare published X11 and development-header descriptions with their sources."""
import hashlib,json
from pathlib import Path
from ddtp_queue_correct_worker import sha,candidate_sha
from ddtp_queue_review_corrected import canon
from ddtp_send_parallel import validate
from ddtp_structure_gate import structure_issues
from ddtp_surface_language import issues
from ddtp_content_scope import requires_scope_review
from ddtp_local_translate import RISK
ROOT=Path(__file__).resolve().parent
NAMES=('libpsl-dev','libssh2-1-dev','libxfixes-dev','libxi-dev')
def main():
 status=json.loads((ROOT/'DDTP-signed-qa-status.json').read_text())
 release=status['release_sha256'];folder=ROOT/'.ddtp-signed-qa'/release
 obs=json.loads((ROOT/'DDTP-header-public-observations-178.json').read_text())
 found={}
 for path in folder.glob('DDTP-signed-qa-inventory-???.json'):
  for r in json.loads(path.read_text()):
   if r['package'] in NAMES:found[r['package']]=(r,path)
 result=[]
 for name in NAMES:
  old,path=found[name];p=obs[name]
  assert canon(p['short_trans'])==canon(old['candidate_short'])
  assert canon(p['long_trans'])==canon(old['candidate_long'])
  assert sha(old['original_short'],old['original_long'])==old['source_sha256']
  assert not requires_scope_review(old['original_short'],old['original_long'])
  assert not RISK.search(old['original_short']+' '+old['original_long'])
  short=old['candidate_short'].replace('utvecklingshuvudfiler','headerfiler för utveckling')
  long=old['candidate_long']
  long=long.replace('utvecklingshuvudfilerna','headerfilerna').replace('utvecklingshuvudfiler','headerfiler för utveckling')
  if name in ('libxfixes-dev','libxi-dev'):
   assert 'Utvecklare har sannolikt liten nytta' in long
   long=long.replace('Utvecklare har sannolikt liten nytta','Den som inte utvecklar program har sannolikt liten nytta')
  if name=='libxi-dev':
   assert 'och att ansluta enheter under drift.' in long
   long=long.replace('och att ansluta enheter under drift.','samt att ansluta och koppla från enheter under drift.')
  if name=='libpsl-dev':
   long=long.replace('superkakor','supercookies')
  row=dict(old,candidate_short=short,candidate_long=long,signed_previous_sha256=candidate_sha(old),
   previous_sha256=candidate_sha(old),signed_inventory=path.name,
   signed_inventory_sha256=hashlib.sha256(path.read_bytes()).hexdigest(),
   release_sha256=release,advisory_only=True,language_checked=True,second_pass_checked=False,
   review_note='Källjämförelse av headerfiler och villkoren för användning av paketet.')
  validate(row)
  assert candidate_sha(row)!=candidate_sha(old)
  assert not structure_issues(row['original_long'],long) and not issues(row),(name,issues(row))
  result.append(row)
 dest=ROOT/'DDTP-signed-qa-fixes-019.json'
 if dest.exists():raise FileExistsError(dest)
 dest.write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
 print('Prepared',len(result),'source-compared corrections')
if __name__=='__main__':main()
