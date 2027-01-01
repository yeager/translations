"""Submit the source-compared dotenv owner correction after live checks."""
import fcntl,hashlib,json,time
from pathlib import Path
from ddtp_queue_correct_worker import dc,sha,candidate_sha,correct_one,append
from ddtp_send_parallel import validate
from ddtp_structure_gate import structure_issues
from ddtp_surface_language import issues
root=Path(__file__).resolve().parent
stem='DDTP-codex-markdown-discount-559'
r,=json.loads((root/(stem+'.json')).read_text())
qa=json.loads((root/(stem+'-alla-granskningar.json')).read_text())
assert qa['batch_sha256']==hashlib.sha256((root/(stem+'.json')).read_bytes()).hexdigest()
assert qa['all_five_reports_current']==1 and not qa['lint_errors']
assert not structure_issues(r['original_long'],r['candidate_long']) and not issues(r)
validate(r)
log=root/(stem+'-submissions.jsonl')
with (root/'.ddtp-archive-yeager-submit.lock').open('a') as lock:
 fcntl.flock(lock,fcntl.LOCK_EX)
 if log.exists() and log.stat().st_size:raise RuntimeError('Reconcile previous attempt')
 dc._XDG=Path.home()/'.config/ddtp-translate/accounts/yeager'
 c=dc.DDTSSClient('sv')
 if not c.is_logged_in('yeager'):raise RuntimeError('Session unavailable')
 page=c.get_review_page(r['package'])
 assert page['owner']=='yeager'
 assert sha(page['short_orig'],page['long_orig'])==r['source_sha256']
 prior=sha(page['short_trans'],page['long_trans'])
 assert prior==r['previous_candidate_sha256']
 base=dict(package=r['package'],description_id=r['description_id'],source_sha256=r['source_sha256'],
           candidate_sha256=candidate_sha(r),account='yeager')
 append(log,dict(base,status='attempt_started',timestamp=time.time()))
 try:
  result=correct_one(c,'yeager',dict(r,translation_sha256=prior),owner_edit=True,expected_owner='yeager')
  if result.get('status')!='saved':raise RuntimeError('Save unverified')
 except Exception as exc:
  append(log,dict(base,status='needs_check',error=type(exc).__name__,timestamp=time.time()));raise
 append(log,dict(base,status='saved_verified',timestamp=time.time()))
 print('Saved and read back',r['package'])
