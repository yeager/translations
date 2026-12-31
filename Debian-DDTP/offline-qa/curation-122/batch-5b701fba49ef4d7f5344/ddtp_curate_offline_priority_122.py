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
EXPECTED_SOURCE = {'qml6-module-org-kde-taskmanager': '3f7a5558c65bcb53b29b072eee3951fd0a94b7ccf7387dc48276a3ddd5456c19', 'python3-jmespath': '1f94f76940e476fa2aa64f0a5049cdff9ebe7b6cbb2ac7336fa15e85c73f5754', 'libv4lconvert0t64': '8f61b5f52fa6a5d53fd0cc989d6eb08d8367fb90dfb2cee54a2b22cb7118f6c5', 'libsysfs2': '91078f0198b73e6eb8ea67a2f9519637a14f9931c7d1a85487e7b0841df03b7c', 'python3-colorama': '16dd37b50254ecbf4032194d7fc402bbc33994a0823417419b5704cb751d5328', 'python3-tdb': '61dba486943d3dcfa167541580df4cd6b1a08c89af59c00a0ab2fc1570e3516d', 'lxqt-panel': '0485a71257d7d0c115bbbdb5012761d73a5300b1b3e00446ecaefb8db4e72981', 'libopengl-dev': '86098bb5c56215ef2bada92b97bb170c3d00a53ab9135354dcf1e96dc59542a1', 'qml6-module-org-kde-plasma-workspace': '384d2c876943eeeefbc2ff44a104f702d51d85ffa8df3411e4e05916f3ed0899'}  # gitleaks:allow - public source SHA256
TEXT = {'qml6-module-org-kde-taskmanager': ('QML-datumtidsmotor för Plasma', ['Plasma Workspace används som bas för Plasma Desktop, Mobile och Bigscreen. Det innehåller gemensamma KCM-konfigurationsgränssnitt, miniprogram och flera bibliotek.', 'Detta paket innehåller QML-bindningen för aktivitetsfältets bibliotek.']), 'python3-jmespath': ('JSON-matchningsuttryck (Python 3)', ['JMESPath är ett Python-bibliotek som gör det möjligt att deklarativt ange hur element ska hämtas ur ett JSON-dokument.', 'Detta paket innehåller modulen för Python 3.']), 'libv4lconvert0t64': ('konvertering av bildruteformat för Video4Linux', ['libv4lconvert erbjuder funktioner för att konvertera från alla kända pixelformat till BGR24, RGB24, YUV420 och YVU420.', 'Detta paket innehåller det delade biblioteket.']), 'libsysfs2': ('gränssnittsbibliotek för sysfs – delat bibliotek', ['sysfs är ett virtuellt filsystem i Linux-kärnor från 2.5 och framåt som tillhandahåller ett träd av systemenheter. libsysfs tillhandahåller ett stabilt programmeringsgränssnitt till sysfs och underlättar frågor om systemenheter och deras attribut.', 'Detta paket innehåller det delade biblioteket.']), 'python3-colorama': ('färgad terminaltext över plattformsgränser i Python – Python 3.x', ['Python-colorama tillhandahåller ett enkelt plattformsoberoende API för att skriva färgad terminaltext från Python-program.', 'ANSI-escape-sekvenser används ofta för att skriva färgad terminaltext på Unix. Colorama tillhandahåller genvägar för att generera dessa sekvenser.', 'Detta paket tillhandahåller modulen för Python 3.']), 'python3-tdb': ('Python 3-bindningar för TDB', ['Detta är ett enkelt databas-API som är utformat efter strukturen i GDBM. Till skillnad från GDBM stöder TDB flera skrivare med lämplig låsning och transaktioner.', 'Detta paket innehåller Python 3-bindningarna.']), 'lxqt-panel': ('LXQt-skrivbordspanel', ['Detta paket innehåller LXQt-panelen, som fungerar som skrivbordspanel för skrivbordsmiljön LXQt. Den tillhandahåller ett användarvänligt gränssnitt och snabb åtkomst till program och systemfunktioner.']), 'libopengl-dev': ('leverantörsneutralt bibliotek för OpenGL-anrop – utvecklingsfiler', ['Detta är en implementation av det leverantörsneutrala fördelningslagret som hanterar OpenGL API-anrop mellan flera leverantörer bildruta för bildruta.', 'Detta paket tillhandahåller utvecklingsmiljön för att kompilera program mot OpenGL-biblioteket.']), 'qml6-module-org-kde-plasma-workspace': ('grundläggande QML-moduler för Plasma Workspace', ['Plasma Workspace används som bas för Plasma Desktop, Mobile och Bigscreen. Det innehåller gemensamma KCM-konfigurationsgränssnitt, miniprogram och flera bibliotek.', 'Detta paket innehåller de grundläggande QML-modulerna för Plasma Workspace.'])}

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
