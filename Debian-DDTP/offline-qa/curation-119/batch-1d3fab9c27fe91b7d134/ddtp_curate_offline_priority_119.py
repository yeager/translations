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
EXPECTED_SOURCE = {'fakechroot': '5e482e0fcbcdd88406706558c25c341f614e70f1b96b5cccc7748547c38053f1', 'freeipmi-bmc-watchdog': '65c762bdeeb31f1354ca9893d65ce95c926aa33c791d4698cb821afd114f64c3', 'sysv-rc-conf': 'ff17f7c2681db85cd46cb200f9cdd515db44cb3132c5fa1b5e084da2391ed15f', 'lib32gcc-14-dev': '2ff1dc622db05cf97cbffd8273dace23283e0344589aad13e93a99065b39dd51', 'bovo': 'ce7069614e9713b7487e77dcaf7b25dc0b7244331f10545419be9f82dfe81582', 'python3-osc-lib': '3273811da6899d9b652dc52734c07299de0d01a5796d559a1316466e29ac57b4', 'davical': 'e0f0c247008eac183bbda39c55514a955c16ea1667cc149ba9aa76b6ff69f401', 'libuhd4.9.0': 'ef4a630b9dad51eb8eacd49fae17d24e65540bfaf0af5e07d2d71bc970e1ee91', 'libmicrodns1': 'd3313a3858df8c11baddf32f7dfd8432a62c8e6d3ad45ace9ad86e2e44c417d7'}  # gitleaks:allow - public source SHA256
TEXT = {'fakechroot': ('verktyg för en skenbar chroot-miljö', ['fakechroot förladdar ett bibliotek som åsidosätter libc-funktioner så att det går att använda rotspecifika verktyg utan root-behörighet.', 'I en skenbar chroot-miljö kan du till exempel startinstallera Debian, skapa en utvecklarmiljö och bygga paket i ett chroot-system med ett vanligt användarkonto utan root-behörighet.']), 'freeipmi-bmc-watchdog': ('GNU-implementation av IPMI-protokollet – BMC-vakthund', ['FreeIPMI är en samling systemprogram för IPMI-baserad plattformshantering. Det tillhandahåller program för hantering i och utanför bandet samt ett utvecklingsbibliotek som följer standarderna Intelligent Platform Management Interface (IPMI v1.5 och v2.0).', 'Detta paket innehåller en vakthundsdemon för BMC-maskinvara.']), 'sysv-rc-conf': ('verktyg för att konfigurera SysV-inits körnivåer i terminalen', ['Verktyget sysv-rc-conf tillhandahåller ett terminalgränssnitt för att hantera symboliska länkar separat för varje körnivå, som ett alternativ till det rekommenderade verktyget update-rc.d(8).', 'Verktyget styr inte tjänster när systemd är init-systemet. Då bör systemctl användas.']), 'lib32gcc-14-dev': ('stödbibliotek för GCC (32-bitars utvecklingsfiler)', ['Detta paket innehåller huvudfiler och statiska biblioteksfiler som behövs för att bygga C-program som använder libgcc, libgomp, libquadmath, libssp eller libitm.']), 'bovo': ('gomoku (fem i rad) – brädspel', ['I Bovo turas två spelare om att placera markörer på brädet. Den som först får fem markörer i rad vinner.', 'Detta paket ingår i KDE:s spelmodul.']), 'python3-osc-lib': ('OpenStackClient-bibliotek – Python 3.x', ['OpenStackClient (även kallat OSC) är en kommandoradsklient för OpenStack. osc-lib är ett paket med gemensamma stödmoduler för att skriva OSC-insticksmoduler.', 'Detta paket innehåller Python 3.x-modulen.']), 'davical': ('PHP-server för CalDAV och CardDAV', ['CalDAV-servern DAViCal är avsedd för att centralt lagra CalDAV-kalendrar och CardDAV-adressböcker, till exempel sådana från Evolution, Sunbird/Lightning, Mulberry, iCal eller SOHO Organizer. Den tillhandahåller delade kalendrar, publicering av ledig/upptagen-information och ett grundläggande administrationsgränssnitt.']), 'libuhd4.9.0': ('universell drivrutin för maskinvara från Ettus Research – bibliotek', ['Värdbibliotek för Universal Hardware Driver för Ettus Research-produkter.', 'De enheter som stöds tillhandahåller analog radiohårdvara för mottagning och sändning samt digitala gränssnitt för att hämta signaler från och skicka signaler till en programvarudefinierad radio som körs på värddatorn.']), 'libmicrodns1': ('minimalt mDNS-bibliotek för namnuppslagning och annonsering (delat bibliotek)', ['Multicast Domain Name System (mDNS) är ett system för namnuppslagning. libmicrodns tillhandahåller en minimal mDNS-implementation för namnuppslagning och annonsering.', 'Detta paket innehåller det delade biblioteket.'])}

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
