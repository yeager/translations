#!/usr/bin/env python3
"""Correct five source-compared drafts, then run all local QA tools."""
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
EXPECTED_SOURCE = {'libmatemixer-common': 'f8c9e911c088e23e5678c9c87605b120aabb5d1301bf970493d1a4100d3b06f6', 'libmate-panel-applet-4-1': '5a42b9e9130da1944f64052da97468b92d6e2014fa4e978e785b1bc044577237', 'libvirt-daemon-config-nwfilter': '402d4aa1f7fe070364f059ed960aa5b1cb8a7d4b84b7eee319d71cefd7098fcb', 'libgoffice-0.10-10t64': 'd806df9ba48e440dff7fefc15086911771f87e24dc1bcad3b000ef2de7952116'}
TEXT = {'libmatemixer-common': ['Mixerbibliotek för MATE Desktop – gemensamma filer', ['Mixerbibliotek för MATE Desktop. Det tillhandahåller ett abstrakt API för åtkomst till mixerfunktionerna i ljudsystemen PulseAudio, ALSA och OSS.', 'Detta paket innehåller de arkitekturoberoende filerna.']], 'libmate-panel-applet-4-1': ['Bibliotek för MATE Panels panelprogram', ['MATE Panel är en väsentlig del av MATE Desktop och tillhandahåller verktygsfältsliknande ”paneler” som kan fästas vid skrivbordets kanter. De används för att starta program och bädda in andra funktioner, såsom snabbstartsikoner, klockan, aviseringsområdet, volymkontroller och batteriets laddningsindikator, samt verktyg för allt från väderprognoser till systemövervakning.', 'Detta paket innehåller biblioteket för MATE Panels panelprogram.']], 'libvirt-daemon-config-nwfilter': ['Virtualiseringsdemon – konfigurationsfiler för standardnätverksfilter', ['libvirt tillhandahåller ett långsiktigt stabilt API för att kommunicera med olika hypervisorer. Arkitekturen är mycket modulär och de flesta funktionerna är implementerade som valfria drivrutiner. Det kan användas från C och flera andra programspråk och ligger till grund för virtualiseringslösningar anpassade för en rad användningsfall.', 'Detta paket innehåller konfigurationen för standarduppsättningen nätverksfilter.']], 'libgoffice-0.10-10t64': ['Bibliotek för dokumentorienterade objekt – körningsfiler', ['GOffice är ett bibliotek med dokumentorienterade objekt och verktyg som bygger på GLib och Gtk+.', 'Detta är filerna som behövs för att köra program som använder GOffice.']]}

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
