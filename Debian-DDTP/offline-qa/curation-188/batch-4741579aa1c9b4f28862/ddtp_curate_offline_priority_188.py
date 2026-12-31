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
EXPECTED_SOURCE = {'rygel-playbin': '8333a3d3d72e3e49619ad73dc9b2ddc3f14a32d015d268181b248e0110ab9c2c', 'librhino-java': '7fdbdd0c959d8d07f37e3a4ddd33d848cf7f8d91623f64f9ca9783b3ab59a159', 'libwpg-0.3-3': '593af18814e1c9d064693a5579990eeeb1b2e93160987a0e09cdbfea9bf4890a', 'ibus-mozc': 'd4e9959190e04134c272b049950c971ea20a1eea95dd37475fa7abe958be6da9', 'python3-dulwich': '325273022fe51779d876995b335d42b653cfa6da9d600430a8b67b665b485e99', 'powerline': '91dc198c30b6ad99ed6a292a68f7a05498cbcb6833c1cc0afb656d334857331c', 'vlc-l10n': '149885b2f8987da93286ac72631e7a0631e003933aec93fc2a9d620b9b7ab92f', 'libbcpg-java': '65add289e1c867147553f207f3400ccb71610551399f3b213a79810e363d1b6e'}  # gitleaks:allow - public source SHA256
TEXT = {'rygel-playbin': ['GNOME:s UPnP/DLNA-tjänster – GStreamer-insticksmodul för medierendering', ['Rygel är en medielösning för hemmet som gör det enkelt att dela ljud, video och bilder samt styra medieuppspelare i hemnätverket. Tekniskt sett är det både en UPnP AV-medieserver och en medierenderare som implementeras med insticksmoduler. Samverkan med andra enheter på marknaden uppnås genom att följa DLNA:s mycket strikta krav och vid behov omvandla medier till format som klientenheterna kan hantera.', 'Detta paket innehåller Playbin-insticksmodulen, som är en medierenderare. Med den installerad kan Rygel återge (visa/spela upp) medier lokalt från andra nätverksresurser (medieservrar) via GStreamers playbin2.']], 'librhino-java': ['bibliotek för JavaScript-motorn Rhino', ['Rhino är en implementation av språket JavaScript helt skriven i Java. Den bäddas vanligtvis in i Java-program för att ge slutanvändarna skriptstöd.', 'Detta paket innehåller endast Java-biblioteket och ingen tolk. För att få Rhino-tolken installerar du paketet rhino.']], 'libwpg-0.3-3': ['bibliotek för import och konvertering av WordPerfect-grafik (delat bibliotek)', ['Libwpg är en samling bibliotek och verktyg för att arbeta med grafik i WPG-format (WordPerfect Graphics). WPG används bland annat i Corels programvara, exempelvis WordPerfect(tm) och Presentations(tm).', 'Detta paket innehåller det delade biblioteket.']], 'ibus-mozc': ['Mozc-motor för IBus – klient för inmatningsmetoden Mozc', ['IBus är en Intelligent Input Bus, ett nytt ramverk för inmatning i Linux. Det erbjuder ett funktionsrikt och användarvänligt gränssnitt för inmatningsmetoder. Det kan också hjälpa utvecklare att enkelt utveckla inmatningsmetoder.', 'Mozc är en japansk inmatningsredigerare (IME) utformad för flera plattformar som Chromium OS, Windows, Mac och Linux.', 'ibus-mozc tillhandahåller klientdelen av inmatningsmetoden Mozc.', 'Detta projekt med öppen källkod har sitt ursprung i Google Japanese Input.']], 'python3-dulwich': ['Python-bibliotek för Git – Python 3-modul', ['Dulwich är en Python-implementation av de filformat och protokoll som används av versionshanteringssystemet Git. Det kan för närvarande läsa från och skriva till befintliga Git-arkiv och implementerar protokollet för att skicka och ta emot paket från fjärrservrar.', 'Alla funktioner finns i ren Python, men för bättre prestanda finns även ersättningar för vissa moduler skrivna i C. Detta paket innehåller högprestandaversionerna.', 'Detta paket innehåller modulen byggd för Python version 3.x.']], 'powerline': ['verktyg för kommandoprompt och statusrad', ['Powerline är en insticksmodul för statusraden i vim och tillhandahåller statusrader och prompter för flera andra program, däribland zsh, bash, tmux, IPython, Awesome och Qtile.']], 'vlc-l10n': ['översättningar för VLC', ['VLC är mediespelaren från VideoLAN-projektet. Den spelar MPEG-, MPEG-2-, MPEG-4-, DivX-, MOV-, WMV-, QuickTime-, WebM-, FLAC-, MP3- och Ogg/Vorbis-filer samt DVD, VCD, poddar och multimedieströmmar från olika nätverkskällor.', 'Detta paket innehåller översättningarna för mediespelaren VLC.']], 'libbcpg-java': ['generatorer och bearbetningsverktyg för OpenPGP från Bouncy Castle', ['Bouncy Castle Crypto-paketet är en Java-implementation av kryptografiska algoritmer.', 'Detta paket innehåller generatorer och bearbetningsverktyg för OpenPGP (RFC 2440).']]}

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
    db.execute("INSERT OR IGNORE INTO jobs(package,source,candidate,rank,release,item,status,evidence) VALUES(?,?,?,?,?,?,'assistant_compared',?)",(name,source,new,rank,release,json.dumps(item,ensure_ascii=False),json.dumps(entry,ensure_ascii=False)))
   print(name,'local comparison recorded',flush=True)
 db.close()

if __name__=='__main__':main()
