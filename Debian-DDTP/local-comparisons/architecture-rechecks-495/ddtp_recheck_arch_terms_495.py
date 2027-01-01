#!/usr/bin/env python3
"""Requeue locally held architecture terminology for fresh semantic review."""
import json,re,sqlite3
from ddtp_offline_review import ROOT,source_held
from ddtp_current_description_index import package_index
from ddtp_model_account_review import segments
from ddtp_queue_correct_worker import sha,candidate_sha
from ddtp_content_scope import requires_scope_review
from ddtp_local_translate import RISK
from ddtp_package_flags import blocked_revisions

def main():
 current=package_index();blocked=blocked_revisions()
 db=sqlite3.connect(ROOT/'.ddtp-offline-review/queue.sqlite3')
 db.execute('CREATE TABLE IF NOT EXISTS architecture_rechecks (package TEXT, source TEXT, candidate TEXT, PRIMARY KEY(package,source,candidate))')
 audit=[]
 with db:
  for p,s,c,raw,ev in db.execute("SELECT package,source,candidate,item,evidence FROM jobs WHERE status='needs_check' ORDER BY rank").fetchall():
   i=json.loads(raw);e=json.loads(ev or '{}');v=e.get('separate_local_comparison',{})
   bad=[x for x in v.get('segments',[]) if x.get('verdict')!='equivalent']
   if (not bad or v.get('model')!='qwen3-local' or v.get('passed') is not False
       or i.get('live_source_checked') or i.get('description_md5') not in current.get(p,set())
       or sha(i['original_short'],i['original_long'])!=s or candidate_sha(i)!=c
       or (p,s,c) in blocked or source_held(i)
       or requires_scope_review(i['original_short'],i['original_long'])
       or RISK.search(i['original_short']+' '+i['original_long'])):continue
   pairs=segments(i)
   if not all(isinstance(x.get('index'),int) and 0<=x['index']<len(pairs)
       and re.search(r'architecture[- ]independent',pairs[x['index']][0],re.I)
       and re.search(r'arkitekturoberoende|gemensamma för alla arkitekturer',pairs[x['index']][1],re.I)
       and 'arkitektur' in x.get('reason','').lower() for x in bad):continue
   if not db.execute('INSERT OR IGNORE INTO architecture_rechecks VALUES(?,?,?)',(p,s,c)).rowcount:continue
   db.execute("UPDATE jobs SET status='model_pending',retry=0,evidence=? WHERE package=? AND source=? AND candidate=? AND status='needs_check'",
      (json.dumps(dict(architecture_recheck=True,previous_evidence=e),ensure_ascii=False),p,s,c))
   audit.append(dict(package=p,source_sha256=s,candidate_sha256=c,previous_evidence=e))
 (ROOT/'DDTP-architecture-rechecks-495.json').write_text(json.dumps(audit,ensure_ascii=False,indent=2)+'\n')
 print('Requeued',len(audit),'for fresh comparison')
if __name__=='__main__':main()
