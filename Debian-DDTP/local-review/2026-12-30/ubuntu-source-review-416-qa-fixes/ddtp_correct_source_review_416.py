#!/usr/bin/env python3
"""Correct wording and punctuation found in follow-up QA for review 416."""
import fcntl,json,re,textwrap,time
from ddtp_autonomous_intake import write_json
from ddtp_package_flags import flag
from ddtp_queue_correct_worker import candidate_sha,sha
from ddtp_workbench_semantic_stage import ROOT,EVIDENCE,stage,append
from ddtp_send_parallel import validate
from ddtp_structure_gate import structure_issues
from ddtp_advisory_triage import triage

NAMES={'open-iscsi','python3-debianbts','torsocks','ed'}

def fix(name, paragraphs):
 if name=='open-iscsi':
  paragraphs[2]=paragraphs[2].replace('tre laddningsbara moduler,','tre laddningsbara moduler:')
  paragraphs[3]=paragraphs[3].replace('kontrollplanet, däribland','kontrollplanet:')
 elif name=='python3-debianbts':
  paragraphs[0]=('Detta paket innehåller modulen debianbts. Den gör det möjligt att fråga '
                 'Debians BTS via dess SOAP-gränssnitt och returnerar svaret i Pythons egna datatyper.')
 elif name=='torsocks':
  paragraphs[0]=paragraphs[0].replace('100%','100 %')
 elif name=='ed':
  paragraphs[1]=paragraphs[1].replace('en begränsad ed som','en begränsad ed:')
  paragraphs[1]=paragraphs[1].replace('ed: endast','ed: den kan endast')
 return paragraphs

def main():
 with (ROOT/'.ddtp-archive-yeager-submit.lock').open('a') as submit_lock:
  fcntl.flock(submit_lock,fcntl.LOCK_EX)
  with (ROOT/'.ddtp-workbench-stage.lock').open('a') as stage_lock:
   fcntl.flock(stage_lock,fcntl.LOCK_EX)
   batch=ROOT/'DDTP-archive-yeager-reviewed-959.json'
   rows={r['package']:r for r in json.loads(batch.read_text())}
   evidence={r['package']:r for r in json.loads(EVIDENCE.read_text())}
   journal=ROOT/'DDTP-archive-yeager-submissions.jsonl'
   receipts={r['package']:r for r in map(json.loads,journal.read_text().splitlines())}
   manifest_path=ROOT/'DDTP-archive-replacements.json'
   manifest=json.loads(manifest_path.read_text())
   jobs=[]
   for name in sorted(NAMES):
    if name in manifest or evidence[name]['batch']!=batch.name:continue
    old=rows[name]
    if receipts.get(name,{}).get('status') in ('attempt_started','saved_verified'):
     raise ValueError(name+': reconcile prior write first')
    assert sha(old['original_short'],old['original_long'])==old['source_sha256']
    paras=re.split(r'\n[ \t]*\.[ \t]*\n',old['candidate_long'].strip())
    paras=[' '.join(p.split()) for p in paras]
    changed=fix(name,paras)
    long='\n .\n'.join(textwrap.fill(p,79,initial_indent=' ',subsequent_indent=' ',
                            break_long_words=False,break_on_hyphens=False) for p in changed)
    row=dict(old,candidate_long=long)
    validate(row)
    assert not structure_issues(row['original_long'],long)
    assert not triage(row)['issues'], (name,triage(row)['issues'])
    old_hash,new_hash=candidate_sha(old),candidate_sha(row)
    assert old_hash!=new_hash and evidence[name]['candidate_sha256']==old_hash
    flag(name,'manual_hold','Superseded after language QA and source comparison.',
         old['source_sha256'],old_hash)
    note='Corrected Swedish wording or punctuation after checking the source and QA warnings.'
    manifest[name]=dict(old_batch=batch.name,old_candidate_sha256=old_hash,
        source_sha256=row['source_sha256'],new_candidate_sha256=new_hash,note=note)
    entry=dict(package=name,source_sha256=row['source_sha256'],candidate_sha256=new_hash,
      item=row,status='compared',protocol='local-assistant-source-v1',manual_note=note,
      compared_at=time.time(),timestamp=time.time())
    jobs.append((row,entry))
   if jobs:
    write_json(manifest_path,manifest)
    stage(jobs)
    for _,entry in jobs:append(entry)
   print('Source-compared corrections',len(jobs),flush=True)

if __name__=='__main__':main()
