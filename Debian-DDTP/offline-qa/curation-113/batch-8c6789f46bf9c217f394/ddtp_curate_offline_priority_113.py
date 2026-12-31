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
EXPECTED_SOURCE = {'apticron': 'ecca70f978a2c5aef64ba25e032a573930623f27ce581fa3f85f5a665ac8b159', 'kpackagetool6': '6e6c5a7369813026fcfdc69065aaf246b9ab08e6fdf168bd19b86d297a360799', 'gir1.2-gly-2': '457ca8584b454090a7daf5fc1645d3e4c0cfe3cc365164b9c4b059b72d081f99', 'libsdl3-0': '3cd53083e877997063e39404554dee664902c70773cf55a964e1dd1e3868a9c0', 'php-bcmath': 'cfaccca42970bde90977606deec94e92444b5ed149b2cee3fa296d4293341092', 'libkf5iconthemes-bin': '01f285dfff6109496f2c9ab61f18bf97dbc5de1193c34025935d2fc911852074', 'libkf5dbusaddons-bin': '0872c5f8a1852369d2d0a5b22c9a8e4e8a6356a6d691c54444b613696d383197', 'libphodav-3.0-common': '4d81311291c0d8917e4482024d1f5560d042468e1a086486501d91e9f98ea5e1', 'lxqt-session': '91f989275ceb2466d4b25da0e30129d030c3f1da23adc7c3f4699cefd441dcf1', 'libgnome-desktop-3-21': '471276f8da7e8bcc4379514d55282a2785d718afca30826c2412951893d3043f', 'xfce4-notes': 'e64124715d515214087b250616acf66ea72ee0fbfb3d0eaa795e5c17038d50a6', 'php-composer-ca-bundle': '61306886c9cafc5641e5185e653a70b30b87b345e77bf503aa760d0f54c4d2f9', 'lxqt-qtplugin': '1d25ba2e789ea2ecf334ce823040d796e6ca0e06b4e0398d3497db0526e7552f', 'libgnome-qr-4-0': '6ca03f37d6223d62a42137163a2830efd3b01d1889584cc8cc298092d74112f5', 'gir1.2-gnomeqr-4.0': '891a14276c1e7df8a55d82787c601511642c945e5159cec881f975fbcb6af771', 'rhythmbox-data': 'fc7bf1e1b5fa90733649b18bc6f2489a315d5fd7eaf8302310fc414b03a2755e'}  # gitleaks:allow - public source SHA256
TEXT = {'apticron': ('enkelt verktyg för e-post om väntande paketuppdateringar – cron-version', ['Apticron är ett enkelt skript som skickar dagliga e-postmeddelanden om väntande paketuppdateringar, till exempel säkerhetsuppdateringar, och hanterar korrekt paket som hålls tillbaka av både dselect och aptitude.']), 'kpackagetool6': ('KPackage-verktyg för kommandoraden', ['KPackage tillhandahåller klasser för program som hanterar användarinstallerbara paket med icke-binärt innehåll.', 'Detta paket ingår i KDE Frameworks 6.', 'Detta paket innehåller verktyget för pakethantering vid körning.']), 'gir1.2-gly-2': ('isolerade bildinläsare för GNOME', ['Glycin tillhandahåller isolerade, modulära bildinläsare för att avkoda bilder till GDK-texturer, redigera bilder och extrahera bildmetadata. Glycin är en nyare generation av bildinläsning än gdk-pixbuf.', 'Detta paket tillhandahåller GIR-introspektionsfilerna för libglycin.']), 'libsdl3-0': ('Simple DirectMedia Layer, version 3', ['SDL är ett plattformsoberoende bibliotek utformat för att förenkla utvecklingen av multimedieprogram som spel och emulatorer.', 'Detta paket innehåller det delade biblioteket.']), 'php-bcmath': ('Bcmath-modul för PHP [standard]', ['Detta paket tillhandahåller en Bcmath-modul för PHP.', 'PHP (en rekursiv akronym för PHP: Hypertext Preprocessor) är ett välanvänt skriptspråk med öppen källkod för allmänna ändamål. Det lämpar sig särskilt för webbutveckling och kan bäddas in i HTML.', 'Detta är ett beroendepaket som är beroende av standardversionen av PHP, för närvarande 8.6.']), 'libkf5iconthemes-bin': ('stöd för ikonteman', ['Ett bibliotek för att använda och komma åt ikonteman i Qt. Klasserna används av ikoninläsaren men kan även användas av andra.', 'Detta paket innehåller körbara filer för användning vid körning.']), 'libkf5dbusaddons-bin': ('klassbibliotek för QtDBus', ['KDBusAddons tillhandahåller hjälpsamma klasser ovanpå QtDBus samt ett API för att skapa KDED-moduler.', 'Detta paket innehåller kquitapp5.']), 'libphodav-3.0-common': ('WebDAV-serverimplementation med libsoup (gemensamma filer)', ['phởdav är en implementation av en WebDAV-server som använder libsoup (RFC 4918).', 'Detta paket innehåller översättningsfilerna.']), 'lxqt-session': ('sessionshanterarkomponent för LXQt', ['LXQt är en avancerad, lättanvänd och snabb skrivbordsmiljö baserad på Qt-teknik. Den har utformats för användare som värdesätter enkelhet, hastighet och ett intuitivt gränssnitt. Till skillnad från de flesta skrivbordsmiljöer fungerar LXQt också bra med mindre kraftfulla datorer.', 'Detta paket innehåller sessionshanterarkomponenten.']), 'libgnome-desktop-3-21': ('hjälpbibliotek för GNOME:s skrivbord – GTK 3-version', ['Detta bibliotek tillhandahåller olika hjälpfunktioner som används i flera komponenter av GNOME:s skrivbord men saknar ett tillräckligt stabilt API för att ingå i kärnbibliotek som GLib och GTK.', 'Detta paket tillhandahåller ett äldre GTK 3-baserat bibliotek med funktionalitet liknande en kombination av libgnome-bg-4-2t64 och libgnome-desktop-4-2t64 för kompatibilitet med äldre GNOME-komponenter.']), 'xfce4-notes': ('anteckningsprogram för skrivbordet Xfce4', ['Anteckningsverktyget ger dig en enkel textredigerare i ett litet fönster på skrivbordet Xfce 4. Anteckningar är särskilt användbara för tillfälliga saker.', 'Det stöder flera anteckningar genom en anteckningsbok. Klicka på knappen i övre vänstra hörnet för att öppna en ny anteckning.']), 'php-composer-ca-bundle': ('hjälpbibliotek för att hitta sökvägen till systemets CA-paket', ['Biblioteket ca-bundle har brutits ut från Composer.', 'Composer hjälper dig att deklarera, hantera och installera beroenden för PHP-projekt och säkerställer att du har rätt uppsättning överallt.']), 'lxqt-qtplugin': ('insticksmodul för systemintegration i LXQt för Qt', ['Med denna insticksmodul kan alla Qt-baserade program använda LXQt:s inställningar, till exempel ikontemat.', 'Detta paket tillhandahåller gränssnittet LXQt qtplugin.']), 'libgnome-qr-4-0': ('hjälpbibliotek för QR-koder – körfiler', ['Den uppsättning bibliotek som hör till gnome-desktop tillhandahåller olika hjälpfunktioner som används i flera komponenter av GNOME:s skrivbord men inte har ett tillräckligt stabilt API för att ingå i kärnbibliotek som GLib och GTK.', 'Detta bibliotek tillhandahåller verktyg för att skapa QR-kodstexturer.']), 'gir1.2-gnomeqr-4.0': ('introspektionsdata för GnomeQR', ['Den uppsättning bibliotek som hör till gnome-desktop tillhandahåller olika hjälpfunktioner som används i flera komponenter av GNOME:s skrivbord men inte har ett tillräckligt stabilt API för att ingå i kärnbibliotek som GLib och GTK.', 'Detta paket innehåller GObject-introspektionsbindningar för att skapa QR-koder.']), 'rhythmbox-data': ('datafiler för Rhythmbox', ['Rhythmbox är ett mycket lättanvänt program för uppspelning och hantering av musik som stöder ett brett utbud av ljudformat, inklusive mp3 och ogg. Ursprungligen inspirerad av Apples iTunes stöder den nuvarande versionen också internetradio, iPod-integration och stöd för allmänna bärbara ljudspelare, bränning och uppspelning av ljud-CD, musikdelning samt poddar.', 'Detta paket innehåller bilder, lokaliseringsfiler och andra data som behövs av rhythmbox.'])}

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
