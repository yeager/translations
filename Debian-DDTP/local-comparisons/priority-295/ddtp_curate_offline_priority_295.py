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
EXPECTED_SOURCE = {'libtool-bin': '9d58b452be256a3172aaa472143459b9733fd2072bd36effc8e0822344f989cb', 'deluged': '77732ac896141c6b449a595c5c593913e41f0b02ae5292d5cc9f4619ae70bc35', 'binutils-arm-none-eabi': '4b1485f5d3f76be4721da5032aff7409efd1b890ac6b18344a6e741e1b961b09', 'libjs-regenerate': '9a82bb32fd26baa17762e832bfe2c9ee8d91fa58389da3f847b3ea5c9c5f1d2f', 'krusader': '3db16378e3e37c7ffd8d2c52695a943323fcc5c949ecc2525d0201d0c730674a'}  # gitleaks:allow (public source hashes)
TEXT = {'libtool-bin': ['Generellt stödhjälpskript för bibliotek (libtool-binärfil)', ['Detta är GNU libtool, ett generellt stödhjälpskript för bibliotek. Libtool döljer komplexiteten i att skapa särskilda bibliotekstyper, som delade bibliotek, bakom ett enhetligt gränssnitt. För att använda libtool lägger du till de nya generella kommandona för biblioteksbyggen i Makefile, Makefile.in eller Makefile.am. Se dokumentationen för detaljer. Libtool stöder bygge av statiska bibliotek på alla plattformar.', 'Libtool stöder skapande av bibliotek för C, C++, Fortran och Java.', 'Detta paket innehåller endast libtool-binärfilen.']], 'deluged': ['BitTorrent-klient med flera gränssnitt (server)', ['Deluge är en BitTorrent-klient skriven i Python. Den använder en klient-servermodell med stöd för flera användargränssnitt som kan ansluta till deluged som körs utan grafiskt gränssnitt på en server.', 'Detta paket innehåller servern.']], 'binutils-arm-none-eabi': ['GNU-assemblerare, länkare och binärverktyg för ARM Cortex-R/M', ['Binutils för körning direkt på hårdvaran för inbyggda ARM-kretsar med Cortex-M0/M0+/M3/M4 och Cortex-R4/R5/R7. Programmen i detta paket används för att bearbeta binär- och objektfiler som kan ha skapats för Cortex-arkitekturen.']], 'libjs-regenerate': ['Generator av reguljära uttryck med Unicode-stöd (JavaScript-bibliotek)', ['Det gör det enkelt att skapa reguljära uttryck som är kompatibla med JavaScript utifrån en given uppsättning Unicode-symboler eller kodpunkter.', 'Detta paket innehåller biblioteket för användning i webbläsaren.']], 'krusader': ['Filhanterare med två paneler (kommandohanterarstil)', ['Krusader är en enkel, lättanvänd och kraftfull filhanterare med två paneler, liknande Midnight Commander eller Total Commander.', 'Den har alla filhanteringsfunktioner man kan önska sig.', 'Dessutom finns omfattande arkivhantering, stöd för monterade filsystem och FTP, en avancerad sökmodul, visare och redigerare, katalogsynkronisering, jämförelse av filinnehåll och kraftfull namnändring av flera filer samtidigt.', 'Den stöder arkivformaten ace, arj, bzip2, deb, iso, lha, rar, rpm, tar, zip och 7-zip.', 'Den hanterar KIOSlaves som smb:// och fish://.', 'Krusader kan anpassas nästan helt, är mycket användarvänligt och snabbt och ser bra ut på skrivbordet.']]}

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
