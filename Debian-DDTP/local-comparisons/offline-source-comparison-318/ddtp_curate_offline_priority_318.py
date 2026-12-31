#!/usr/bin/env python3
"""Correct five source-compared drafts, then run all local QA tools."""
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
EXPECTED_SOURCE = {'clang-tidy': '77c5639b4a429e6261b8a47fba1f6b835b96a13e18ca1af443156c426c75aa75', 'libreoffice-evolution': '0ec2343ca31e7ce1a9451b4814406122d88d199217a6b9f371a99588fe1d1e73', 'libjsr305-java': '08c9e144639385a823a0c12541c7ccec249fd7f8f3aa4c9084e20e3cc32f9fad', 'libreoffice-uiconfig-base': '1f93dc4b7ed5ce9a8deecab2e07d7e1d5c55b35fcd1a6c3961b8550fadd6bcab', 'libyelp-1-0': 'e449901ed592670b7fd3f2049aee6baf9accf17556ce3bf15a0bc52ce3d58418', 'gnome-power-manager': '7b4fc4ec09d36cff2b7dcf4166e2aa1f5e4165ebab07922cb0cad1e09c55c714', 'qgis-common': '7e67a32f91fbcf1114961e9d94d75e2d742a7f1e8a22a2ed4fe6302e834c163d'}
TEXT = {'clang-tidy': ['Clang-baserat C++-lintreringsverktyg', ['Tillhandahåller ett utbyggbart ramverk för att diagnostisera och rätta vanliga programmeringsfel, såsom stilavvikelser, felaktig användning av gränssnitt eller buggar som kan härledas genom statisk analys. clang-tidy är modulärt och ger ett praktiskt gränssnitt för att skriva nya kontroller.', 'Detta är ett beroendepaket som tillhandahåller verktyget clang-tidy.']], 'libreoffice-evolution': ['Kontorssvit – stöd för Evolutions adressböcker', ['LibreOffice är en fullfjädrad kontorssvit som i stort sett kan ersätta Microsoft(R) Office.', 'Detta paket gör det möjligt för LibreOffice att komma åt Evolutions adressböcker. Du måste installera Evolution separat.']], 'libjsr305-java': ['Java-bibliotek med annoteringar för upptäckt av programvarufel', ['Detta bibliotek tillhandahåller en implementation av Java Specification Request 305. JSR-305 specificerar annoteringar för upptäckt av programvarufel. Dessa annoteringar kan användas för att automatiskt kontrollera att metoder fungerar som förväntat.']], 'libreoffice-uiconfig-base': ['Gränssnittsdata (”config”) för LibreOffice Base', ['LibreOffice är en fullfjädrad kontorssvit som i stort sett kan ersätta Microsoft(R) Office.', 'Detta paket innehåller intern konfiguration för olika gränssnittskomponenter. Den är inte avsedd att redigeras. Den har bara brutits ut så att andra paket kan vara beroende av den.', 'Du behöver vanligen inte installera detta paket manuellt. Det bör installeras automatiskt när andra paket behöver det.']], 'libyelp-1-0': ['Bibliotek för GNOME:s hjälpläsare', ['Yelp är hjälpläsaren för GNOME-skrivbordet. Yelp har ett enkelt grafiskt gränssnitt för att visa dokumentation i formaten DocBook, Mallard, HTML, man och info.', 'Detta bibliotek innehåller grafiska komponenter och verktyg för Yelp.']], 'gnome-power-manager': ['Visare för energistatistik för GNOME', ['GNOME Power Statistics visar detaljerad information om batteristatus, inklusive laddnings- och urladdningshastigheter.', 'Detta paket innehöll tidigare bakgrundstjänster som utlöste åtgärder vid energirelaterade händelser, men paketet gnome-settings-daemon ansvarar nu för dessa tjänster.']], 'qgis-common': ['QGIS – arkitekturoberoende data', ['QGIS är ett geografiskt informationssystem (GIS) som hanterar, analyserar och visar databaser med geografisk information.', 'Detta paket innehåller arkitekturoberoende stödfiler för användning med QGIS.']]}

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
