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
EXPECTED_SOURCE = {'fonts-ipafont-gothic': '8f7a7c0b0c51f25e79bd1ad2032e634dd44c52655be3e6b039b66d0b398f74cd', 'libksieve-data': '27ce3a6a752b4c8ed6a597c1b784673f136788f945ca989517d35179c979587a', 'libopenipmi0t64': '80cc30e2f3e26582405f480057681bf547e0a76ba484a30ecf3be085ac7d9521', 'libkpim6kmanagesieve6': '08b9b008dafaa0ed09aae9387d444a95369c9c908a4f1f51e49e155f7039e675', 'libunibreak8': '767169049f0d7808261a52f52a4034eef5f335fe80ed52274aa12ded7fa6f08b', 'flex': 'e1b6b9dc6b692e2d45b6a7edc0ce09161b94fc4a3d2b1a96cb163b577569bef4', '0ad-data': '2ba6558783a0e1fc3e2a69f228f48ddcb38aab0d390fbf6e31714d2fe5362eae', 'knavalbattle': '91fd2487d1037c297ea10981f7ae1c6fa858049b3e78dc4564e44bacdc153324'}  # gitleaks:allow - public source SHA256
TEXT = {'fonts-ipafont-gothic': ('japanska OpenType-typsnitt – IPA Gothic och IPA P Gothic', ['IPAFonts är OpenType-typsnitt som följer JIS X 0213:2004 och bygger på TrueType-konturer från Information-technology Promotion Agency, Japan (IPA) från 2003. De lämpar sig för både visning och utskrift.', 'Detta paket tillhandahåller typsnitt i Gothic-stil (utan seriffer). IPA Gothic är typsnittet med fast teckenbredd. IPA P Gothic är det proportionella typsnittet.', 'I typsnittet med fast teckenbredd är tecknen med full bredd (de flesta CJK-tecken) exakt dubbelt så breda som tecknen med halv bredd (vanliga bokstäver och siffror).']), 'libksieve-data': ('stöd för Sieve-språket för e-postfiltrering i KDE PIM – datafiler', ['Detta bibliotek implementerar en parser och lexikal analysator för språket Sieve för e-postfiltrering (RFC 3028).', 'Detta paket ingår i modulen KDE PIM.', 'Detta paket tillhandahåller de datafiler som är gemensamma för kf5ksieve-biblioteken.']), 'libopenipmi0t64': ('Intelligent Platform Management Interface – körbibliotek', ['IPMI möjliggör fjärrövervakning och fjärrhantering av enheter.', 'Detta paket innehåller körbiblioteket.']), 'libkpim6kmanagesieve6': ('stöd för fjärrhantering av Sieve-skript för KDE PIM – bibliotek', ['Detta bibliotek implementerar en delmängd av protokollet för fjärrhantering av Sieve-skript (RFC 5804). Bland andra grundläggande operationer tillhandahåller det ett lättanvänt API för att lista, hämta, ta bort, aktivera och ladda upp skript till fjärrservern för Sieve-skript.', 'Detta paket ingår i modulen KDE PIM.']), 'libunibreak8': ('bibliotek för radbrytning i Unicode (delat bibliotek)', ['libunibreak är en implementation av Unicodes algoritm för radbrytning som beskrivs på http://www.unicode.org/reports/tr29/tr29-21.html', 'Detta paket innehåller ett delat bibliotek för dynamisk länkning.']), 'flex': ('snabb generator för lexikala analysatorer', ['Flex är ett verktyg för att generera analysatorer som känner igen lexikala mönster i text. Det läser indatafiler som beskriver en analysator som ska genereras. Beskrivningen består av reguljära uttryck och C-kod, så kallade regler. Flex genererar filen lex.yy.c som utdata och definierar där rutinen yylex(). Filen kompileras och länkas med biblioteket -lfl för att skapa en körbar fil. När programmet körs analyserar det sina indata efter förekomster av de reguljära uttrycken. När det hittar ett uttryck kör det motsvarande C-kod.']), '0ad-data': ('realtidsstrategispel om antikens krigföring (datafiler)', ['0 A.D. (uttalas "zero ey-dee") är ett fritt, plattformsoberoende realtidsstrategispel (RTS) med öppen källkod om antikens krigföring. Det är kort sagt ett historiskt baserat krigs- och ekonomispel som låter spelare återuppleva eller skriva om västliga civilisationers historia med fokus på åren mellan 500 f.Kr. och 500 e.Kr. Projektet har höga ambitioner och omfattar modern 3D-grafik, detaljerad grafik, ljud samt en flexibel och kraftfull specialbyggd spelmotor.', 'Detta paket innehåller de huvudsakliga datafiler som 0 A.D. behöver.']), 'knavalbattle': ('Sänka skepp-brädspel', ['KNavalbattle är en implementation av Sänka skepp där två spelare turas om att skjuta på motståndarens skepp genom att gissa deras koordinater.', 'Detta paket ingår i KDE:s spelmodul.'])}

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
