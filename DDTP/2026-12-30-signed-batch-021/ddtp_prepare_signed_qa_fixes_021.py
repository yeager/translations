"""Build source-compared proposals after checking the signed Debian index."""
import hashlib,json,pathlib
from ddtp_queue_correct_worker import sha,candidate_sha
from ddtp_send_parallel import validate
from ddtp_structure_gate import structure_issues
from ddtp_surface_language import issues
from ddtp_content_scope import requires_scope_review
from ddtp_local_translate import RISK
root=pathlib.Path(__file__).resolve().parent
release=json.loads((root/'DDTP-signed-qa-status.json').read_text())['release_sha256']
folder=root/'.ddtp-signed-qa'/release
proof=json.loads((root/'ddtp-signed-followup-2/index-verification.json').read_text())['packages']
sv=json.loads((root/'ddtp-signed-followup-2/swedish-index-check.json').read_text())['packages']
proposals={r['package']:r for d in ('ddtp-signed-followup','ddtp-signed-followup-2')
 for r in json.loads((root/d/'proposals.json').read_text())}
out=[]
for inv in folder.glob('DDTP-signed-qa-inventory-???.json'):
 raw=inv.read_bytes()
 for old in json.loads(raw):
  name=old['package']
  if name not in proposals:continue
  p=proposals[name]
  assert proof[name]['source_matches'] and sv[name]['state']=='signed_candidate'
  assert sha(old['original_short'],old['original_long'])==p['source_sha256']
  assert candidate_sha(old)==p['previous_sha256']
  assert not requires_scope_review(old['original_short'],old['original_long'])
  assert not RISK.search(old['original_short']+' '+old['original_long'])
  row=dict(old,candidate_short=p['candidate_short'],candidate_long=p['candidate_long'],
   signed_previous_sha256=candidate_sha(old),previous_sha256=candidate_sha(old),
   signed_inventory=inv.name,signed_inventory_sha256=hashlib.sha256(raw).hexdigest(),
   release_sha256=release,advisory_only=True,language_checked=True,second_pass_checked=False,
   review_note='Källjämförelse mot signerat Debian-index. Extrastycket saknar motsvarighet i engelskan.')
  validate(row)
  assert not structure_issues(row['original_long'],row['candidate_long'])
  assert not issues(row)
  out.append(row)
assert len(out)==len(proposals)==9
dest=root/'DDTP-signed-qa-fixes-021.json'
if dest.exists():raise FileExistsError(dest)
dest.write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
print('Prepared',len(out),'signed source-compared proposals')
