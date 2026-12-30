#!/usr/bin/env python3
"""Prepare source-compared corrections for two published descriptions."""
import json
from pathlib import Path
from ddtp_current_submitted_revisions import current_submitted_index
from ddtp_queue_correct_worker import candidate_sha,sha
from ddtp_queue_review_corrected import canon
from ddtp_send_parallel import validate
from ddtp_structure_gate import structure_issues
from ddtp_surface_language import issues
ROOT=Path(__file__).resolve().parent
NOTES={'libbsd-dev':'Compared API symbol list and translated its explanatory annotations and header-file terminology.',
       'libapache2-mod-wsgi-py3':'Preserved the exact mod_wsgi module identifier in the opening sentence.'}
def main():
 records,rows=current_submitted_index(ROOT)
 obs=json.loads((ROOT/'DDTP-public-flagged-observations-176.json').read_text())
 result=[];proofs=[]
 for name,note in NOTES.items():
  old=rows[name];p=obs[name]
  assert records[name]['description_id']==p['description_id']
  assert canon(old['candidate_short'])==canon(p['short_trans'])
  assert canon(old['candidate_long'])==canon(p['long_trans'])
  target=old['candidate_long']
  if name=='libbsd-dev':
   for a,b in [('ELF and a.out support','stöd för ELF och a.out'),
               ('initialized via libbsd-ctor or setproctitle_init','initieras via libbsd-ctor eller setproctitle_init'),
               ('huvudfilerna från glibc','headerfilerna i glibc')]:
    assert a in target,(name,a)
    target=target.replace(a,b)
  else:
   assert 'Mod_wsgi-adaptern' in target
   target=target.replace('Mod_wsgi-adaptern','Adaptern mod_wsgi',1)
  row=dict(old,candidate_long=target,previous_sha256=candidate_sha(old),review_note=note)
  validate(row)
  assert not structure_issues(row['original_long'],target) and not issues(row),(name,issues(row))
  assert sha(row['original_short'],row['original_long'])==row['source_sha256']
  result.append(row);proofs.append(dict(package=name,source_sha256=row['source_sha256'],
   previous_candidate_sha256=candidate_sha(old),candidate_sha256=candidate_sha(row),
   method='local_assistant_source_comparison',note=note))
 for filename,value in [('DDTP-source177-public-corrections.json',result),
                        ('DDTP-source177-public-correction-evidence.json',proofs)]:
  path=ROOT/filename
  if path.exists():raise FileExistsError(path)
  path.write_text(json.dumps(value,ensure_ascii=False,indent=2)+'\n')
if __name__=='__main__':main()
