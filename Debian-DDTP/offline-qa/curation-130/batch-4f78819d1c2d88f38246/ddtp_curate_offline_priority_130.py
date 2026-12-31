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
EXPECTED_SOURCE = {'libglew-common-dev': '52390116ab36643506ffb2a5893101a02eb8ad9db225a0c7968d6ce361ce3465', 'liblomirigestures5t64': '1a97537abc0a03a80e5287e00bb105f0b96adce67401a7120bc332a442e0ebe0', 'dovecot-flatcurve': '7f3977173a3080a486035e59517d46d41b599410d38fff02dd588714697c3848', 'libghc-blaze-markup-dev': 'f36547792cd4fd9b1d704f8afc1a903dad7da891f78b020c2958df0d0cdd6eb2', 'systemtap-sdt-dev': 'a30942fd8937653aa5405ce999e8f1c992b6e554b80a4b2b196c84dff2e81567', 'calligrasheets-data': '91096551850474fc5acb1e6c55750ae9f9040063f4ae8195deb1c97a2cb63936', 'gambas3-gb-net': 'b1020ad7c19c8de83c1cf6fb3b641f33874a22bff62728a1d9d5e5998c57851e', 'gnome-shell-extension-kimpanel': '5647c6caa59d4894bcd1f3a5636ec92554b6fd9ce3006f7aded15fc678c068d2', 'libapache2-mod-tile': '3679f842e9cfa5167389e3eac3c408247c331ccbde571d4d624830509bbfe3fb', 'libjsyntaxpane-java': '89113883b169e9b7ae7def07360d87b9a6b191ef2939cba18fcb3bfacb55df94'}  # gitleaks:allow - public source SHA256
TEXT = {'libglew-common-dev': ('OpenGL Extension Wrangler – gemensamma filer', ['OpenGL Extension Wrangler, förkortat GLEW, är ett bibliotek som hanterar initiering av OpenGL-tillägg på ett portabelt och enkelt sätt. När programmet har initierat biblioteket och kontrollerat vilka tillägg som är tillgängliga kan det säkert anropa de ingångspunkter som tillägget definierar. GLEW stöder för närvarande nästan alla tillägg i OpenGL:s tilläggsregister (http://www.opengl.org/registry).', 'Detta paket innehåller utvecklingsdokumentationen och de huvudfiler som behövs.']), 'liblomirigestures5t64': ('Qt 5-bibliotek för Lomiri-gester', ['Qt 5 Components for Lomiri erbjuder återanvändbara komponenter för användargränssnitt i Qt Quick 2/QML.', 'Biblioteket stöder gestigenkänning för Lomiris gränssnittsverktyg, klasser för SwipeArea och Lomiri-gester i allmänhet.']), 'dovecot-flatcurve': ('säker POP3/IMAP-server – stöd för Flatcurve', ['Dovecot är en e-postserver vars främsta mål är säkerhet och mycket hög tillförlitlighet.', 'Detta paket tillhandahåller Flatcurve-stöd för Dovecot.']), 'libghc-blaze-markup-dev': ('mycket snabbt bibliotek med kombinatorer för märkspråk', ['Kärnmoduler för ett mycket snabbt bibliotek med kombinatorer för märkspråk i programspråket Haskell. Modulen Text.Blaze är en bra utgångspunkt, liksom handledningen http://jaspervdj.be/blaze/tutorial.html.', 'Detta paket tillhandahåller ett bibliotek för programspråket Haskell. Se http://www.haskell.org/ för mer information om Haskell.']), 'systemtap-sdt-dev': ('utvecklingsfiler för statiskt definierade sonder', ['Detta paket innehåller en huvudfil och en körbar fil (dtrace) som kan användas för att lägga till statiska sonder i program i användarrymden för användning med SystemTap.', 'SystemTap tillhandahåller infrastruktur som förenklar insamling av information om det Linux-system som körs.', 'För att kunna skriva nya SystemTap-sonder installerar du paketet systemtap.']), 'calligrasheets-data': ('datafiler för kalkylprogrammet Sheets', ['Detta paket innehåller arkitekturoberoende datafiler för Sheets, kalkylprogrammet som ingår i Calligra Suite.', 'Se paketet calligrasheets för mer information.', 'Detta paket ingår i Calligra Suite.']), 'gambas3-gb-net': ('nätverkskomponent för Gambas', ['Gambas är en fri utvecklingsmiljö baserad på en Basic-tolk med objekttillägg, liknande Visual Basic(tm) (men det är ingen klon!).', 'Detta paket gör det möjligt att använda TCP/IP- och UDP-socklar och komma åt valfria serieportar.']), 'gnome-shell-extension-kimpanel': ('KDE:s kimpanel-protokoll som tillägg till GNOME Shell', ['Kimpanel-tillägget fungerar som en implementation av KDE:s Kimpanel-protokoll i GNOME för att ge inmatningsmetoden fcitx ett enhetligt gränssnitt i GNOME Shell.', 'Det tillhandahåller ett inbyggt popup-fönster för ordlistning i inmatningsmetoden och en användarvänlig ikon liknande en brickikon för att samverka med fcitx.']), 'libapache2-mod-tile': ('Apache-modul för att leverera kartrutor skapade av renderd', ['mod_tile är ett system för att leverera rasterrutor för användning exempelvis i en bläddringsbar karta. Det kombinerar effektiv cachelagring med dynamisk rendering vid behov. Tack vare den dynamiska renderingen behöver bara en liten del av alla rutor lagras på disk, vilket minskar resursbehovet. Cachelagringsstrategin möjliggör samtidigt hög prestanda och kan hantera flera tusen förfrågningar per sekund.', 'mod_tile skrevs ursprungligen för att leverera rutorna för OpenStreetMaps huvudkarta (Mapnik-lagret), men används numera på en mängd olika servrar som tillhandahåller kartor baserade på OpenStreetMap-data.', 'Detta paket innehåller Apache-modulen som tar emot förfrågningar om kartrutor och tillgodoser dem från rutor lagrade på disk eller frågar en renderd-instans för att skapa dem.']), 'libjsyntaxpane-java': ('Java EditorPane med stöd för syntaxmarkering', ['JSyntaxPane ger dig ett mycket lättanvänt och enkelt konfigurerbart sätt att hantera enkel syntaxmarkering och redigering av olika språk i ditt Java Swing-program.', 'För närvarande stöds Java, JavaScript, Properties, Groovy, C, C++, XML, SQL, Ruby och Python direkt.'])}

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
