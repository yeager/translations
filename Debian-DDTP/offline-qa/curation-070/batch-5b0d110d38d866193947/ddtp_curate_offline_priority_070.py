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
EXPECTED_SOURCE = {'default-jre-headless': 'dbafa0815bd919422f6c6cf1289930eb80ec53fb6d1057b0a9e928fd4e9a9be3', 'default-jre': '9f724e62324c30a28bbd1d18d7e3809ddb22009ab72cb728e8dd7f77479284b7', 'libreoffice-qt6': '0f67b664df7bc7f082d6bc504adfa593805ae9310ad5873700e01eb8d894cf86', 'libreoffice-kf6': '63f2227f6d9779f7fb1ee1758af76019b088522f16ade770554e705e44383215', 'libssl-dev': '4e7e0e44bc967b29914a29798ae901f5333ae96bcc1cece3793cdf404b272d08', 'libreoffice-script-provider-python': '624b0ca7f3283b35f8efcfe96aab9c2ce03e9b299be36d393691805472c03bb4', 'libreoffice-script-provider-bsh': '1a55c9b419758c94010e024a9bffbe4d3eb12fdbaa3ac9ac879e1135c950f160', 'libreoffice-script-provider-js': 'eb9d63458f25e87e4b6b995e2d7328175bca853ea82f58f6a7e8b89bb978ffe5', 'php-mbstring': '1da890e1134ae3b2a659368f461b632fd3e76d489e39dae50e8557561bd31426', 'mate-media': '4f60bfca4993696fde42995a4e388278ae240d48319b224fbdf94841626a14b1', 'mate-notification-daemon': '6666989d2b133d4fe8d69f62896c6c5320bcc84501eca23adc7033509ac11fba', 'mate-notification-daemon-common': 'd832e4968c9e0bcf02c2856a101086e5fcee91e93cccb9ecd6401a3c52f1a872', 'startpar': '099aebaab331caf1aeaa26b4aad18cef5aba278acd99bd2382f0b8194a6d55aa', 'gir1.2-matemenu-2.0': '9c677599e955742cdebc19f322f27a464f322b842e1e5be08fc70d2c7676b149', 'libperl5.44': '36afd4e1b3cfbef0d322bfe91e25e745012e69f9c7fcb8223f91dc5ca01f1fbd', 'fonts-freefont-otf': '84c8157f86b98174244784eca7bc942b2d247901ffa127a0e8f7dfb1ffc4e721'}  # gitleaks:allow - public source SHA256
TEXT = {'default-jre-headless': ('Standardkörmiljö för Java eller Java-kompatibel miljö (utan grafik)', ['Detta beroendepaket pekar på den Java-körmiljö eller Java-kompatibla körmiljö som rekommenderas för denna arkitektur, vilket är openjdk-25-jre-headless för ppc64el.', 'Paketet används som beroende för paket som inte behöver en grafisk skärm under körning.']), 'default-jre': ('Standardkörmiljö för Java eller Java-kompatibel miljö', ['Detta beroendepaket pekar på den Java-körmiljö eller Java-kompatibla körmiljö som rekommenderas för denna arkitektur, vilket är openjdk-25-jre för i386.']), 'libreoffice-qt6': ('Kontorssvit – Qt 6-integrering', ['LibreOffice är en fullfjädrad kontorssvit som i stort sett kan ersätta Microsoft(R) Office.', 'Detta paket innehåller Qt 6-insticksmodulen för att rita LibreOffices widgetar med Qt 6 samt en Qt-fildialog och utskriftsdialog.', 'Du måste aktivera den manuellt genom att exportera SAL_USE_VCLPLUGIN=qt6.']), 'libreoffice-kf6': ('Kontorssvit – KDE Frameworks 6-integrering', ['LibreOffice är en fullfjädrad kontorssvit som i stort sett kan ersätta Microsoft(R) Office.', 'Detta paket innehåller KF6-insticksmodulen för LibreOffice och en KF6-baserad fildialog vid körning under Plasma.']), 'libssl-dev': ('Verktygslåda för Secure Sockets Layer – utvecklingsfiler', ['Detta paket ingår i OpenSSL-projektets implementation av de kryptografiska protokollen SSL och TLS för säker kommunikation över internet.', 'Det innehåller utvecklingsbibliotek, huvudfiler och manualsidor för libssl och libcrypto.']), 'libreoffice-script-provider-python': ('Stöd för Python-skript i LibreOffices skriptramverk', ['LibreOffice är en fullfjädrad kontorssvit som i stort sett kan ersätta Microsoft(R) Office.', 'Scripting Framework låter LibreOffice-användare skriva och köra makron i flera språk, däribland LibreOffice Basic, Python, Java, BeanShell och JavaScript. Dessa makron kan sedan tilldelas menyer, verktygsfält, tangentbordsgenvägar, händelser och inbäddade objekt.', 'Detta paket innehåller skriptleverantören för Python.']), 'libreoffice-script-provider-bsh': ('Stöd för BeanShell-skript i LibreOffices skriptramverk', ['LibreOffice är en fullfjädrad kontorssvit som i stort sett kan ersätta Microsoft(R) Office.', 'Scripting Framework låter LibreOffice-användare skriva och köra makron i flera språk, däribland LibreOffice Basic, Python, Java, BeanShell och JavaScript. Dessa makron kan sedan tilldelas menyer, verktygsfält, tangentbordsgenvägar, händelser och inbäddade objekt.', 'Detta paket innehåller skriptleverantören för BeanShell.']), 'libreoffice-script-provider-js': ('Stöd för JavaScript-skript i LibreOffices skriptramverk', ['LibreOffice är en fullfjädrad kontorssvit som i stort sett kan ersätta Microsoft(R) Office.', 'Scripting Framework låter LibreOffice-användare skriva och köra makron i flera språk, däribland LibreOffice Basic, Python, Java, BeanShell och JavaScript. Dessa makron kan sedan tilldelas menyer, verktygsfält, tangentbordsgenvägar, händelser och inbäddade objekt.', 'Detta paket innehåller skriptleverantören för JavaScript (Rhino och, om tillgängligt, experimentella QuickJS).']), 'php-mbstring': ('MBSTRING-modul för PHP [standard]', ['Detta paket tillhandahåller en MBSTRING-modul för PHP.', 'PHP (rekursiv akronym för PHP: Hypertext Preprocessor) är ett välanvänt skriptspråk med öppen källkod för allmänna ändamål som lämpar sig särskilt väl för webbutveckling och kan bäddas in i HTML.', 'Detta är ett beroendepaket som beror på standardversionen av PHP (för närvarande 8.6).']), 'mate-media': ('Medieverktyg för MATE', ['MATE:s medieverktyg består av ljudmixern och panelprogrammet för volymkontroll.', 'Detta paket använder biblioteket libmatemixer som stöder ALSA och PulseAudio som ljudbakändar.']), 'mate-notification-daemon': ('Demon som visar passiva popup-aviseringar', ['mate-notification-daemon visar passiva popup-aviseringar enligt Desktop Notifications Specification.', 'Desktop Notifications Specification anger ett standardiserat sätt att visa passiva popup-aviseringar på Linux-skrivbordet. De är avsedda att informera användaren om något utan att avbryta arbetet med en dialogruta som måste stängas. Passiva popup-aviseringar kan automatiskt försvinna efter en kort tid enligt specifikationen.']), 'mate-notification-daemon-common': ('Demon som visar passiva popup-aviseringar (gemensamma filer)', ['mate-notification-daemon visar passiva popup-aviseringar enligt Desktop Notifications Specification.', 'Desktop Notifications Specification anger ett standardiserat sätt att visa passiva popup-aviseringar på Linux-skrivbordet. De är avsedda att informera användaren om något utan att avbryta arbetet med en dialogruta som måste stängas. Passiva popup-aviseringar kan automatiskt försvinna efter en kort tid enligt specifikationen.', 'Detta paket innehåller de arkitekturoberoende filerna.']), 'startpar': ('Kör processer parallellt och multiplexera deras utdata', ['Används av sysv-rc:s startsystem för att köra init.d-skript parallellt samtidigt som skriptens utdata hålls ordnade.']), 'gir1.2-matemenu-2.0': ('GObject-introspektionsdata för MATE:s menyspecifikation', ['Detta paket innehåller introspektionsdata för MATE:s menyspecifikation, en implementation av utkastet ”Desktop Menu Specification” från freedesktop.org.', 'Det kan användas av paket som använder GIRepository-formatet för att generera dynamiska bindningar.']), 'libperl5.44': ('Delat Perl-bibliotek', ['Detta paket innehåller det delade Perl-biblioteket som används av program som bäddar in en Perl-tolk.', 'Det innehåller också de arkitekturberoende delarna av standardbiblioteket (och beror på perl-modules-5.44 som innehåller de arkitekturoberoende delarna).']), 'fonts-freefont-otf': ('Freefont Serif, Sans och Mono i OpenType-format', ['Freefont är en uppsättning fria OpenType-typsnitt av hög kvalitet som täcker UCS-teckenuppsättningen. Typsnitten liknar de välkända typsnitten Helvetica, Times och Courier.'])}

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
