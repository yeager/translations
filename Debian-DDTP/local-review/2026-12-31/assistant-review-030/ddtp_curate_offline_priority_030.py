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
 'gvfs': ('Virtuellt filsystem för användarrymden – GIO-modul', [
  'gvfs är ett virtuellt filsystem för användarrymden där monteringar körs som separata processer som man kommunicerar med via D-Bus. Det innehåller också en GIO-modul som ger alla program som använder GIO-API:et stöd för gvfs. Det går även att göra gvfs-monteringarna tillgängliga för program som inte använder GIO via FUSE.',
  'Detta paket innehåller GIO-modulen som låter program använda gvfs-monteringarna.']),
 'libvdpau1': ('API för videodekodning och presentation för Unix (bibliotek)', [
  'VDPAU (Video Decode and Presentation API for Unix) är ett bibliotek (libvdpau med öppen källkod) och ett API som utvecklades av NVIDIA, ursprungligen för GeForce 8-serien och senare grafikhårdvara, med sikte på X Window System på Unix-operativsystem (inklusive Linux, FreeBSD och Solaris). VDPAU-API:et gör det möjligt för videoprogram att avlasta delar av videodekodningen och efterbearbetningen av video till GPU:ns videohårdvara.',
  'Detta paket innehåller VDPAU:s omslags- och spårningsbibliotek.']),
 'libtwolame0': ('Bibliotek för kodning av MPEG Audio Layer 2', [
  'TwoLAME är en optimerad MPEG Audio Layer 2-kodare. Den bygger på tooLAME av Mike Cheng, som i sin tur bygger på ISO dist10-koden och delar av LAME.',
  'TwoLAME stöder inte kodning av MPEG Audio Layer 3 (MP3) på grund av patentfrågor kring MP3.',
  'Eftersom de flesta MPEG Audio-spelare kan spela filer i lager 2 (MP2) är TwoLAME dock en mycket bra direkt ersättning för LAME och andra kodare för lager 3.',
  'Detta paket innehåller det delade biblioteket.']),
 'libfwupd3': ('Bibliotek för demonen för firmwareuppdatering', [
  'fwupd är en demon som låter program i användarens session uppdatera enheters firmware. Du kan visa och installera uppdateringar med en grafisk programhanterare som GNOME Software, med kommandoradsverktyget eller direkt via systemets D-Bus-gränssnitt. Firmwareuppdateringar stöds för flera olika tekniker. Se <https://github.com/fwupd/fwupd> för mer information.',
  'Detta paket tillhandahåller biblioteket som används av demonen.']),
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
