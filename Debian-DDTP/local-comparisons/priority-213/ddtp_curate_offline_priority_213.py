#!/usr/bin/env python3
"""Correct eleven source-compared drafts, then run all local QA tools."""
import hashlib
import json
import subprocess
import sys
import textwrap
import time
from ddtp_offline_review import ROOT, SPOOL, connect
from ddtp_queue_correct_worker import sha, candidate_sha
from ddtp_send_parallel import validate
from ddtp_structure_gate import structure_issues
from ddtp_surface_language import issues

# Exact source revisions and source-compared translations.
EXPECTED_SOURCE = {'libaec0': 'ad6c36ab6ecfc5301982a596e7ed9ccfc02cb5d25c67edd346b30be5f643dc7a', 'libappstream-glib8': '837a9d9d023cd4d74cc81bf3e59ad372786ecf21c5e66a9416512d5f12368437', 'libiterator-perl': '17a06c9793eb0e6dd6c373efcba68c9a955221664b917478bcb22b4c56bc49b4'}
TEXT = {'libaec0': ['Bibliotek för adaptiv entropikodning', ['Libaec erbjuder snabb förlustfri komprimering av 1 till 32 bitars signerade eller osignerade heltal (sampel). Biblioteket uppnår bästa resultat för data med låg entropi, som ofta förekommer i data från rymdbildinstrument eller numeriska modellutdata från väder- eller klimatsimuleringar. Även om representationer med flyttal inte stöds direkt kan de också kodas effektivt genom att gruppera exponenter och mantissa.', 'Libaec implementerar Golomb Rice-kodning enligt definitionen i Space Data System Standard-dokumenten 121.0-B-2 [1] och 120.0-G-2[2].']], 'libappstream-glib8': ['GNOME-bibliotek för åtkomst till AppStream-tjänster', ['AppStream är ett distributionsöverskridande initiativ för att skapa och dela metadata om programvarukomponenter som finns tillgängliga i en distributions paketförråd.', 'Det här paket innehåller ett GObject-baserat bibliotek för att läsa och skriva AppStream XML-metadata och hämta ytterligare data såsom skärmdumpar.', 'Till skillnad från libappstream använder det här biblioteket inte någon cache på disken utan läser data direkt från XML- eller DEP-11 YAML-filerna.']], 'libiterator-perl': ['Perl-implementering av iteratorer', ['Iterator är avsedd att vara den definitiva implementeringen av iteratorer, som populariserats av Mark Jason Dominus föreläsningar och senaste bok (Higher Order Perl, Morgan Kauffman, 2005).', 'En "iterator" är ett objekt som representeras som ett kodblock som genererar "nästa värde" i en sekvens och som vanligtvis implementeras som en slutning. När du behöver ett värde att arbeta med hämtar du det från iteratorn. Om det är beroende av andra iteratorer hämtar det värden från dem när det behövs. Iteratorer kan kedjas ihop (se Iterator::Util för funktioner som hjälper dig att göra just det), köa arbete som ska utföras men inte utföra det förrän ett värde behövs i början av kedjan. Vid den tidpunkten hämtas ett datavärde genom kedjan.']]}

def main():
 db = connect()
 selected = []
 for name, (short, paras) in TEXT.items():
  row = db.execute("SELECT source,candidate,item,rank,release FROM jobs WHERE package=? AND source=? AND status IN ('model_pending','needs_check','assistant_compared') ORDER BY CASE WHEN status IN ('model_pending','needs_check') THEN 0 ELSE 1 END,rank LIMIT 1", (name, EXPECTED_SOURCE[name])).fetchone()
  if not row:
   continue
  source, old, raw, rank, release = row
  item = json.loads(raw)
  if sha(item['original_short'],item['original_long']) != source or candidate_sha(item) != old:
   raise ValueError('Revision mismatch: '+name)
  long = '\n .\n'.join(textwrap.fill(p,79,initial_indent=' ',subsequent_indent=' ',break_long_words=False,break_on_hyphens=False) for p in paras)
  revised = dict(item,candidate_short=short,candidate_long=long,language_checked=True,second_pass_checked=False,advisory_only=True)
  validate(revised)
  if structure_issues(item['original_long'],long) or issues(revised):
   raise ValueError('Language gate: '+name+' '+str(issues(revised)))
  selected.append((name,source,old,revised,rank,release))
 if not selected:
  return
 rows=[r[3] for r in selected]
 token=hashlib.sha256(json.dumps(rows,sort_keys=True,ensure_ascii=False).encode()).hexdigest()[:20]
 batch=SPOOL/('batch-'+token+'.json')
 if not batch.exists():
  batch.write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
 subprocess.run([sys.executable,str(ROOT/'ddtp_alla_granskningar.py'),str(batch)],check=True,cwd=ROOT,timeout=900)
 report=json.loads(batch.with_name(batch.stem+'-alla-granskningar.json').read_text())
 assert report['batch_sha256']==hashlib.sha256(batch.read_bytes()).hexdigest()
 checks={r['package']:r for r in report['rows']}
 with db:
  for name,source,old,item,rank,release in selected:
   q=checks[name]; new=candidate_sha(item)
   if not q['all_five_reports_current'] or q['lint_errors'] or q['candidate_sha256']!=new or q['source_sha256']!=source:
    print(name,'QA rejected',flush=True)
    continue
   updated=db.execute("UPDATE jobs SET status='superseded' WHERE package=? AND source=? AND candidate=? AND status IN ('model_pending','needs_check','assistant_compared')",(name,source,old)).rowcount
   if not updated:continue
   entry=dict(package=name,source_sha256=source,candidate_sha256=new,item=item,status='local_assistant_compared',compared_at=time.time(),independent_account_review=False,manual_note='Assistant compared the complete source and corrected Swedish text, including technical names and paragraph coverage.')
   if new==old:
    db.execute("UPDATE jobs SET status='assistant_compared',item=?,evidence=?,retry=0 WHERE package=? AND source=? AND candidate=?",(json.dumps(item,ensure_ascii=False),json.dumps(entry,ensure_ascii=False),name,source,new))
   else:
    db.execute("INSERT OR IGNORE INTO jobs(package,source,candidate,rank,release,item,status,evidence) VALUES(?,?,?,?,?,?,'assistant_compared',?)",(name,source,new,rank,release,json.dumps(item,ensure_ascii=False),json.dumps(entry,ensure_ascii=False)))
   print(name,'local comparison recorded',flush=True)
 db.close()

if __name__=='__main__':main()
