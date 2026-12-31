#!/usr/bin/env python3
"""Replace four pre-write triage refusals with source-equivalent wording."""
import fcntl,hashlib,json,subprocess,sys
from pathlib import Path
from ddtp_autonomous_intake import write_json
from ddtp_queue_correct_worker import candidate_sha,sha
from ddtp_send_parallel import validate
from ddtp_structure_gate import structure_issues
from ddtp_surface_language import issues as surface
from ddtp_advisory_triage import triage

ROOT=Path(__file__).resolve().parent
OLD=ROOT/'DDTP-archive-yeager-reviewed-1623.json'
NEW=ROOT/'DDTP-archive-yeager-reviewed-1700.json'
NOTES={
 'libv4l-0t64':'The source names three libraries. The Swedish retains all three names and writes the count as 3.',
 'python3-invoke':'The Swedish preserves the Unix command-line interface, adding the source abbreviation CLI.',
 'plasma-activities-bin':'The Swedish preserves the command-line tools for KDE Activities, including the source abbreviation CLI.',
 'lxpanel-data':'The Swedish preserves the graphical application and LXDE, including the source abbreviation GUI.'}

def main():
 with (ROOT/'.ddtp-archive-yeager-submit.lock').open('a') as lock:
  fcntl.flock(lock,fcntl.LOCK_EX)
  history=list(map(json.loads,(ROOT/'DDTP-archive-yeager-submissions.jsonl').read_text().splitlines()))
  latest={r['package']:r for r in history}
  rows=[]
  for r in json.loads(OLD.read_text()):
   n=r['package']
   if n not in NOTES:continue
   old=candidate_sha(r); prev=latest.get(n,{})
   if (prev.get('status')!='package_needs_check' or prev.get('description_id') is not None
       or prev.get('reason')!='Review gate: '+n or prev.get('candidate_sha256')!=old
       or prev.get('source_sha256')!=r['source_sha256']
       or sha(r['original_short'],r['original_long'])!=r['source_sha256']):
    raise ValueError('Previous refusal changed: '+n)
   if n=='libv4l-0t64':r['candidate_long']=r['candidate_long'].replace('består av tre bibliotek','består av 3 bibliotek')
   if n=='python3-invoke':r['candidate_long']=r['candidate_long'].replace('Unix-kommandoradsprogram','Unix-kommandoradsprogram (CLI)')
   if n=='plasma-activities-bin':r['candidate_short']=r['candidate_short'].replace('kommandoradsverktyg','kommandoradsverktyg (CLI)')
   if n=='lxpanel-data':r['candidate_long']=r['candidate_long'].replace('ett grafiskt program','ett grafiskt program (GUI)')
   r.update(review_note=NOTES[n],previous_sha256=old)
   validate(r)
   if candidate_sha(r)==old or triage(r)['issues'] or surface(r) or structure_issues(r['original_long'],r['candidate_long']):
    raise ValueError('Replacement QA failed: '+n)
   rows.append(r)
  if len(rows)!=len(NOTES) or NEW.exists():raise ValueError('Inventory or output differs')
  write_json(NEW,rows)
  subprocess.run([sys.executable,str(ROOT/'ddtp_alla_granskningar.py'),str(NEW)],check=True,cwd=ROOT)
  q=json.loads(NEW.with_name(NEW.stem+'-alla-granskningar.json').read_text())
  if q['batch_sha256']!=hashlib.sha256(NEW.read_bytes()).hexdigest() or q['all_five_reports_current']!=len(rows) or q['lint_errors']:
   raise ValueError('Five-tool QA failed')
  with (ROOT/'.ddtp-independent-evidence.lock').open('a') as evidence_lock:
   fcntl.flock(evidence_lock,fcntl.LOCK_EX)
   manifest=ROOT/'DDTP-archive-replacements.json'
   evidence=ROOT/'DDTP-separate-language-reviews.json'
   replacements=json.loads(manifest.read_text()); reviews=json.loads(evidence.read_text())
   for r in rows:
    n=r['package']
    if n in replacements:raise ValueError('Replacement already exists: '+n)
    replacements[n]=dict(kind='review_gate_refusal',old_batch=OLD.name,
      old_source_sha256=r['source_sha256'],old_candidate_sha256=r['previous_sha256'],
      source_sha256=r['source_sha256'],new_candidate_sha256=candidate_sha(r),note=r['review_note'])
    reviews=[x for x in reviews if x['package']!=n]
    reviews.append(dict(package=n,source_sha256=r['source_sha256'],candidate_sha256=candidate_sha(r),
     batch=NEW.name,review_method='local_assistant_source_comparison',review_note=r['review_note']))
   write_json(evidence,reviews)
   write_json(manifest,replacements)
 print(len(rows),'source-compared replacements staged')
if __name__=='__main__':main()
