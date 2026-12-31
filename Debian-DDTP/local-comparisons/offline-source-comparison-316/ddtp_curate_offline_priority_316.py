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
EXPECTED_SOURCE = {'libjs-leaflet': '64f8122d9fbe59b81dd9a033a339943293a087af87bc6c957127ca42954827fa', 'python3-crcmod': 'c11421a216ebf21269e5fedaa8062be9a2eaca77e30600717b1ae4a0e9c919ac', 'qtspeech5-speechd-plugin': '9028997168f2384e751510dafb9296be4a5fc8a2db5054242d4e37fb1442d10d', 'libreoffice-uiconfig-draw': '263b0252cc39c61cd83ab2643037140f863b618ba0b0468a3b92575b2b50852e'}
TEXT = {'libjs-leaflet': ['Mobilvänliga interaktiva kartor – webbläsarbibliotek', ['Leaflet är ett modernt JavaScript-bibliotek för mobilvänliga interaktiva kartor. Med bara omkring 27 KB JavaScript-kod har det alla funktioner som de flesta utvecklare behöver för kartor på nätet.', 'Leaflet har utformats med enkelhet, prestanda och användbarhet i åtanke. Det fungerar effektivt direkt på alla större stationära och mobila plattformar och utnyttjar HTML5 och CSS3 i moderna webbläsare samtidigt som det är tillgängligt även i äldre. Det kan utökas med många insticksmoduler och har ett elegant, lättanvänt och väldokumenterat API samt en enkel och lättläst källkod som är trevlig att bidra till.', 'Detta paket tillhandahåller Leaflet-biblioteket för direkt användning i webbläsare.']], 'python3-crcmod': ['CRC-generator – Python 3.x', ['CRCmod genererar objekt som beräknar cyklisk redundanskontroll (CRC). Det stöder CRC med 8, 16, 24, 32 eller 64 bitar. Du kan generera en Python-funktion för det valda polynomet eller en instans av klassen Crc som har samma gränssnitt som modulerna md5 och sha i Pythons standardbibliotek. En instans av klassen Crc kan också generera C/C++-källkod som kan användas i ett annat program.', 'Detta paket innehåller modulen för Python 3.x.']], 'qtspeech5-speechd-plugin': ['Talbibliotek för Qt – speechd-insticksmodul', ['QtSpeech erbjuder stöd för talsyntes från text och taligenkänning i Qt-program.', 'Detta paket innehåller insticksmodulen för talsyntesmotorn speechd.']], 'libreoffice-uiconfig-draw': ['Gränssnittsdata (”config”) för LibreOffice Draw', ['LibreOffice är en fullfjädrad kontorssvit som i stort sett kan ersätta Microsoft(R) Office.', 'Detta paket innehåller intern konfiguration för olika gränssnittskomponenter. Den är inte avsedd att redigeras. Den har bara brutits ut så att andra paket kan vara beroende av den.', 'Du behöver vanligen inte installera detta paket manuellt. Det bör installeras automatiskt när andra paket behöver det.']]}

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
