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
EXPECTED_SOURCE = {'libnma-gtk4-0': '190411f1d2f7da2ccab923b0148edb013fb5fbc5d2615d529823ef460be4d3bc', 'libcanberra-gtk3-module': '1fbc2a5e58f02bf77caab96a52db0ba8fdb4dc6fedd60fbceed12babe84aa95b', 'libwww-perl': '717117e49a2e52530b03e01472df0894b4fc73038ad1ae803b471f4748bd26d5', 'libxfce4panel-2.0-4': '880b7c82df1d921f4c9a8601c5c102651daa01b5a5dc9d02cc923dae5417af3f', 'ruby-webrick': '731330527b29858cf610b544a38a3fa803e7cc49aa0996de4df96979143601e1', 'libgarcon-gtk3-1-0': '3f31c49c109d6eeca2da1f56a83b29d4ddc826b901943dec5af7f90fe12da1c2', 'python3-debianbts': '8cfea7fa4cbbd70df882b402b2ebcd7b5aacdc24432d34cd2810256cf13bb62e', 'gnome-themes-extra-data': '1f8bbc6a053d769dbcba55035eb04b4d16b0b9d4b4ef1ee768014815cd5fb9ca', 'python3-cycler': '47bfb38265c39b259027598875d63316a8cd8b2917b0b6168a15162cbc6839cc'}  # gitleaks:allow - public source SHA256
TEXT = {'libnma-gtk4-0': ['GUI-bibliotek för NetworkManager för GTK4', ['Detta bibliotek tillhandahåller GTK 4-dialogrutor och verktyg för användargränssnittet i NetworkManager.']], 'libcanberra-gtk3-module': ['Översätter signaler från GTK3-widgetar till händelseljud', ['En GtkModule som automatiskt kopplar in sig på alla slags händelser i ett GTK+ 3.0-program och skapar ljudhändelser från dem.']], 'libwww-perl': ['Enkelt och konsekvent gränssnitt till World Wide Web', ['libwww-perl (även känt som LWP) är en samling Perl-moduler som tillhandahåller ett enkelt och konsekvent programmeringsgränssnitt (API) till World Wide Web. Bibliotekets främsta syfte är att tillhandahålla klasser och funktioner som gör det möjligt att skriva WWW-klienter. Det innehåller också moduler för allmänna ändamål samt en enkel serverimplementation som är kompatibel med HTTP/1.1.']], 'libxfce4panel-2.0-4': ['Xfce4-panelbibliotek (GTK3-variant)', ['Detta paket innehåller GTK3-varianten av panelbiblioteket, som används av olika insticksmoduler för Xfce-panelen.']], 'ruby-webrick': ['Verktygssats för HTTP-servrar i Ruby', ['WEBrick är en verktygssats för HTTP-servrar som kan konfigureras som HTTPS-server, proxyserver och server för virtuella värdar.', 'Den ingick tidigare i Rubytolkens standardbibliotek och har sedan ruby3.0 endast funnits som en fristående gem.']], 'libgarcon-gtk3-1-0': ['Menybibliotek för Xfce (GTK3-bibliotek)', ['garcon är en menyimplementation som följer Desktop Menu Specification från freedesktop.org.', 'Detta paket innehåller stödbiblioteket för GTK-3.']], 'python3-debianbts': ['Python-gränssnitt till Debians felrapporteringssystem', ['Detta paket innehåller modulen debianbts, som gör det möjligt att fråga Debians felrapporteringssystem (BTS) via dess SOAP-gränssnitt och returnerar svaret i Pythons egna datatyper.']], 'gnome-themes-extra-data': ['Adwaita GTK 2-tema och Adwaita-dark GTK 3-tema – gemensamma filer', ['Detta paket innehåller de gemensamma arkitekturoberoende filerna för Adwaita, det vanliga GNOME-temat, för verktygslådan GTK 2. Motsvarigheten för GTK 3 ingår redan i libgtk-3-0.', 'Detta paket gör också den mörka varianten av Adwaita tillgänglig för GTK 3 som ett separat Adwaita-dark-tema. I nyare versioner av GTK 3 har detta ersatts av möjligheten för ett enda tema att tillhandahålla både ljusa och mörka varianter, som kan väljas i panelen Utseende i GNOME:s inställningsprogram (gnome-control-center).']], 'python3-cycler': ['Sammansättningsbar iterator för nyckelordsargument (Python 3)', ['När man använder matplotlib och ritar flera linjer vill man ofta växla mellan en eller flera Artist-stilar, men ritlogiken kan snabbt bli mycket komplicerad.', 'För att lösa detta och göra det enkelt att växla mellan godtyckliga kwargs utvecklades klassen Cycler, en sammansättningsbar iterator för nyckelordsargument.', 'Detta paket innehåller Python 3-versionen av Cycler.']]}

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
