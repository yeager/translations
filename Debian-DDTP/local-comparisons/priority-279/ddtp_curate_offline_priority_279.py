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
EXPECTED_SOURCE = {'libabsl20260817': '27333365da34626513d59ee1ed62c7a11cc2f013841f26a936e9133cdc1d6b20', 'libavif-gdk-pixbuf': 'be834498c5e3ff8a63de6cc6ea7e5256c82911c9f0209c99f45b98211e12df0e', 'libpoppler166': 'b5848dfe5af8fbfd99fd493a8dafb3713fb0bd7fe9729dd00d26a035104a95a9', 'libmozjs-140-0': '7bea7537d9900db06c4759f8dd9c6951c6942dcc55b1316f498b37bf05abdaaa', 'libkdb5-10t64': '191c02c5c3deff4a01f5ae01a27a77760d79210f5c5afb8af4e5fb2cec6b72d9', 'libboost-filesystem1.92.0': '2b008065d3708ef22e2a2fbf12dbaf23f046f70964be1b1501a49c6dd3e68857', 'libc6-dbg': '654f079412b107c0d3df9c8508464c075042b089316791731df2509a97b7196d', 'libsemanage-common': 'f2693bbbe1eb492be8fc2c85a6dd1685311c78cc18859a5bdfbab1762cb4868b', 'libopendkim11': 'c4b202fee7926452429e08fe2c59e5183f2aa38dff30a17536b73199c1b3b484', 'libcrypto++8t64': 'f684605c0d4cd90e6c0ef29f80ad3192f50aee37bfb8c760a8412a6631386cb1', 'xserver-xephyr': '70912aa5cb2afe1b4b4266ea9d60bad0a0c374cc163f9562006ec0514ab6069e'}  # gitleaks:allow (public source SHA-256 hashes)
TEXT = {'libabsl20260817': ['Utökningar av C++-standardbiblioteket', ['Abseil är en samling C++-bibliotekskod med öppen källkod som är avsedd att komplettera C++-standardbiblioteket. Koden i Abseil-biblioteket är hämtad från Googles C++-kodbas och har testats ingående och använts i produktion. I vissa fall tillhandahåller Abseil delar som saknas i C++-standarden och i andra fall alternativ till standarden för särskilda behov.', 'Detta paket innehåller Abseils delade bibliotek.']], 'libavif-gdk-pixbuf': ['Bibliotek för hantering av .avif-filer (insticksmodul för GDK pixbuf)', ['Målet med detta bibliotek är att tillhandahålla en lättanvänd, portabel C-implementation av AV1 Image File Format enligt beskrivningen på https://aomediacodec.github.io/av1-avif/.', 'Detta paket tillhandahåller insticksmodulen för GDK pixbuf för biblioteket.']], 'libpoppler166': ['Bibliotek för PDF-rendering', ['Poppler är ett bibliotek för PDF-rendering baserat på PDF-visaren Xpdf.', 'Detta paket innehåller det delade kärnbiblioteket.']], 'libmozjs-140-0': ['SpiderMonkey JavaScript-bibliotek', ['SpiderMonkey är kodnamnet på Mozilla Firefox C++-implementation av JavaScript. Det är avsett att bäddas in i andra program som tillhandahåller värdmiljöer för JavaScript.', 'Biblioteket är avsett för sammanhang där endast betrodd JavaScript-kod körs, såsom GNOME:s gjs, Cinnamons cjs och tolkningen av polkit-regler. Det bör inte användas för att köra obetrodd JavaScript-kod från webbsidor. Använd i stället en implementation med säkerhetsunderhåll, såsom Firefox, Chrome eller WebKitGTK:s JavaScriptCore.']], 'libkdb5-10t64': ['Körningsbibliotek för MIT Kerberos – Kerberos-databas', ['Kerberos är ett system för autentisering av användare och tjänster i ett nätverk. Kerberos är en betrodd tredjepartstjänst. Det innebär att en tredje part (Kerberos-servern) är betrodd av alla entiteter i nätverket, vanligen kallade ”principals” (huvudmän).', 'Detta är MIT:s referensimplementation av Kerberos V5.', 'Detta paket innehåller de interna biblioteken för Kerberos-databasen.']], 'libboost-filesystem1.92.0': ['Filsystemsåtgärder i C++ (portabla sökvägar, iterering över kataloger osv.)', ['Detta paket ingår i samlingen Boost C++ Libraries.', 'Boost Filesystem Library tillhandahåller portabla funktioner för att undersöka och ändra sökvägar, filer och kataloger. Målet är att underlätta portabla skriptliknande operationer inifrån C++-program.']], 'libc6-dbg': ['GNU C Library – separata felsökningssymboler', ['Detta paket innehåller de separata felsökningssymbolerna för GNU C-biblioteket.']], 'libsemanage-common': ['Gemensamma filer för biblioteken för hantering av SELinux-policyer', ['Detta paket tillhandahåller de gemensamma filerna som används av de delade biblioteken för hantering av SELinux-policyer.', 'Security-enhanced Linux är en ändring av Linux-kärnan och ett antal verktyg med utökade säkerhetsfunktioner som utformats för att lägga till obligatorisk åtkomstkontroll i Linux. Security-enhanced Linux-kärnan innehåller nya arkitekturkomponenter som ursprungligen utvecklades för att förbättra säkerheten i operativsystemet Flask. Dessa arkitekturkomponenter ger allmänt stöd för att tillämpa många slags obligatoriska åtkomstkontrollpolicyer, baserade på begrepp som Type Enforcement®, rollbaserad åtkomstkontroll och säkerhet på flera nivåer.']], 'libopendkim11': ['Bibliotek för DomainKeys Identified Mail (DKIM)', ['OpenDKIM-projektet är ett samarbete inom gemenskapen för att utveckla och underhålla ett C-bibliotek för att skapa DKIM-medvetna program och en milter med öppen källkod för att tillhandahålla tjänsten DomainKeys Identified Mail (DKIM).', 'Detta paket tillhandahåller ett bibliotek för att implementera standarden DomainKeys Identified Mail (DKIM) för signering och verifiering. Biblioteket ger stöd för att signera och verifiera signaturer enligt RFC 4871 och stöder både DomainKeys signing policy och DKIM ADSP.']], 'libcrypto++8t64': ['Kryptografiskt bibliotek för allmänt bruk – delat bibliotek', ['Kryptografiskt bibliotek för allmänt bruk i C++.', 'Detta paket innehåller de delade biblioteken och bör bara installeras om andra paket är beroende av dem.']], 'xserver-xephyr': ['Nästad X-server', ['Xephyr är en X-server som kan köras inuti en annan X-server, ungefär som Xnest. Den bygger på kdrive X-server och stöder därför nyare tillägg än Xnest, däribland render och composite.', 'Mer information om X.Org finns på <URL:https://www.x.org>.', 'Detta paket byggs från modulen X.org xserver.']]}

def main():
 db = connect()
 selected = []
 for name, (short, paras) in TEXT.items():
  row = db.execute("SELECT source,candidate,item,rank,release FROM jobs WHERE package=? AND source=? AND status IN ('model_pending','needs_check','qa_pending','assistant_compared','local_compared') ORDER BY CASE WHEN status IN ('model_pending','needs_check','qa_pending') THEN 0 ELSE 1 END,rank LIMIT 1", (name, EXPECTED_SOURCE[name])).fetchone()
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
   updated=db.execute("UPDATE jobs SET status='superseded' WHERE package=? AND source=? AND candidate=? AND status IN ('model_pending','needs_check','qa_pending','assistant_compared','local_compared')",(name,source,old)).rowcount
   if not updated:continue
   entry=dict(package=name,source_sha256=source,candidate_sha256=new,item=item,status='local_assistant_compared',compared_at=time.time(),independent_account_review=False,manual_note='Assistant compared the complete source and corrected Swedish text, including technical names and paragraph coverage.')
   if new==old:
    db.execute("UPDATE jobs SET status='assistant_compared',item=?,evidence=?,retry=0 WHERE package=? AND source=? AND candidate=?",(json.dumps(item,ensure_ascii=False),json.dumps(entry,ensure_ascii=False),name,source,new))
   else:
    db.execute("INSERT INTO jobs(package,source,candidate,rank,release,item,status,evidence) VALUES(?,?,?,?,?,?,'assistant_compared',?) ON CONFLICT(package,source,candidate) DO UPDATE SET item=excluded.item,evidence=excluded.evidence,status=excluded.status,retry=0 WHERE jobs.status='superseded'",(name,source,new,rank,release,json.dumps(item,ensure_ascii=False),json.dumps(entry,ensure_ascii=False)))
   print(name,'local comparison recorded',flush=True)
 db.close()

if __name__=='__main__':main()
