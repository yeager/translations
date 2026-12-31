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
EXPECTED_SOURCE = {'python3-owslib': 'a308e1fd89c30978abc265fd8b037e6b799ba8f531932e2ab6d8ea0ce76fc99d', 'python3-pydbus': 'ce47fbc78153dddda43388110b8885f84bb2925caed5c21878ad5414daf19d87', 'recode': '4ebbc6ab26170b603aec2d4c33b08701a5c6c1a12e136feeba4463546282ecec', 'libopenblas-dev': '327cd76858a6bda646d780eb804a4dd651d326ea5f17afebc288bcfef5af9f2b', 'python3-numba': '786621c1ec5bb97e730979c1582169a63579cb125944c088eb695a89a36b8c90'}  # gitleaks:allow (public source hashes)
TEXT = {'python3-owslib': ['Klientbibliotek för geospatiala webbtjänster (OGC) (Python 3)', ['OWSLib är ett Python-paket för att programmera klienter enligt Open Geospatial Consortiums (OGC) standarder för gränssnitt till webbtjänster (OWS) och tillhörande innehållsmodeller.', 'Fullständig dokumentation finns på https://geopython.github.io/OWSLib', 'OWSLib tillhandahåller ett gemensamt API för åtkomst till tjänstmetadata och omslag för ett stort antal OGC Web Service-gränssnitt.', 'Detta paket innehåller bibliotekets version för Python 3.']], 'python3-pydbus': ['Python-idiomatiskt D-Bus-bibliotek (Python 3)', ['pydbus tillhandahåller ett Python-idiomatiskt gränssnitt till meddelandebussen D-Bus. Det kan användas både för att komma åt fjärrobjekt och för att publicera objekt.', 'Det bygger på PyGI, Python-bindningarna till GObject Introspection som är det rekommenderade sättet att använda GLib från Python.', 'Detta paket installerar biblioteket för Python 3.']], 'recode': ['Verktyg för konvertering av teckenuppsättningar', ['Det fria programmet recode konverterar filer mellan teckenuppsättningar och användningssätt. När exakt translitterering inte är möjlig kan det ta bort de berörda tecknen eller använda approximationer. Programmet känner igen eller skapar närmare 300 olika teckenuppsättningar och kan translitterera filer mellan nästan alla par av dem. De flesta teckenuppsättningarna i RFC 1345 och alla teckenuppsättningar i libiconv stöds.']], 'libopenblas-dev': ['Optimerat BLAS-bibliotek (linjär algebra) (utveckling, metapaket)', ['OpenBLAS är ett optimerat BLAS-bibliotek baserat på BSD-versionen av GotoBLAS2 1.13.', 'På amd64, arm64, i386, loong64, ppc64el, riscv64 och s390x ingår alla beräkningskärnor i biblioteket och den som passar processorn bäst väljs vid körning.', 'På andra arkitekturer kan du bygga om OpenBLAS lokalt för att få bästa prestanda, se ”Building an optimized OpenBLAS package for your machine” i README.Debian.', 'Detta paket innehåller de statiska biblioteken och symboliska länkar som behövs för programutveckling.']], 'python3-numba': ['Kompilator till maskinkod för Python 3', ['Numba kompilerar Python-program till maskinkod vid körning med hjälp av LLVM:s kompilatorinfrastruktur. Det kan enkelt användas genom att dekorera enskilda beräkningsintensiva funktioner i Python-koden. Numba kan avsevärt påskynda beräkningar och har valfritt stöd för kompilering till GPU-processorer via Nvidias CUDA-plattform. Det samverkar väl med Pythons vetenskapliga programvaror och känner särskilt igen NumPy-arrayer.', 'Detta paket innehåller modulerna för Python 3.']]}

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
