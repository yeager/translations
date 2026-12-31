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
EXPECTED_SOURCE = {'node-glob': '573ce48e29d87fab10168d1ecb302d58e9a56143f43923d679b0f31f1b996962', 'caja-common': '73ed52d37c049aea5f5637ecdfe0550fbbb38226eb637be631848887b62e52ef', 'node-cacache': 'bc44858e6a01093f8efcd9a86fea6276241f4e93909f3543596aab3724833a56', 'node-unique-filename': '7e5369726745b5851ca20ca60eb240570cd9390d1ef24a65a87b5373c4bcc550', 'libmate-panel-applet-4-1': '5a42b9e9130da1944f64052da97468b92d6e2014fa4e978e785b1bc044577237', 'libplist-2.0-12': '9ed3bc7ea0515aebea77ae1f0f7162776574d90bf8df3bc5be652ff21a7d337d', 'mate-screensaver-common': '7ab1090146586c9a07861760ce6bdf9edae843012bfa77824620dc25c09d0fe2', 'mate-panel-common': '2f48612e9deb2c3dea0f4b0a7b912522d862e89983d19c46a642eecbf41771e7', 'marco-common': 'f00250cbf5820a89ad7511643ba24447d4c39581732aa9e8f25865435e6c1898', 'marco': '103431417e232027ada54159363d6f79265e35cdfd3231a2a688875425b3ff56', 'mate-power-manager': 'ed9b516edb66c7de9fe4bc50f902b826d530f688deb4b9f04a4855f6d0423c2c', 'mate-power-manager-common': '3a55a2f933501eeb4c163814febe5844c834c20063aa7975a660d3655a367d64', 'libkf5style5': '2d849f92def99c86ac941c4e969be3fca1d2097b285d8e483fa73061f8da82d7'}  # gitleaks:allow - public source SHA256
TEXT = {'node-glob': ('Glob-funktionalitet för Node.js', ['node-glob är en glob-implementation för Node.js.', 'Det stöder klammerexpansion, utökad glob-matchning och globstar-matchning och kan anropas både synkront och asynkront. Det använder minimatch för mönstermatchning.', 'Node.js är en händelsebaserad JavaScript-motor på serversidan.']), 'caja-common': ('Filhanterare för MATE-skrivbordet (gemensamma filer)', ['Caja är den officiella filhanteraren för MATE-skrivbordet. Den låter dig bläddra i kataloger, förhandsgranska filer och starta program som är associerade med dem. Den hanterar också ikonerna på MATE-skrivbordet. Den fungerar på lokala och fjärranslutna filsystem.', 'Detta paket innehåller de arkitekturoberoende filerna.']), 'node-cacache': ('Snabb, feltolerant, diskbaserad, dataoberoende och innehållsadresserbar cache', ['Denna modul är ett Node.js-bibliotek för att hantera lokala nyckel- och innehållsadresserade cacher. Det är mycket snabbt, hanterar samtidighet väl och returnerar aldrig skadade data, även om cachefilerna skadas eller manipuleras.', 'Det skrevs ursprungligen för att användas som npm:s lokala cache men kan lika gärna användas fristående.', 'Node.js är en händelsebaserad JavaScript-motor på serversidan.']), 'node-unique-filename': ('Unikt filnamn för tillfälliga kataloger eller cacher', ['Denna modul kan användas för att skapa ett unikt filnamn för tillfälliga kataloger eller cacher.', 'Om du till exempel skickar os.tmpdir() som argument returneras något i stil med: /tmp/912ec803b2ce49e4a541068d495ab570.', 'Det innehåller också den lilla modulen node-unique-slug som skapar en unik teckensträng lämplig för filer och webbadresser.', 'Node.js är en händelsebaserad JavaScript-motor på serversidan.']), 'libmate-panel-applet-4-1': ('Bibliotek för MATE-panelens panelprogram', ['MATE Panel är en viktig del av MATE-skrivbordet och tillhandahåller verktygsfältsliknande ”paneler” som kan fästas vid skrivbordets kanter. De används för att starta program och bädda in ett antal andra funktioner, såsom snabbstartsikoner, klockan, aviseringsområdet, volymkontroller och batteriladdningsindikatorn samt verktyg för allt från väderprognoser till systemövervakning.', 'Detta paket innehåller biblioteket för MATE-panelens panelprogram.']), 'libplist-2.0-12': ('Bibliotek för Apples binära egenskapslistor och XML-egenskapslistor', ['libplist är ett bibliotek för att läsa och skriva Apples binära egenskapslistor och XML-egenskapslistor. Det ingår i libimobiledevice och ger åtkomst till iDevices (iPod, iPhone, iPad …).']), 'mate-screensaver-common': ('Skärmsläckare och skärmlås för MATE (gemensamma filer)', ['mate-screensaver är en skärmsläckare och ett skärmlås som strävar efter enkla, rimliga och säkra standardinställningar samt god integration med MATE-skrivbordet.', 'Detta paket innehåller de arkitekturoberoende filerna.']), 'mate-panel-common': ('Programstartare och dockningsfunktion för MATE (gemensamma filer)', ['MATE Panel är en viktig del av MATE-skrivbordet och tillhandahåller verktygsfältsliknande ”paneler” som kan fästas vid skrivbordets kanter. De används för att starta program och bädda in ett antal andra funktioner, såsom snabbstartsikoner, klockan, aviseringsområdet, volymkontroller och batteriladdningsindikatorn samt verktyg för allt från väderprognoser till systemövervakning.', 'Detta paket innehåller de arkitekturoberoende filerna.']), 'marco-common': ('Lättviktig fönsterhanterare med GTK+ för MATE (gemensamma filer)', ['Marco är en liten fönsterhanterare som använder GTK+ för alla funktioner. Den utvecklas främst för MATE-skrivbordet.', 'Detta paket innehåller de arkitekturoberoende filerna.']), 'marco': ('Lättviktig fönsterhanterare med GTK+ för MATE', ['Marco är en liten fönsterhanterare som använder GTK+ för alla funktioner. Den utvecklas främst för MATE-skrivbordet.', 'Detta paket innehåller själva fönsterhanteraren marco.']), 'mate-power-manager': ('Energihanteringsverktyg för MATE-skrivbordet', ['MATE Power Manager är en sessionstjänst för MATE-skrivbordet som hanterar system- eller skrivbordshändelser relaterade till strömförsörjning och utlöser motsvarande åtgärder. Grundtanken är att helt dölja dessa komplexa uppgifter och bara visa några inställningar som är viktiga för användaren.', 'MATE Power Manager visar och hanterar batteristatus, händelser för strömkontakten, skärmens ljusstyrka och strömsparande för processor, grafikkort och hårddisk. Det kan utlösa strömsparläge till RAM, viloläge eller avstängning och är integrerat med andra delar av MATE-skrivbordet.']), 'mate-power-manager-common': ('Energihanteringsverktyg för MATE-skrivbordet (gemensamma filer)', ['MATE Power Manager är en sessionstjänst för MATE-skrivbordet som hanterar system- eller skrivbordshändelser relaterade till strömförsörjning och utlöser motsvarande åtgärder. Grundtanken är att helt dölja dessa komplexa uppgifter och bara visa några inställningar som är viktiga för användaren.', 'MATE Power Manager visar och hanterar batteristatus, händelser för strömkontakten, skärmens ljusstyrka och strömsparande för processor, grafikkort och hårddisk. Det kan utlösa strömsparläge till RAM, viloläge eller avstängning och är integrerat med andra delar av MATE-skrivbordet.', 'Detta paket innehåller de arkitekturoberoende filerna.']), 'libkf5style5': ('Insticksmoduler för integration mellan KF5-ramverk – KStyle', ['Framework Integration är en uppsättning insticksmoduler för bättre integration av Qt-program i en KDE Plasma-arbetsyta.', 'libkf5style5 tillhandahåller integration med inställningarna i KDE Plasma Workspace för Qt-stilar.', 'Genom att härleda din Qt-stil från KStyle ärver den automatiskt olika inställningar från KDE Plasma Workspace, vilket ger en enhetlig användarupplevelse. Detta säkerställer till exempel en enhetlig inställning för aktivering med enkel- eller dubbelklick och användning av vanliga temabaserade ikoner.'])}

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
