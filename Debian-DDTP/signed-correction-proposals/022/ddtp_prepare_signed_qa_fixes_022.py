import hashlib,json,re
from pathlib import Path
from ddtp_queue_correct_worker import sha,candidate_sha
from ddtp_send_parallel import validate
from ddtp_structure_gate import structure_issues
from ddtp_surface_language import issues
from ddtp_content_scope import requires_scope_review
from ddtp_local_translate import RISK
root=Path(__file__).resolve().parent
release=json.loads((root/'DDTP-signed-qa-status.json').read_text())['release_sha256']
audit={r['package']:r for r in json.loads((root/'DDTP-signed-alternative-qa-009.json').read_text())}
out=[]
for inv in sorted((root/'.ddtp-signed-qa'/release).glob('DDTP-signed-qa-inventory-???.json')):
 raw=inv.read_bytes()
 for old in json.loads(raw):
  name=old['package']
  if name not in ('aptitude','libkf6unitconversion6'):continue
  assert candidate_sha(old)==candidate_sha(audit[name])
  assert sha(old['original_short'],old['original_long'])==old['source_sha256']
  assert not requires_scope_review(old['original_short'],old['original_long'])
  assert not RISK.search(old['original_short']+' '+old['original_long'])
  parts=re.split(r'\n +\.\n',old['candidate_long'])
  extra='Detta paket innehåller datafilerna' if name=='aptitude' else 'Detta paket innehåller översättningarna.'
  assert sum(extra in p for p in parts)==1
  candidate='\n .\n'.join(p for p in parts if extra not in p)
  row=dict(old,candidate_long=candidate,signed_previous_sha256=candidate_sha(old),
   previous_sha256=candidate_sha(old),signed_inventory=inv.name,signed_inventory_sha256=hashlib.sha256(raw).hexdigest(),
   release_sha256=release,advisory_only=True,language_checked=True,second_pass_checked=False,
   review_note='Extra paragraph absent from the English source removed.')
  validate(row)
  assert not structure_issues(row['original_long'],row['candidate_long'])
  assert not issues(row)
  out.append(row)
assert len(out)==2
with (root/'DDTP-signed-qa-fixes-022.json').open('x') as f:json.dump(out,f,ensure_ascii=False,indent=2);f.write('\n')
print('Prepared',len(out))
