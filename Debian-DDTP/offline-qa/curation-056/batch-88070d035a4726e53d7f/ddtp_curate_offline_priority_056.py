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

TEXT = {
 'libkf5kiontlm5': ('Abstraktion för resurs- och nätverksåtkomst (KIO:s NTLM-bibliotek)', [
  'KDE:s ramverk för in- och utmatning tillhandahåller ett enda API för att arbeta med filer, oavsett om de finns lokalt eller på en fjärrserver. KIO-arbetare ger dessutom stöd för enskilda protokoll. Några särskilt användbara är http, ftp, sftp, smb, nfs, ssh (fish), man, tar och zip.',
  'Detta bibliotek implementerar autentiseringsprotokollet NTLM.']),
 'libfakeroot': ('Verktyg för att simulera superanvändarrättigheter – delade bibliotek', [
  'fakeroot tillhandahåller en simulerad rootmiljö med hjälp av LD_PRELOAD och SysV IPC (eller TCP). Det lägger in omslagsfunktioner kring getuid(), chown(), stat() och andra funktioner för filhantering, så att oprivilegierade användare exempelvis kan fylla .deb-arkiv med filer som ägs av root. Flera byggverktyg använder som standard fakeroot för detta ändamål.',
  'Detta paket innehåller LD_PRELOAD-biblioteken.']),
 'crun': ('Lättviktig OCI-körmiljö för containrar', [
  'crun är ett kommandoradsprogram för att köra Linux-containrar som följer formatet Open Container Initiative (OCI). Det är ett alternativ till runc, men är helt skrivet i C och är inriktat på hög hastighet och låg minnesanvändning.',
  'Som OCI-körmiljö på låg nivå är crun främst avsett att användas via en containermotor som podman, docker eller containerd.']),
 'default-jre-headless': ('Standardkörmiljö för Java eller kompatibla program (utan grafik)', [
  'Detta beroendepaket pekar på den körmiljö för Java eller Java-kompatibla program som rekommenderas för denna arkitektur, vilket är openjdk-25-jre-headless för riscv64.',
  'Paketet används som beroende för paket som inte behöver en grafisk skärm vid körning.']),
 'fonts-vlgothic': ('Japanskt TrueType-typsnitt från Vine Linux', [
  'VL Gothic är ett vackert och fritt japanskt TrueType-typsnitt i Gothic-stil som utvecklats av Project Vine.',
  'Det bygger på Sazanami Gothic (av Electronic Font Open Laboratory) och typsnitten M+1C/M+1M (av M+ FONTS PROJECT).']),
 'libboost-program-options1.92.0': ('Bibliotek för programalternativ i C++', [
  'Detta paket ingår i samlingen Boost C++ Libraries.',
  'Biblioteket låter programutvecklare hämta programalternativ, det vill säga par av namn och värde, från användaren på vanliga sätt, till exempel via kommandoraden och konfigurationsfiler.']),
 'libraw25': ('Bibliotek för avkodning av RAW-bilder', [
  'LibRaw är ett bibliotek för att läsa RAW-filer från digitala stillbildskameror (CRW/CR2, NEF, RAF, DNG och andra).',
  'Detta paket innehåller det delade biblioteket.']),
 'libboost-thread1.92.0': ('Portabel flertrådning för C++', [
  'Detta paket ingår i samlingen Boost C++ Libraries.',
  'Verktyg för att skriva C++-program som körs i flera asynkrona, oberoende trådar. Varje tråd har ett eget maskintillstånd med bland annat programmets instruktionsräknare och register.']),
 'libconfig++15': ('Tolkning och hantering av strukturerade konfigurationsfiler (C++-bindning)', [
  'Detta bibliotek har en helt återinträdbar tolk och innehåller bindningar för både C och C++. Det körs på moderna POSIX-kompatibla system som Linux, Solaris och Mac OS X (Darwin), samt på Microsoft Windows 2000/XP och senare (Visual Studio eller MinGW).',
  'Biblioteket gör det möjligt att tolka, ändra och skriva strukturerade konfigurationsfiler.',
  'Detta är C++-bindningen.']),
 'ansible-core': ('System för konfigurationshantering, distribution och körning av uppgifter', [
  'Ansible är ett mycket enkelt modelldrivet system för konfigurationshantering, distribution till flera noder och körning av uppgifter på distans. Ansible arbetar över SSH och kräver ingen programvara eller några bakgrundstjänster installerade på fjärrnoderna. Tilläggsmoduler kan skrivas i valfritt språk och överförs automatiskt till de hanterade maskinerna.',
  'Detta paket innehåller Ansibles binärfiler.']),
 'libfmt12': ('Snabbt och typsäkert formateringsbibliotek för C++ – bibliotek', [
  'Detta bibliotek tillhandahåller en snabb, typsäker och liten ersättning för (s)printf och relaterade funktioner med stöd för C++11. I vissa fall är det märkbart snabbare än boost::format, boost::lexical_cast och till och med sprintf självt.',
  'Detta paket innehåller det delade biblioteket.']),
}

def main():
 db = connect()
 selected = []
 for name, (short, paras) in TEXT.items():
  row = db.execute("SELECT source,candidate,item,rank,release FROM jobs WHERE package=? AND status IN ('model_pending','needs_check','assistant_compared') ORDER BY CASE WHEN status IN ('model_pending','needs_check') THEN 0 ELSE 1 END,rank LIMIT 1", (name,)).fetchone()
  if not row:
   continue
  source, old, raw, rank, release = row
  item = json.loads(raw)
  if sha(item['original_short'],item['original_long']) != source or candidate_sha(item) != old:
   raise ValueError('Revision mismatch: '+name)
  long = '\n .\n'.join(textwrap.fill(p,79,initial_indent=' ',subsequent_indent=' ',break_long_words=False,break_on_hyphens=False) for p in paras)
  if name == 'kde-config-screenlocker':
   parts = long.split('\n .\n')
   parts[3] = (' Information om PAM finns på dess webbplats\n'
               '       http://www.kernel.org/pub/linux/libs/pam/\n'
               ' Trots webbadressen är informationen inte specifik för Linux.')
   long = '\n .\n'.join(parts)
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
