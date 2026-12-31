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
EXPECTED_SOURCE = {'libmpv2': 'f97df5e196771069ea1da42a2bd2b54bc5f903e1678dfdd147a326bfcbcfdce8', 'libroken19t64-heimdal': '62eb67e70f0344332cd61652cb112dde357ac5fdf499b70296cf0d07e325da70', 'libasn1-8t64-heimdal': 'e3d906ecc7a5bbc4225212216a194576761d7b17b7aabf799435e53844cdaa00', 'libemf1': 'f536c3cca339ed700318225fb9d0eef5e8cfcf55fd1e3f4697c1ad6c306bef14', 'gnome-tetravex': '6897ebffe184e7a29fa258ee88543f9702d769f2c7abe4b383019017bf37b2fb', 'printer-driver-pnm2ppa': 'e299f5f3b7a069d70ff41710ef158687968a9203578cd0fec180136c0dc9d29a', 'liblcms2-dev': '0b5aed5aefc8c4fb687f313c521b5dd759df5e047a4b5923c126edb577a0f009', 'rtmpdump': '1f145b110f2af904d97f4d939dc0ab85346b822879e1de5271fd53a58add4665'}
TEXT = {'libmpv2': ['Videospelare baserad på MPlayer/mplayer2 (klientbibliotek)', ['mpv är en filmspelare baserad på MPlayer och mplayer2. Den stöder ett brett utbud av videofilformat, ljud- och videokodekar samt undertextformat.', 'Detta paket tillhandahåller ett klientbibliotek som kan användas för att bädda in mpv i andra program.']], 'libroken19t64-heimdal': ['Heimdal Kerberos – stödbibliotek för roken', ['Heimdal är en fri implementation av Kerberos 5 som syftar till att vara kompatibel med MIT Kerberos.', 'Detta paket innehåller biblioteket för roken-stöd.']], 'libasn1-8t64-heimdal': ['Heimdal Kerberos – ASN.1-bibliotek', ['Heimdal är en fri implementation av Kerberos 5 som syftar till att vara kompatibel med MIT Kerberos.', 'Detta paket innehåller ASN.1-parsern som krävs för Heimdal.']], 'libemf1': ['Bibliotek för Enhanced Metafile (körningsbibliotek)', ['libEMF är ett C/C++-bibliotek som tillhandahåller en verktygslåda för ritning baserad på ECMA-234. Bibliotekets allmänna syfte är att skapa vektorgrafikfiler på POSIX-system som kan importeras till OpenOffice.org eller LibreOffice. Tiderna har dock förändrats. Numera kan du importera SVG- eller till och med PDF-filer till OpenOffice eller LibreOffice. De är mycket bättre val än EMF-filer.', 'Paketet innehåller de filer som behövs för att köra program som använder libEMF-biblioteket.']], 'gnome-tetravex': ['Placera brickor på en spelplan och matcha deras kanter', ['GNOME Tetravex är ett enkelt pusselspel där målet är att flytta de olika brickorna från ena sidan av spelplanen till den andra så att de likadana talen på brickorna ligger intill varandra.']], 'printer-driver-pnm2ppa': ['Skrivardrivrutin för HP-GDI-skrivare', ['Med pnm2ppa går det att använda HP-GDI-skrivare på Linux. Dessa skrivare fungerar normalt endast med Windows och använder det proprietära PPA-protokollet. pnm2ppa stöder färg.', 'pnm2ppa stöder följande skrivare, HP Deskjet 7XX-serien, HP Deskjet 820-serien och HP Deskjet 1000-serien.']], 'liblcms2-dev': ['Headerfiler för utveckling med färghanteringsbiblioteket Little CMS 2', ['LittleCMS 2 strävar efter att vara en resurssnål färghanteringsmotor med särskilt fokus på noggrannhet och prestanda. Den använder International Color Consortiums standard (ICC) för färghantering. Little CMS 2 är en fullständig implementation av ICC-specifikation 4.2 med alla tillägg. Det ger fullt stöd för alla V2- och V4-profiler, däribland abstrakta profiler, devicelink-profiler och profiler för namngivna färger.', 'Detta paket innehåller headerfiler för utveckling som används för att bygga programvara som använder Little CMS.']], 'rtmpdump': ['Litet verktyg för att spara strömmat medieinnehåll via RTMP', ['Ett litet verktyg för att spara medieinnehåll som strömmas via RTMP-protokollet, till exempel BBC:s iPlayer-strömmar i hög kvalitet. Om du anger en RTMP-URL skapas en flv-fil som kan spelas upp eller konverteras till ett annat format med vanliga verktyg.']]}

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
    db.execute("INSERT INTO jobs(package,source,candidate,rank,release,item,status,evidence) VALUES(?,?,?,?,?,?,'assistant_compared',?) ON CONFLICT(package,source,candidate) DO UPDATE SET item=excluded.item,evidence=excluded.evidence,status=excluded.status,retry=0 WHERE jobs.status='superseded'",(name,source,new,rank,release,json.dumps(item,ensure_ascii=False),json.dumps(entry,ensure_ascii=False)))
   print(name,'local comparison recorded',flush=True)
 db.close()

if __name__=='__main__':main()
