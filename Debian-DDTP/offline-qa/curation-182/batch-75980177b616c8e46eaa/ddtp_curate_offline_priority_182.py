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
EXPECTED_SOURCE = {'libice-dev': 'dcf037c30a9d7d6a17e7591774fa92a860f73197797067cf767ce74aa69cc430', 'libindi-data': 'a845d027723f752f238ee8c00580cc94fc677e0175bbe2cce741b68db6bc6f3b', 'python3-botocore': '69f6d0e775e9bbc55ffadbe31847ef3b072e499b66ba66144039ed9cd62f209b', 'bsdmainutils': '891faf1bf9cf3a78140ca0fb47be5e664150a06b32851c066f67b1ba587caf64', 'python3-stevedore': 'fea84d78321f685937d21022b71ffac4be893460874fa442431cfd8b548bdb6a', 'libjs-jstimezonedetect': '7abb3e96a9e8de9bf6b2a869e5a67c2b1473c4842e0b7ac299b4069c793c1ab3', 'python3-hypothesis': 'f8706d9460c43498da6ce1e62b95228be529eedd509f0ae7718ee422ead975fa'}  # gitleaks:allow - public source SHA256
TEXT = {'libice-dev': ['X11-biblioteket Inter-Client Exchange (utvecklingsheaderfiler)', ['Detta paket tillhandahåller huvudgränssnittet till biblioteket X11 Inter-Client Exchange, som möjliggör kommunikation av data mellan X-klienter.', 'Detta paket innehåller utvecklingsheaderfilerna för biblioteket som finns i libice6. Den som inte utvecklar program har troligen liten nytta av paketet.', 'Mer information om X.Org finns på: <URL:http://www.X.org>', 'Denna modul finns på: git://anongit.freedesktop.org/git/xorg/lib/libICE']], 'libindi-data': ['biblioteket Instrument-Neutral Device Interface – gemensamma data', ['INDI (Instrument-Neutral Device Interface) är ett distribuerat, XML-baserat styrprotokoll avsett för att använda astronomiska instrument. INDI är litet, flexibelt, lätt att tolka, skalbart och tillståndslöst. Det stöder vanliga DCS-funktioner som fjärrstyrning, datainsamling och övervakning med mera.', 'Detta paket innehåller datafilerna för INDI-biblioteket.']], 'python3-botocore': ['datadriven kärna på låg nivå för boto 3 (Python 3)', ['Ett lågnivågränssnitt till ett växande antal Amazon Web Services. Paketet botocore utgör grunden för AWS-CLI.', 'Detta paket innehåller modulen för Python 3.']], 'bsdmainutils': ['övergångspaket för fler verktyg från FreeBSD', ['Detta är ett övergångspaket som kan tas bort utan risk.']], 'python3-stevedore': ['hantera dynamiska insticksmoduler för Python-program – Python 3', ['Python gör det enkelt att läsa in kod dynamiskt, vilket gör det möjligt att konfigurera och utöka program genom att upptäcka och läsa in tillägg (insticksmoduler) vid körning. Många program implementerar egna bibliotek för detta med __import__ eller importlib. stevedore undviker att skapa ännu en tilläggsmekanism genom att bygga på setuptools ingångspunkter. Koden för att hantera ingångspunkter tenderar dock att upprepas, så stevedore tillhandahåller hanterarklasser som implementerar vanliga mönster för användning av dynamiskt inlästa tillägg.', 'Detta paket tillhandahåller modulen för Python 3.x.']], 'libjs-jstimezonedetect': ['tar fram nyckeln för tidszonsinformationen som motsvarar tidszonsinställningen', ['Returnerar IANA-nyckeln för den enhets tidszonsinformation som motsvarar dess inställda tidszon. Detta är användbart för att automatiskt identifiera klienternas tidszon utan att behöva fråga användarna.', 'Det utför ingen geografisk positionering och tar inte hänsyn till historiska tidszoner från före 2010.']], 'python3-hypothesis': ['avancerat testbibliotek av Quickcheck-typ för Python 3', ['Hypothesis är ett bibliotek för att testa Python-kod med ett mycket större urval exempel än man rimligen skulle vilja skriva för hand. Det bygger på Haskell-biblioteket Quickcheck och är utformat för att passa sömlöst in i befintliga arbetsflöden för enhetstestning i Python.', 'Hypothesis är både mycket praktiskt och för på flera sätt utvecklingen av enhetstestning framåt. Det är lätt att använda, stabilt och mycket kraftfullt. Om du inte använder Hypothesis för att testa ditt projekt går du miste om något.', 'Detta paket innehåller Python 3-modulen.']]}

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
  if name == 'libice-dev':
   parts = long.split('\n .\n')
   parts[2] = ' Mer information om X.Org finns på:\n <URL:http://www.X.org>'
   parts[3] = ' Denna modul finns på:\n git://anongit.freedesktop.org/git/xorg/lib/libICE'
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
