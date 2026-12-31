#!/usr/bin/env python3
"""Correct four source-compared drafts, then run all local QA tools."""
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

TEXT = {
 'libkleo-data': ('KDE PIM:s kryptografiska bibliotek – datafiler', [
  'Detta paket innehåller datafilerna som används av libkleo, ett bibliotek för Kleopatra och andra delar av KDE som använder certifikatbaserad kryptografi.',
  'Detta paket ingår i KDE PIM-modulen.']),
 'python3-debianbts': ('Python-gränssnitt till Debians felrapporteringssystem', [
  'Detta paket tillhandahåller modulen debianbts, som gör det möjligt att fråga Debians felrapporteringssystem BTS via dess SOAP-gränssnitt och returnerar svaret i Pythons egna datatyper.']),
 'libxfce4windowing-0-0': ('Bibliotek med Wayland-verktygsfunktioner för Xfce4', [
  'Ett abstraktionsbibliotek som försöker presentera fönsterbegrepp (skärmar, toppnivåfönster, arbetsytor med mera) på ett sätt som är oberoende av fönstersystemet.']),
 'libdbusmenu-qt5-2': ('Qt-implementation av DBusMenu-protokollet', [
  'Detta bibliotek tillhandahåller en Qt-implementation av DBusMenu-protokollet.',
  'DBusMenu-protokollet gör det möjligt för program att exportera och importera sina menyer över D-Bus.',
  'Detta paket tillhandahåller det delade biblioteket libdbusmenu-qt2.']),
 'vlc-bin': ('Binärfiler från VLC', [
  'VLC är VideoLAN-projektets mediaspelare. Den spelar MPEG-, MPEG-2-, MPEG-4-, DivX-, MOV-, WMV-, QuickTime-, WebM-, FLAC-, MP3- och Ogg/Vorbis-filer, DVD:er, VCD:er, poddar och multimedieströmmar från olika nätverkskällor.',
  'Detta paket innehåller VLC-binärfilerna.']),
}

def main():
 db = connect()
 selected = []
 for name, (short, paras) in TEXT.items():
  row = db.execute("SELECT source,candidate,item,rank,release FROM jobs WHERE package=? AND status IN ('model_pending','needs_check') ORDER BY rank LIMIT 1", (name,)).fetchone()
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
   updated=db.execute("UPDATE jobs SET status='superseded' WHERE package=? AND source=? AND candidate=? AND status IN ('model_pending','needs_check')",(name,source,old)).rowcount
   if not updated:continue
   entry=dict(package=name,source_sha256=source,candidate_sha256=new,item=item,status='local_assistant_compared',compared_at=time.time(),independent_account_review=False,manual_note='Assistant compared the complete source and corrected Swedish text, including technical names and paragraph coverage.')
   if new==old:
    db.execute("UPDATE jobs SET status='assistant_compared',item=?,evidence=?,retry=0 WHERE package=? AND source=? AND candidate=?",(json.dumps(item,ensure_ascii=False),json.dumps(entry,ensure_ascii=False),name,source,new))
   else:
    db.execute("INSERT OR IGNORE INTO jobs(package,source,candidate,rank,release,item,status,evidence) VALUES(?,?,?,?,?,?,'assistant_compared',?)",(name,source,new,rank,release,json.dumps(item,ensure_ascii=False),json.dumps(entry,ensure_ascii=False)))
   print(name,'local comparison recorded',flush=True)
 db.close()

if __name__=='__main__':main()
