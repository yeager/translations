import fcntl,json,time
from pathlib import Path
from ddtp_send_parallel import verify_description,dc
from ddtp_workbench_semantic_stage import ROOT,EVIDENCE,stage,source_held
from ddtp_queue_correct_worker import candidate_sha
p=Path(__file__).resolve().parent
rows=json.loads((p/'draft.json').read_text())
pending={x['package'] for x in dc.DDTSSClient('sv').get_package_statuses()['pending_review']}
skipped=[r['package'] for r in rows if r['package'] in pending]
rows=[r for r in rows if r['package'] not in pending]
print('Already pending review:',skipped,flush=True)
eligible=[]
for r in rows:
 desc,published=verify_description(r,delay=2,with_publication=True)
 assert desc==r['description_id']
 if published:
  print('Already published:',r['package'],flush=True)
  continue
 eligible.append(r)
rows=eligible
with (ROOT/'.ddtp-workbench-stage.lock').open('a') as lock:
 fcntl.flock(lock,fcntl.LOCK_EX)
 existing={x['package'] for x in json.loads(EVIDENCE.read_text())}
 assert all(r['package'] not in existing and not source_held(r) for r in rows)
 notes={
  'golang-github-lestrrat-go-strftime-dev':'Compared source; restored literal %f and %L format specifiers and clarified the Go library description.',
  'dh-dlopenlibdeps':'Compared source; restored the exact Debian substitution variable and corrected the Swedish prose.',
  'libxstrp4-camlp4-dev':'Compared source; restored literal OCaml interpolation and formatting examples and list structure.'
 }
 stage([(r,dict(manual_note=notes[r['package']],compared_at=time.time())) for r in rows])
print('Staged',len(rows),'source-compared revisions')
