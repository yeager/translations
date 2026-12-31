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
EXPECTED_SOURCE = {'ceph-mgr-modules-core': '1380b1aaec57d058c5ef2e412a4164919d80cde31615408e1bf0f8d0f94e7ea8', 'ldmtool': 'aea4b4a2407c991f7c74e964b5ad5007bcabf6c32290cdbe542d02084fa4d899', 'gcc-mingw-w64-base': '37b799d02a1f7fb32bd85a775e94a768c4f77d9e28bdf0e129e79383ec32a796', 'drbd-utils': '025dbf438ea91b7c8349db5d4127ca684216547194228be5e205598204640ad5', 'libnotmuch5t64': 'bf05b99e4deedb00c02b2346ec409168956d41c357f5869545698cb1759507fd', 'libmodule-build-perl': '5af8b61837c024edfedf12ec3dab28d1c7153d097e2170d093885a98f3d30034', 'pavucontrol-qt': 'cfab23d1780b25a89e3c60c04a726cb43660df7fe9c4ee1335e868a08f0fd390', 'asterisk-moh-opsound-g722': 'a7976247e80de804aa6a2b7bb93d2c49203dbf36bb3a165effa403110ad75d9d', 'asterisk-moh-opsound-gsm': 'bd2152d5e4dc7308647f9d7b5fb0ea2fca0e5fb17a8c9fe93920315887ccca27'}  # gitleaks:allow (public source hashes)
TEXT = {'ceph-mgr-modules-core': ['Ceph-hanterarens moduler som alltid är aktiverade', ['Ceph är ett mycket skalbart, distribuerat lagringssystem med öppen källkod som körs på standardmaskinvara och tillhandahåller objekt-, block- och filsystemslagring.', 'Detta paket innehåller en uppsättning kärnmoduler för ceph-mgr som alltid är aktiverade.']], 'ldmtool': ['Verktyg för att hantera dynamiska Windows-diskar', ['ldmtool gör funktionerna i libldm tillgängliga via ett kommandoradsverktyg.', 'libldm är ett bibliotek för att hantera dynamiska Windows-diskar som använder Microsofts LDM-metadata. Det kan inspektera dem och även skapa och ta bort blockenheter för device-mapper som kan monteras.']], 'gcc-mingw-w64-base': ['GNU Compiler Collection för MinGW-w64 (baspaket)', ['MinGW-w64 tillhandahåller en utvecklings- och körningsmiljö för 32- och 64-bitars Windows-program (x86 och x64) som använder Windows API och GNU Compiler Collection (gcc).', 'Detta tomma paket innehåller dokumentation som är gemensam för alla gcc-mingw-w64-paket.']], 'drbd-utils': ['RAID 1 över TCP/IP för Linux (användarverktyg)', ['Drbd är en blockenhet som är utformad för att bygga kluster med hög tillgänglighet genom att tillhandahålla en virtuell delad enhet som håller nodernas diskar synkroniserade via TCP/IP. Det efterliknar RAID 1 utan att använda ovanlig maskinvara som delade SCSI-bussar eller Fibre Channel. För närvarande är det begränsat till kluster med växling vid fel för hög tillgänglighet.', 'Detta paket innehåller programmen som styr drbd-kärnmodulen som ingår i Linux-kärnan.']], 'libnotmuch5t64': ['Trådbaserad indexering, sökning och taggning av e-post (körningsbibliotek)', ['Notmuch är ett system för att indexera, söka i, läsa och tagga stora samlingar av e-postmeddelanden i formaten maildir eller mh. Det använder biblioteket Xapian för snabb fulltextsökning med en praktisk söksyntax.', 'Detta paket innehåller körningsbiblioteket som behövs för att köra program som använder libnotmuch.']], 'libmodule-build-perl': ['Ramverk för att bygga och installera Perl-moduler', ['Module::Build är ett ramverk för att enkelt bygga, testa och installera Perl-paket. Det är tänkt som en efterföljare till ExtUtils::MakeMaker och erbjuder många ytterligare funktioner som är utmärkande för modernare installationssystem, bland annat enkel underklassning för egna byggåtgärder.', 'Eftersom det är skrivet helt i Perl har det mycket få externa beroenden. Det gör det bland annat möjligt att installera paket på system utan ”make” och fungerar till och med utan ett skal. Dess enda förutsättningar är moduler som ingår i Perl 5.6.0 och det ingår i kärnan sedan Perl 5.10.']], 'pavucontrol-qt': ['Qt-portering av volymkontrollen pavucontrol', ['En Qt-portering av pavucontrol, volymkontrollen för ljudservern PulseAudio. Den kan användas för att justera alla kontroller som PulseAudio tillhandahåller och även vissa ytterligare inställningar.', 'Programvaran ingår i projektet LXQt men kan även användas utanför den skrivbordsmiljön.', 'Detta paket innehåller programfilerna.']], 'asterisk-moh-opsound-g722': ['Extra ljudfiler för Asterisk – engelska/G.722', ['Asterisk är en telefonväxel (PBX) och verktygslåda för telefoni med öppen källkod. Det fungerar på sätt och vis som mellanvara mellan internet- och telefonikanalerna nedanför och internet- och telefoniprogrammen ovanför.', 'Asterisk innehåller en uppsättning standardljudfiler i olika format. Detta paket innehåller flera musikfiler för vänteläge i råformatet G.722 (en lätt komprimerad bredbandskodek).']], 'asterisk-moh-opsound-gsm': ['Extra ljudfiler för Asterisk – engelska/gsm', ['Asterisk är en telefonväxel (PBX) och verktygslåda för telefoni med öppen källkod. Det fungerar på sätt och vis som mellanvara mellan internet- och telefonikanalerna nedanför och internet- och telefoniprogrammen ovanför.', 'Asterisk innehåller en uppsättning standardljudfiler i olika format. Detta paket innehåller flera musikfiler för vänteläge i råformatet gsm-fr (komprimerat, tar relativt lite plats och kan spelas med sox).']]}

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
