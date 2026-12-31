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
EXPECTED_SOURCE = {'okular-data': 'ca2df54d47b5bef721575c88ec03ce03cc3518f858b80c6e680ccf2ec532cada', 'libpython3.14-minimal': '047d1198d4680d5c10c9610e0b475ef2802ab7f4df6ccc14e7376a3909fdd391', 'nemo-data': '87cd2a7a21fe33ae2f111e1a59177eff1ffc7f9cade6563da60f6eaf629fb4e0', 'liblouis20': 'a8930bd864d818072cadb7fb67716e131a1b2143f0b4b73770a35113ee653beb', 'marco-common': 'f00250cbf5820a89ad7511643ba24447d4c39581732aa9e8f25865435e6c1898', 'qgis-providers': '91edb12e70de6c972a5502c29ba4de2819d17613d35f83fed865c0d96588db87', 'qgis-providers-common': 'cc3429f50d734d41481f74d542eb01ecc8d0ff2abcd6d46d4634c8607f83c7f8', 'ceph-mgr': 'b9fee2971e0de541a26a9911fc95e529af2e7a6abfa1da40c5044a55c840f6e0'}  # gitleaks:allow (public source hashes)
TEXT = {'okular-data': ['Universell dokumentvisare – datafiler', ['Okular är en universell dokumentvisare med stöd för avancerade dokumentfunktioner som kommentarer, formulär och inbäddade filer.', 'Detta paket innehåller arkitekturoberoende datafiler.']], 'libpython3.14-minimal': ['Minimal delmängd av språket Python (version 3.14)', ['Detta paket innehåller några grundläggande moduler. Det används normalt inte fristående utan som beroende för python3.14-minimal.']], 'nemo-data': ['Filhanterare och grafiskt skal för Cinnamon (datafiler)', ['Nemo är den officiella filhanteraren för skrivbordet Cinnamon. Det går att bläddra i kataloger, förhandsvisa filer och starta program som är associerade med dem. Nemo hanterar också ikonerna på Cinnamon-skrivbordet och fungerar med lokala och fjärranslutna filsystem.', 'Detta paket innehåller bilder, översättningsfiler och andra data som behövs av nemo.']], 'liblouis20': ['Bibliotek för punktskriftsöversättning – delade bibliotek', ['Liblouis översätter till och från punktskrift. Det stöder datorpunktskrift och litterär punktskrift, översättning med och utan förkortningar för många språk samt avstavning. Liblouis stöder även matematisk punktskrift (Nemeth och Marburg).', 'Detta paket innehåller delade bibliotek.']], 'marco-common': ['Lättviktig fönsterhanterare för GTK+ och MATE (gemensamma filer)', ['Marco är en liten fönsterhanterare som använder GTK+ för alla funktioner. Den utvecklas främst för MATE-skrivbordet.', 'Detta paket innehåller de arkitekturoberoende filerna.']], 'qgis-providers': ['Samling dataleverantörer för QGIS', ['QGIS är ett geografiskt informationssystem (GIS) som hanterar, analyserar och visar databaser med geografisk information.', 'Detta paket innehåller insticksmodulerna för dataleverantörer i QGIS.']], 'qgis-providers-common': ['Samling dataleverantörer för QGIS – arkitekturoberoende filer', ['QGIS är ett geografiskt informationssystem (GIS) som hanterar, analyserar och visar databaser med geografisk information.', 'Detta paket innehåller arkitekturoberoende filer för QGIS dataleverantörer.']], 'ceph-mgr': ['Hanterare för det distribuerade filsystemet Ceph', ['Ceph är ett mycket skalbart, distribuerat lagringssystem med öppen källkod som körs på standardmaskinvara och tillhandahåller objekt-, block- och filsystemslagring.', 'Detta paket innehåller hanteringsdemonen som tillhandahåller övergripande funktioner för hantering och övervakning.']]}

def main():
 db = connect()
 selected = []
 for name, (short, paras) in TEXT.items():
  row = db.execute("SELECT source,candidate,item,rank,release FROM jobs WHERE package=? AND source=? AND status IN ('model_pending','needs_check','qa_pending','assistant_compared','local_compared') ORDER BY CASE WHEN status IN ('model_pending','needs_check','qa_pending') THEN 0 ELSE 1 END,rank LIMIT 1", (name, EXPECTED_SOURCE[name])).fetchone()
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
   updated=db.execute("UPDATE jobs SET status='superseded' WHERE package=? AND source=? AND candidate=? AND status IN ('model_pending','needs_check','qa_pending','assistant_compared','local_compared')",(name,source,old)).rowcount
   if not updated:continue
   entry=dict(package=name,source_sha256=source,candidate_sha256=new,item=item,status='local_assistant_compared',compared_at=time.time(),independent_account_review=False,manual_note='Assistant compared the complete source and corrected Swedish text, including technical names and paragraph coverage.')
   if new==old:
    db.execute("UPDATE jobs SET status='assistant_compared',item=?,evidence=?,retry=0 WHERE package=? AND source=? AND candidate=?",(json.dumps(item,ensure_ascii=False),json.dumps(entry,ensure_ascii=False),name,source,new))
   else:
    db.execute("INSERT INTO jobs(package,source,candidate,rank,release,item,status,evidence) VALUES(?,?,?,?,?,?,'assistant_compared',?) ON CONFLICT(package,source,candidate) DO UPDATE SET item=excluded.item,evidence=excluded.evidence,status=excluded.status,retry=0 WHERE jobs.status='superseded'",(name,source,new,rank,release,json.dumps(item,ensure_ascii=False),json.dumps(entry,ensure_ascii=False)))
   print(name,'local comparison recorded',flush=True)
 db.close()

if __name__=='__main__':main()
