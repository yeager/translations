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
EXPECTED_SOURCE = {'wcanadian-small': 'c7fc0361db4102e12f84a208da1f0bf264c39b423845ee4f924dcc2becaa30e0', 'bfs': '4ad9693ba74cf0213fdfd894f1c46dd9b669fe7dd10150cb9293fe1dca395d6f', 'decopy': 'bc97096afb2d7a4a955bb35b5ee88a76546d87b93204ccea597e54b7cdc61d0f', 'dh-php': 'a6e6ba5d615707602d90d3ab793d758788afc83523e81ee8303e5efb50775363', 'digitemp': '609ac225222b4429b2bc806702cce82f0a55ece5073b6f187663ceee6b35948a', 'elpa-org-present': '7c4c92db9f096234a03e885ad9af19fa71f57797f3fcf4439d6bbec0e05ed47c', 'erlang-src': '17abe8761360a70081f95184d815e3071df2821b832086aef72123478a624849', 'fcitx5-bamboo': '209b698222f9dc78e9d94c3e0d4371de429cadc9f84a1b7fed0a0691eb2825b0', 'fswatch': '7bd482f35b2b1a3ae1b1eac84516af900717c3b0ee2c27ed503122ad23a3f5ab', 'gcdemu': '380b03a8344a5977e0d9dfd5ea6dc3db818badfbe7232de98321b76f70fd03cf', 'gxkb': '93a6a2f60c34e8ab2eedcb05f8d460a0d86f619df7987faa456aba13a5bd1a81', 'libcvector2': '5428c293969c638a1e96a97eddd36681e718ca23f89a3c1a64d108ff7ddeac20', 'libroman-perl': '2c9ea8fafde9198a4de59ab0d7b3ca3c7e765c8dcfe88819bcb052451a4c42f0', 'node-wordwrap': '92dd07da10c8e4ca095bb576e021ce275a4fdb181370cfb67be916b2759993e6'}  # gitleaks:allow - public source SHA256
TEXT = {'wcanadian-small': ['Kanadensiska engelska ordboksord för /usr/share/dict', ['Detta paket tillhandahåller filen /usr/share/dict/canadian-english-small med en lista över engelska ord med kanadensisk stavning. Listan kan användas av stavningskontroller och av program som look(1).', 'Detta är en kortare lista än den som installeras av wcanadian. Inget hindrar dig från att installera båda (och andra) samtidigt.', 'Det finns också versioner av ordlistan med ändelserna -large och -huge samt paketen wbritish* och wamerican*.']], 'bfs': ['Bredden först-version av find(1)', ['bfs är en variant av UNIX-kommandot `find` som söker på bredden i stället för på djupet.', 'Det strävar efter att vara enklare att använda än `find` och samtidigt vara kompatibelt med find(1). Till exempel är bfs mindre nogräknat med var du anger argumenten. bfs lägger också till några extra flaggor som förenklar vanliga uppgifter.', 'När bfs upptäcker att utdata går till en terminal färglägger det automatiskt utdata med samma färger som ls använder.']], 'decopy': ['Automatisk generator för debian/copyright', ['Decopy automatiserar skrivning och uppdatering av filen debian/copyright.', 'Det läser alla filer i källkodsträdet, analyserar licenserna och upphovsrättsmeddelandena i dem och skapar motsvarande debian/copyright-fil. Om filen redan finns tolkar decopy den för att skapa mer fullständig utdata.']], 'dh-php': ['Tillägg till debhelper för PHP PECL-insticksmoduler', ["dh-php tillhandahåller ett tillägg till debhelpers sekvens med namnet 'php' och kommandot dh_php.", 'Kommandot dh_php lägger till lämplig kod i underhållsskripten postinst, prerm och postrm för att aktivera och inaktivera PHP PECL-insticksmoduler för alla tillgängliga PHP SAPI:er.']], 'digitemp': ['Läs av temperatursensorer i ett 1-Wire-nät', ['Digitemp är ett program som läser data från ett 1-Wire-nät via en passiv adapter (DS9097) eller den nyare aktiva adaptern (DS9097U), ansluten till en serieport. Det läser främst temperatursensorer, men även andra, som luftfuktighetssensorer, stöds.', 'Digitemp stöder också förgrenade nät med DS2409-kopplare.']], 'elpa-org-present': ['Minimalistiskt presentationsverktyg för Emacs org-mode', ["Detta är tänkt som ett mycket minimalistiskt presentationsverktyg för Emacs org-mode. Lägg helt enkelt upp presentationen med varje bild under en rubrik på översta nivån, starta det mindre läget med 'org-present' och bläddra mellan bilderna med vänster- och högerpilarna."]], 'erlang-src': ['Källkod för Erlang/OTP-program', ['Erlang-källkod för alla program i Erlang/OTP-systemet. Den är användbar för utbildningsändamål och som grund för att skapa inbyggda system.']], 'fcitx5-bamboo': ['Stöd för Bamboo (vietnamesisk inmatningsmetod) i Fcitx', ['Detta paket tillhandahåller en Bamboo-motor (vietnamesisk inmatningsmetod) för Fcitx5, baserad på https://github.com/BambooEngine/bamboo-core.']], 'fswatch': ['Övervakare av filändringar med inotify-bakände', ['fswatch övervakar filändringar och tar emot aviseringar när innehållet i de angivna filerna eller katalogerna ändras.']], 'gcdemu': ['GNOME-program för att styra CDEmu-demonen', ['Detta är gCDEmu, ett GNOME-program för att styra CDEmu-demonen. Det ingår i CDEmu-sviten, en fri CD/DVD-ROM-enhetsemulator för Linux under GPL.', 'Det tillhandahåller ett grafiskt gränssnitt för de viktigaste uppgifterna vid styrning av CDEmu-demonen, som att läsa in och mata ut enheter, visa enheternas status och hämta eller ställa in deras felsökningsmasker.', 'Dessutom lyssnar programmet på signaler från CDEmu-demonen och skickar aviseringar via libnotify, förutsatt att Python-bindningarna är installerade.']], 'gxkb': ['Tangentbordsindikator och växlare för X11', ['gxkb är ett litet indikatorprogram som gör det möjligt att snabbt växla mellan olika tangentbordslayouter i X. En flagga för landet som motsvarar den aktiva layouten visas i indikatorytan.', 'Programmet är skrivet i C och använder GTK+-biblioteket och är därför inte beroende av några GNOME-komponenter.']], 'libcvector2': ['ANSI C-implementation av dynamiska arrayer', ['CVector är ett ANSI C-bibliotek som implementerar dynamiska arrayer med ungefär samma funktionalitet som C++-klassen vector. Det tillhandahåller funktioner för att skapa och hantera en abstrakt vektorbehållare. Vektorelementen kan ha valfri datatyp.']], 'libroman-perl': ['Perl-modul för konvertering mellan romerska och arabiska siffror', ['Modulen Roman tillhandahåller några funktioner som hjälper till att konvertera talnotation mellan romerska och arabiska siffror.', 'Giltiga romerska tal är begränsade till tal under 4000, eftersom korrekta romerska siffror för större tal saknas i ASCII.']], 'node-wordwrap': ['Bibliotek för radbrytning av ord för NodeJS', ['Wordwrap är ett bibliotek för radbrytning av ord för NodeJS.']]}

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
