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
EXPECTED_SOURCE = {'libfreerdp-client3-3': '7f358145fe1f06a213efa37af260c3516195e3d2042677155e8de23a69f43c14', 'librnp0': 'a41720f9f69e0f8ffd3707eca64fb88420ad8f147f152eaff1a2d587744dc80a', 'libcrypt-dev': '1c166015e3a1e617db9a571b2f74dea9c200bf4a9c4b03bf40c0c31ec1fa309b', 'libiscsi7': '1e55308b3034c3e6f649247c2058e37a7ec7008376410060fdf824e9442c57fd', 'libkadm5clnt-mit12': 'bb9bca63777f0094fac105c44fe5b16d30fdf93de793721be869327b05008ac0', 'libkadm5srv-mit12': '977a40d4a59e1da14baf974edf44b5f0e861bf09909d51748f98eaa8651c3115', 'libdvd-pkg': '0b03b42b619c1a51b79e814e17a6d79a3fba1e11dcf7d002e0a9242c356f572c', 'libzfs7linux': '3fc19a7fbfc8985d34c8da2241e6f633506b1b24b71590b884ef9efa52e6de33', 'libzpool7linux': '93b9aac3f343d74d9c99cc4de685c5be86f301a2da140542c07870c7c7fae720', 'openjdk-21-jre-headless': 'f2cdb02e904c162f780bcbd4509f7d0faeda24b07dcf681b5dcdd34314200624'}  # gitleaks:allow (public source SHA-256 hashes)
TEXT = {'libfreerdp-client3-3': ['Bibliotek för Free Remote Desktop Protocol (klientbibliotek)', ['FreeRDP är en fri implementation av Remote Desktop Protocol med både klient och server.', 'Detta paket innehåller det delade biblioteket för gemensamma klientfunktioner.']], 'librnp0': ['Plattformsoberoende OpenPGP-verktyg (bibliotek)', ['RNP är en uppsättning plattformsoberoende verktyg som implementerar OpenPGP (RFC 4880) och relaterade standarder.', 'Detta paket innehåller det delade biblioteket librnp.']], 'libcrypt-dev': ['Utvecklingsfiler för libcrypt', ['Detta paket innehåller filerna som behövs för att utveckla program som använder libcrypt.']], 'libiscsi7': ['Delat iSCSI-klientbibliotek', ['Libiscsi är ett klientbibliotek som implementerar iSCSI-protokollet och kan användas för att komma åt resurser på ett iSCSI-mål.', 'Biblioteket arbetar helt asynkront med avseende på iSCSI-kommandon och SCSI-uppgifter, men ett synkront lager tillhandahålls också för att göra det lättare att använda i enklare program.', 'Detta paket innehåller själva biblioteket.']], 'libkadm5clnt-mit12': ['Körningsbibliotek för MIT Kerberos – administrationsklienter', ['Kerberos är ett system för autentisering av användare och tjänster i ett nätverk. Kerberos är en betrodd tredjepartstjänst. Det innebär att en tredje part (Kerberos-servern) är betrodd av alla entiteter i nätverket, vanligen kallade ”principals” (huvudmän).', 'Detta är MIT:s referensimplementation av Kerberos V5.', 'Detta paket innehåller körningsbiblioteket som används av klienter till Kerberos administrationsprotokoll.']], 'libkadm5srv-mit12': ['Körningsbibliotek för MIT Kerberos – KDC och administrationsserver', ['Kerberos är ett system för autentisering av användare och tjänster i ett nätverk. Kerberos är en betrodd tredjepartstjänst. Det innebär att en tredje part (Kerberos-servern) är betrodd av alla entiteter i nätverket, vanligen kallade ”principals” (huvudmän).', 'Detta är MIT:s referensimplementation av Kerberos V5.', 'Detta paket innehåller körningsbiblioteket som används av Kerberos administrationsservrar.']], 'libdvd-pkg': ['Installationsprogram för bibliotek för DVD-Video-uppspelning', ['Detta paket tillhandahåller bibliotek som behövs för att spela upp video-DVD:er med en mediespelare, såsom VLC, SMplayer eller Totem. Det automatiserar hämtning av källfiler, kompilering och installation av binärpaketen.']], 'libzfs7linux': ['OpenZFS-filsystembibliotek för Linux – allmänt stöd', ['OpenZFS är en lagringsplattform som omfattar funktionerna hos traditionella filsystem och volymhanterare. Det stöder kontrollsummor för data, komprimering, kryptering, ögonblicksbilder och mycket mer.', 'OpenZFS-biblioteket ger stöd för att hantera OpenZFS-filsystem.']], 'libzpool7linux': ['OpenZFS-poolbibliotek för Linux', ['OpenZFS är en lagringsplattform som omfattar funktionerna hos traditionella filsystem och volymhanterare. Det stöder kontrollsummor för data, komprimering, kryptering, ögonblicksbilder och mycket mer.', 'Detta zpool-bibliotek ger stöd för att hantera zpools.']], 'openjdk-21-jre-headless': ['Java-körningsmiljö från OpenJDK med Hotspot JIT (utan grafiskt gränssnitt)', ['Minimal Java-körningsmiljö som behövs för att köra Java-program utan grafiskt gränssnitt, med hjälp av Hotspot JIT.']]}

def main():
 db = connect()
 selected = []
 for name, (short, paras) in TEXT.items():
  row = db.execute("SELECT source,candidate,item,rank,release FROM jobs WHERE package=? AND source=? AND status IN ('model_pending','needs_check','qa_pending','assistant_compared','local_compared') ORDER BY CASE WHEN status IN ('model_pending','needs_check','qa_pending','local_compared') THEN 0 ELSE 1 END,rank LIMIT 1", (name, EXPECTED_SOURCE[name])).fetchone()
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
