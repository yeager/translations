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
EXPECTED_SOURCE = {'ruby-webrick': '731330527b29858cf610b544a38a3fa803e7cc49aa0996de4df96979143601e1', 'libgarcon-gtk3-1-0': '3f31c49c109d6eeca2da1f56a83b29d4ddc826b901943dec5af7f90fe12da1c2', 'python3-debianbts': '8cfea7fa4cbbd70df882b402b2ebcd7b5aacdc24432d34cd2810256cf13bb62e', 'gnome-themes-extra-data': '1f8bbc6a053d769dbcba55035eb04b4d16b0b9d4b4ef1ee768014815cd5fb9ca', 'kde-config-screenlocker': 'b9c484bcfd6e882b200dc933d8a0dd69000d19c116ac277251f8db35c4aa5cf8', 'python3-cycler': '47bfb38265c39b259027598875d63316a8cd8b2917b0b6168a15162cbc6839cc', 'libperl4-corelibs-perl': '67a36755e7df5fd5fda076fa1ba7db6c360a2079caa44493aef6bbceffe3fc6d', 'php-twig-i18n-extension': '9d54d9b14f33aaae7ff045731e55f2fffdedee1a6e04e6c230989f7da0202bdc'}
TEXT = {'ruby-webrick': ['Verktygslåda för HTTP-servrar i Ruby', ['WEBrick är en verktygslåda för HTTP-servrar som kan konfigureras som HTTPS-server, proxyserver och server för virtuella värdar.', 'Den ingick tidigare i Ruby-tolkens standardbibliotek och finns sedan Ruby 3.0 endast som en fristående gem.']], 'libgarcon-gtk3-1-0': ['Menybibliotek för Xfce (GTK 3-bibliotek)', ['garcon är en menyimplementation som följer freedesktop.orgs Desktop Menu Specification.', 'Detta paket innehåller biblioteket för GTK 3-stöd.']], 'python3-debianbts': ['Python-gränssnitt till Debians felrapporteringssystem', ['Detta paket tillhandahåller modulen debianbts, som gör det möjligt att ställa frågor till Debians felrapporteringssystem (BTS) via dess SOAP-gränssnitt. Modulen returnerar svaret i Pythons egna datatyper.']], 'gnome-themes-extra-data': ['Adwaitas GTK 2-tema och Adwaita-darks GTK 3-tema – gemensamma filer', ['Detta paket innehåller de gemensamma arkitekturoberoende filerna för Adwaita, GNOMEs standardtema, för GTK 2. Motsvarigheten för GTK 3 ingår redan i libgtk-3-0.', 'Paketet gör också den mörka varianten av Adwaita tillgänglig för GTK 3 som ett separat tema, Adwaita-dark. I nyare versioner av GTK 3 har detta ersatts av möjligheten för ett enda tema att tillhandahålla både ljusa och mörka varianter, som kan väljas i panelen Utseende i GNOMEs inställningsprogram (gnome-control-center).']], 'kde-config-screenlocker': ['KCM-modul för kscreenlocker', ['KDE-systeminställningsmodul för att konfigurera kscreenlocker.', 'kscreenlocker kan konfigureras för att använda PAM-systemet (Pluggable Authentication Modules) för lösenordskontroll när skärmen låses upp.', 'PAM är ett flexibelt, konfigurerbart system för användarautentisering som är transparent för program och finns på FreeBSD, Solaris och Linux (och kanske andra Unix-system).', 'Information om PAM finns på dess webbplats http://www.kernel.org/pub/linux/libs/pam/ (trots webbadressen är informationen inte specifik för Linux).', 'Detta paket innehåller KCM-inställningsmodulen för kscreenlocker.']], 'python3-cycler': ['Komponerbar iterator för nyckelordsargument (Python 3)', ['När man använder matplotlib och ritar flera linjer vill man ofta växla mellan en eller flera stilar för ritobjekt, men logiken för uppritningen kan snabbt bli mycket invecklad.', 'För att lösa detta och göra det enkelt att växla mellan godtyckliga nyckelordsargument (kwargs) utvecklades klassen Cycler, en komponerbar iterator för nyckelordsargument.', 'Detta paket innehåller Python 3-versionen av Cycler.']], 'libperl4-corelibs-perl': ['Bibliotek som tidigare följde med Perl 4', ['Perl4::CoreLibs är en samling .pl-filer som tidigare ingick i Perl-kärnan men som inte distribueras med kärnversion 5.15 eller senare. Efter att de har tagits bort bör de i stället hämtas från detta paket.']], 'php-twig-i18n-extension': ['i18n-tillägg för Twig-mallsystemet', ['Tillägget i18n lägger till gettext-stöd till Twig.', 'För mer information om Twig, se paketet php-twig.']]}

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
