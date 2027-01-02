#!/usr/bin/env python3
"""Compare and correct the ranked Qt platform group against signed English."""
import hashlib
import json
import re
import subprocess
import sys
import textwrap
import time
from pathlib import Path

from ddtp_build_debian_fallback import INDEX, descriptions, verify_indexes
from ddtp_offline_review import connect, SPOOL
from ddtp_queue_correct_worker import sha, candidate_sha
from ddtp_queue_review_corrected import canon
from ddtp_send_parallel import validate
from ddtp_structure_gate import structure_issues
from ddtp_surface_language import issues

ROOT = Path(__file__).resolve().parent
TITLES = {
 'qml-module-qtquick-controls': 'Qt 5 QML-modul för Quick Controls',
 'qml-module-qtquick-dialogs': 'Qt 5 QML-modul för Quick Dialogs',
 'qml-module-qt-labs-folderlistmodel': 'Qt 5 QML-modul för FolderListModel',
 'qml-module-qt-labs-settings': 'Qt 5 QML-modul för inställningar',
 'qml-module-qtquick-privatewidgets': 'Qt 5 QML-modul för Private Widgets',
 'qml-module-qt-labs-platform': 'Qt 5 QML-modul för qt.labs.platform',
 'qdbus-qt5': 'D-Bus-verktyg för Qt 5',
 'qtpaths6-bin': 'Binärfil för frågeverktyget qtpaths i Qt 6',
 'qtpaths6': 'Frågeverktyget qtpaths för Qt 6',
}
NOTES = {name: 'Compared the full source and Swedish text, preserving exact identifiers and correcting mistranslated functionality.' for name in TITLES}

def correct(name, text):
 replacements = {
  'qml-module-qtquick-controls': [('kompletta gränssnitt', 'fullständiga gränssnitt')],
  'qml-module-qt-labs-folderlistmodel': [('MappListModel', 'FolderListModel'), ('en mapp för filsystem', 'en mapp i filsystemet')],
  'qml-module-qt-labs-settings': [('inställningarna QML modulen för Qt deklarativa', 'QML-modulen för inställningar i Qt Declarative')],
  'qml-module-qtquick-privatewidgets': [('modulen Privata grafiska komponenter', 'modulen Private Widgets')],
  'qml-module-qt-labs-platform': [('Qt- grafiska komponenter', 'Qt Widgets'), ('infödda dialogrutor', 'plattformens egna dialogrutor'), ('en infödd implementation', 'en plattformsspecifik implementation')],
  'qdbus-qt5': [('D- Bus', 'D-Bus'), ('QtDbus-biblioteket', 'QtDBus-biblioteket')],
  'qtpaths6-bin': [('qtpathar', 'qtpaths'), ('qtpathors6', 'qtpaths6')],
  'qtpaths6': [('Qtpaths är en kommandoradsklient för att fråga QStandardPaths och QLibraryInfo', 'qtpaths är en kommandoradsklient för att hämta information från QStandardPaths och QLibraryInfo'), ('Detta paket innehåller också plattformsspecifikationerna, eftersom standardvägarna är beroende av vissa sökvägar på arkitekturen', 'Paketet innehåller också plattformsspecifikationerna, eftersom vissa sökvägar i standardvägarna beror på arkitekturen')],
 }
 for old, new in replacements.get(name, []):
  pattern = r'\s+'.join(re.escape(word) for word in old.split())
  text, count = re.subn(pattern, new, text)
  if count != 1: raise ValueError('Correction not uniquely applicable: '+name+' '+old)
 return text

def main():
 verify_indexes()
 wanted = set(TITLES)
 english = {}
 for path in (INDEX/'Translation-en.xz', INDEX/'Translation-contrib-en.xz'):
  for md5, package, lines in descriptions(path):
   if package in wanted:
    short = lines[0].removeprefix('Description-en: ').removeprefix('Description: ')
    long = '\n'.join(lines[1:])
    if hashlib.md5((short+'\n'+long+'\n').encode()).hexdigest() == md5:
     english[(package,md5)] = (short,long)
 db = connect()
 selected = []
 for name, title in TITLES.items():
  rows = db.execute("SELECT source,candidate,item,rank,release FROM jobs WHERE package=? AND status IN ('model_pending','needs_check') ORDER BY rank,source", (name,)).fetchall()
  if not rows:
   continue
  variants = []
  for source, old, raw, rank, release in rows:
   item = json.loads(raw)
   assert sha(item['original_short'],item['original_long']) == source and candidate_sha(item) == old
   signed = english.get((name,item['description_md5']))
   if not signed or canon(item['original_short']) != canon(signed[0]) or canon(item['original_long']) != canon(signed[1]):
    raise ValueError('Signed source mismatch: '+name)
   variants.append((source,old))
  source,old,raw,rank,release = rows[0]
  item = json.loads(raw)
  long = correct(name, item['candidate_long'])
  long = '\n .\n'.join(textwrap.fill(' '.join(p.split()), width=79, initial_indent=' ',
                                  subsequent_indent=' ', break_long_words=False,
                                  break_on_hyphens=False)
                        for p in re.split(r'\n[ \t]*\.[ \t]*\n', long.strip()))
  revised = dict(item,candidate_short=title,candidate_long=long,language_checked=True,second_pass_checked=False,advisory_only=True)
  validate(revised)
  if structure_issues(item['original_long'],long) or issues(revised):
   raise ValueError('Language gate: '+name+' '+str(issues(revised)))
  selected.append((name,source,old,revised,rank,release,variants))
 if not selected:
  print('No pending revisions'); return
 batch = SPOOL/'DDTP-qt-platform-review-007.json'
 rows = [r[3] for r in selected]
 if batch.exists():
  if json.loads(batch.read_text()) != rows: raise ValueError('Existing batch differs')
 else:
  with batch.open('x') as out:
   json.dump(rows,out,ensure_ascii=False,indent=2);out.write('\n')
 subprocess.run([sys.executable,str(ROOT/'ddtp_alla_granskningar.py'),str(batch)],check=True,cwd=ROOT,timeout=900)
 report = json.loads(batch.with_name(batch.stem+'-alla-granskningar.json').read_text())
 assert report['batch_sha256'] == hashlib.sha256(batch.read_bytes()).hexdigest()
 checks = {r['package']:r for r in report['rows']}
 with db:
  for name,source,old,item,rank,release,variants in selected:
   q=checks[name]; new=candidate_sha(item)
   if not q['all_five_reports_current'] or q['lint_errors'] or q['candidate_sha256']!=new or q['source_sha256']!=source:
    raise ValueError('QA rejected: '+name)
   updated=0
   for s,t in variants:
    updated += db.execute("UPDATE jobs SET status='superseded' WHERE package=? AND source=? AND candidate=? AND status IN ('model_pending','needs_check')",(name,s,t)).rowcount
   if updated != len(variants):
    raise ValueError('Concurrent change: '+name)
   evidence=dict(package=name,source_sha256=source,candidate_sha256=new,item=item,status='local_assistant_compared',compared_at=time.time(),independent_account_review=False,manual_note=NOTES[name])
   if new == old:
    db.execute("UPDATE jobs SET status='assistant_compared',item=?,evidence=?,retry=0 WHERE package=? AND source=? AND candidate=?",(json.dumps(item,ensure_ascii=False),json.dumps(evidence,ensure_ascii=False),name,source,new))
   else:
    db.execute("INSERT INTO jobs(package,source,candidate,rank,release,item,status,evidence) VALUES(?,?,?,?,?,?,'assistant_compared',?)",(name,source,new,rank,release,json.dumps(item,ensure_ascii=False),json.dumps(evidence,ensure_ascii=False)))
   print(name,'local comparison recorded',flush=True)
 db.close()

if __name__ == '__main__': main()
