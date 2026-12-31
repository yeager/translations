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
EXPECTED_SOURCE = {'proftpd-core': '9e4e8910280b4117aa1c8e2c40206e7a87c531c6ae0932cb9df36423501ce5ca', 'python3-pycriu': 'd1f0b9fecff2dea23fa8b09dff352a9f9c2244f0ba966a4289e8a67859c15e65', 'libmatedict6': '3d423ceb3b574c0553fded91c82a821d35ea8969d1a39a806fa03a0548245c54', 'python3-ldap': '9425af9e321763a142c6cf3d6fc6fe7624c81facc44351914140f3da52246e9b', 'xfburn': '49694a2a95de4ec266df1ce458be3c9c2b42c5caebef5ff1741361bbd870cae2', 'ruby-debian': 'c5459d0f56844bd567e8d7a4d2c0b1e2d80ff63ae78b2dbb249f60ac8804da64', 'xinput': '271e1da17c905b8f837d404d72e5f86dab3d3194dc366b22057eaeca9a233f3c', 'mbox-importer': 'f45b5814e1e42c48004307f4bc88a24c159ed60bba3885a139ffec560865be21'}
TEXT = {'proftpd-core': ['Mångsidig FTP-demon med stöd för virtuella värdar – binärfiler', ['ProFTPD är en kraftfull, modulär FTP/SFTP/FTPS-server. Denna filöverföringsdemon stöder även dolda kataloger, virtuella värdar och ”.ftpaccess”-filer för varje katalog. Den använder en enda huvudsaklig konfigurationsfil med en syntax som liknar Apaches.', 'Den avancerade utformningen gör att kataloger för anonym FTP kan ha godtycklig intern struktur, till exempel bin och lib, utan att specialfiler behövs. Avancerade funktioner som flera lösenordsfiler och förhållanden mellan upp- och nedladdningar stöds också.', 'Paketet innehåller demonen och alla huvudmoduler som används för vanliga konfigurationer. Om du behöver databascentrerad autentisering kan du installera det lämpliga proftpd-mod-paket som föreslås.']], 'python3-pycriu': ['Kontrollpunkter och återställning i användarutrymmet (Python-bindningar)', ['criu innehåller verktygen för att skapa kontrollpunkter för och återställa processer i användarutrymmet.', 'Det kan frysa en körande container eller en enskild applikation och spara dess tillstånd på disk. De sparade uppgifterna kan användas för att återställa applikationen och köra den precis som den var när den frystes. Med hjälp av denna funktion är det nu möjligt att migrera applikationer eller containrar medan de körs, ta ögonblicksbilder, fjärrfelsöka och göra mycket annat.', 'Detta paket innehåller Python-bindningarna för criu och skripten ”criu-ns” och ”crit”.']], 'libmatedict6': ['MATE-skrivbordsverktyg (matedict-bibliotek)', ['MATE-ordboken är ett program som kan slå upp orddefinitioner på internet. Det finns även en panelapplet som gör samma sak. MATE-ordboken ingår i samlingen MATE-verktyg.', 'Detta paket innehåller MATE-ordboksbiblioteket.']], 'python3-ldap': ['LDAP-gränssnittsmodul för Python 3', ['Denna modul tillhandahåller ett Python 3-gränssnitt till OpenLDAP-klientbiblioteket (LDAP är Lightweight Directory Access Protocol).']], 'xfburn': ['CD-brännarprogram för Xfce-skrivbordsmiljön', ['Xfburn är ett verktyg för att bränna CD- och DVD-skivor. Det passar bra i Xfce-skrivbordsmiljön men kan användas var som helst.']], 'ruby-debian': ['Ruby-gränssnitt till dpkg', ['Detta paket innehåller modulerna Debian::Dpkg och Debian::DpkgDeb samt klasserna Debian::Deb, Debian::Dsc, Debian::Archives, Debian::Sources, Debian::Packages och Debian::Status för Ruby.', 'Det innehåller också två skript, dpkg-ruby (en klon av dpkg-awk) och dpkg-checkdeps (ett verktyg för att kontrollera beroendeproblem i deb-paket).']], 'xinput': ['Konfiguration och test av XInput-enheter under körning', ['Xinput är ett verktyg för att konfigurera och testa XInput-enheter.']], 'mbox-importer': ['Importör för MBox-e-postarkiv', ['mbox-importer är en guide som hjälper dig att importera MBox-e-postarkiv till Akonadi.']]}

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
