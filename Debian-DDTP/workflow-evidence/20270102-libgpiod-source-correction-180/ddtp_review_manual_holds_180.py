#!/usr/bin/env python3
"""Compare held drafts with current signed English without changing live or held jobs."""
import hashlib,json,re,subprocess,sys,textwrap
from pathlib import Path
from ddtp_current_description_index import package_index
from ddtp_offline_review import ROOT,SPOOL
from ddtp_build_debian_fallback import INDEX
from ddtp_signed_published_sources import signed_pairs
from ddtp_queue_correct_worker import sha,candidate_sha
from ddtp_send_parallel import validate
from ddtp_structure_gate import structure_issues
from ddtp_surface_language import issues

SNAPSHOT=ROOT/'DDTP-offline-direct-review-180.json'
EXPECTED='154884c7ecd62c58636b5016b073ac888476c6dd46f5ac7de7efcc17603b1fee'
TEXT={'libgpiod3': ('C-bibliotek för hantering av Linux GPIO-enheter – delade bibliotek', ['libgpiod kapslar in ioctl-anropen och datastrukturerna bakom ett enkelt API. Detta nya gränssnitt för teckenenheter garanterar att alla tilldelade resurser frigörs när enhetsfilens deskriptor stängs. Det tillför också funktioner som saknas i det föråldrade sysfs-gränssnittet, till exempel bevakning av händelser, samtidig inställning eller avläsning av flera värden och GPIO med open-source- eller open-drain-utgångar.', 'Detta paket innehåller de delade bibliotek som behövs.'])}

def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()

def main():
 assert digest(SNAPSHOT)==EXPECTED
 rows=json.loads(SNAPSHOT.read_text())
 index=package_index();signed=signed_pairs()
 release=digest(INDEX/'InRelease')
 batch_rows=[];evidence=[]
 for row in rows:
  name=row['package'];item=row['item'];md5=item['description_md5']
  assert md5 in index.get(name,set()) and md5 not in signed
  assert hashlib.md5((item['original_short']+'\n'+item['original_long']+'\n').encode()).hexdigest()==md5
  assert sha(item['original_short'],item['original_long'])==row['source']
  assert candidate_sha(item)==row['candidate']
  short,paras=TEXT[name]
  def fmt(p):
   if '\n' in p:
    first,rest=p.split('\n',1)
    return textwrap.fill(first,79,initial_indent=' ',subsequent_indent=' ',break_long_words=False)+'\n'+textwrap.fill(rest.strip(),77,initial_indent='  ',subsequent_indent='    ',break_long_words=False)
   return textwrap.fill(p,79,initial_indent=' ',subsequent_indent=' ',break_long_words=False,break_on_hyphens=False)
  long='\n .\n'.join(fmt(p) for p in paras)
  revised=dict(item,candidate_short=short,candidate_long=long,language_checked=True,second_pass_checked=False,advisory_only=True)
  validate(revised)
  assert not structure_issues(item['original_long'],long) and not issues(revised)
  batch_rows.append(revised)
  evidence.append(dict(package=name,source_sha256=row['source'],prior_candidate_sha256=row['candidate'],
    candidate_sha256=candidate_sha(revised),description_md5=md5,signed_release_sha256=release,
    source_verified_in_signed_index=True,signed_swedish_present=False,
    independent_account_review=False,live_submission=False,prior_hold=row['prior_hold'],
    note=('English source names both treeview and formcard; both retained.' if name.startswith('qml6-') else
          'Complete English and Swedish text compared, including identifiers and paragraph coverage.')))
 token=hashlib.sha256(json.dumps(batch_rows,sort_keys=True,ensure_ascii=False).encode()).hexdigest()[:20]
 batch=SPOOL/('batch-'+token+'.json')
 if not batch.exists():batch.write_text(json.dumps(batch_rows,ensure_ascii=False,indent=2)+'\n')
 subprocess.run([sys.executable,str(ROOT/'ddtp_alla_granskningar.py'),str(batch),'--reuse'],check=True,cwd=ROOT,timeout=900)
 report=json.loads(batch.with_name(batch.stem+'-alla-granskningar.json').read_text())
 assert report['batch_sha256']==digest(batch)
 checks={r['package']:r for r in report['rows']}
 for e in evidence:
  q=checks[e['package']]
  assert q['source_sha256']==e['source_sha256'] and q['candidate_sha256']==e['candidate_sha256']
  assert q['all_five_reports_current'] and not q['lint_errors']
 out=ROOT/'DDTP-manual-hold-review-180-evidence.json'
 out.write_text(json.dumps(dict(batch=batch.name,batch_sha256=digest(batch),rows=evidence),ensure_ascii=False,indent=2)+'\n')
 print('Verified local comparisons',len(evidence),'batch',batch.name)
if __name__=='__main__':main()
