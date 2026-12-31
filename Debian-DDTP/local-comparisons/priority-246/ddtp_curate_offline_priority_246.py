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
EXPECTED_SOURCE = {'xserver-xorg-video-dummy': 'a5c949104880d2cd1000320b893b7dd3a47dfbb9920ef5cfa810a5aff07275bf', 'libcmark-gfm-extensions0.29.0.gfm.13': '6a14d867a6608e48b01b238a445319abf693824080e3aafb228e1e1a89789bb2', 'libcmark-gfm0.29.0.gfm.13': '2d875e03e6780bf6f822e26ce1629b556583e6fcb498d9763629975a674f117a', 'libreofficekit-data': '5d1231099ac7196de3bbe12937a49fbdb0f42b2627cd274396cdd3f76ef1514a', 'firebird-utils': 'b3370b0e08480ff2cf41955a2bae8a4f3f6d89b173409a8709012537e4737c3c', 'libraft0': 'acc32ffeafbbac00e99353cd9c1b50de2ee840cb39d380938f1d63ef9bf81be4', 'texinfo-lib': 'f7d3ed3c148518033ea69810218eae3ad26459ec506d786eef9ef83eeab9a406', 'libapache2-mod-auth-pubtkt': '27a3df2da8274c8aa6849f9fde052c7ec9b35e7d0b4ed381037be2aa0b89f166'}  # gitleaks:allow (public source SHA-256 hashes)
TEXT = {'xserver-xorg-video-dummy': ['X.Org X-server – dummybildskärmsdrivrutin', ['Detta paket tillhandahåller en dummybildskärmsdrivrutin som inte visar något.', 'Mer information om X.Org finns på <URL:https://www.X.org>.', 'Detta paket är byggt från drivrutinsmodulen xf86-video-dummy för X.Org.']], 'libcmark-gfm-extensions0.29.0.gfm.13': ['GitHub-varianten av CommonMark – gfm-tilläggsbibliotek', ['cmark-gfm är GitHub-varianten av cmark:s referensimplementering i C av CommonMark, en rationaliserad version av Markdown-syntaxen med en specifikation. Det här paketet tillhandahåller det nödvändiga gfm-tilläggsbiblioteket.']], 'libcmark-gfm0.29.0.gfm.13': ['GitHub-varianten av CommonMark – gfm-bibliotek', ['cmark-gfm är GitHub-varianten av cmark:s referensimplementering i C av CommonMark, en rationaliserad version av Markdown-syntaxen med en specifikation. Det här paketet tillhandahåller det nödvändiga gfm-biblioteket.']], 'libreofficekit-data': ['Gemensamma data för LOKDocView', ['LOKDocView är en GTK+ 3-komponent som kapslar in LibreOffice-funktionaliteten och tillhandahåller ett enkelt API för program som använder komponenten.', 'Detta paket innehåller arkitekturoberoende data, till exempel urvalshanterare.']], 'firebird-utils': ['Omslag för Firebirds kommandoradsverktyg', ['firebird-utils innehåller ett omslagsskript som gör det möjligt att köra specifika versioner av Firebird-verktyg som gbak eller isql-fb. Om ingen version anges används den senaste tillgängliga versionen.']], 'libraft0': ['Implementering av Raft-konsensusprotokollet – delat bibliotek', ['Helt asynkron C-implementering av Raft-konsensusprotokollet.', 'Biblioteket har en modulär utformning. Kärndelen implementerar endast logiken för Raft-kärnalgoritmen på ett helt plattformsoberoende sätt. Ovanpå detta definierar ett insticksbart gränssnitt I/O-implementeringen för nätverk (sända och ta emot RPC-meddelanden) och lagring på disk (spara loggposter och ögonblicksbilder).', 'Det här paketet innehåller C-biblioteket som behövs för att köra program som använder Raft-konsensusprotokollet.']], 'texinfo-lib': ['Bibliotek som behövs av texinfo-paketet', ['Texinfo är ett dokumentationssystem som använder en enda källfil för att skapa både information för läsning på skärm och tryckta dokument.', 'Med Texinfo kan du skapa ett tryckt dokument med en boks vanliga egenskaper, däribland kapitel, avsnitt, korsreferenser och register. Från samma Texinfo-källfil kan du skapa en menystyrd Info-fil för läsning på skärm med noder, menyer, korsreferenser och register.', 'Detta paket innehåller de arkitekturberoende delarna av texinfo-paketet.']], 'libapache2-mod-auth-pubtkt': ['Nyckelbaserad autentiseringsmodul för gemensam inloggning i Apache', ['mod_auth_pubtkt är en Apache-modul som autentiserar en användare utifrån en cookie med en biljett som har utfärdats av en central inloggningsserver och signerats digitalt med antingen RSA eller DSA. Det innebär att endast den betrodda inloggningsservern har den privata nyckel som krävs för att skapa biljetter, medan webbservrar bara behöver motsvarande offentliga nyckel för att verifiera dem.']]}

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
