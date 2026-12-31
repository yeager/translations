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
EXPECTED_SOURCE = {'imvirt-helper': 'c35d31745bb4e485b1672ebf6e3a2a7e13bccd9fd033e0b7e2b725e1793f93f8', 'mangohud': 'c3cff831329cd2e57a1e0dc75cba643fb308eb2d18ca912cdc9c5f30525e9ded', 'libzita-resampler1': '51aa9f026d9fb3a79dc1254a5bed511f6c235960f1064492c0bfdfd18ecaffc8', 'sendmail-base': '575dd7c349f98b0d0c6010dfe21ab9f0da79b81a8fd84797bab04a964febd710'}
TEXT = {'imvirt-helper': ['Hjälpprogram för att upptäcka olika virtualiseringstekniker', ['Detta paket innehåller flera hjälpprogram från imvirt för att identifiera olika virtualiseringsmiljöer.', 'Den här versionen kan upptäcka följande virtualiseringstekniker:\n  ARAnyM\n  KVM\n  lguest\n  LXC\n  OpenVZ/Virtuozzo\n  QEMU\n  UML\n  VMware GSX, ESX, Workstation\n  Virtual PC/Virtual Server\n  VirtualBox\n  Xen (paravirtualiserat och icke-paravirtualiserat)', 'Och mycket mer.']], 'mangohud': ['Vulkan/OpenGL-överlägg för övervakning av FPS, temperaturer och belastning', ['MangoHud är ett mycket anpassningsbart överlägg för Vulkan- och OpenGL-program som visar FPS, temperaturer, processor- och grafikprocessorbelastning med mera.', 'Detta paket innehåller biblioteken för MangoHud och ett skript som heter mangohud för att starta det i valfritt OpenGL- eller Vulkan-program. För att få data från Nvidias grafikprocessorer behöver du installera libxnvctrl0.']], 'libzita-resampler1': ['C++-bibliotek för omsampling av ljudsignaler', ['Zita resampler är ett C++-bibliotek för omsampling av ljudsignaler. Det är utformat för snabb bearbetning i realtid och högkvalitativ konvertering av samplingsfrekvensen.', 'Biblioteket arbetar med signaler i flyttalsformat med enkel precision. Vid flerkanalsdrift förutsätts både in- och utsignalerna vara lagrade som sammanflätade sampel.', 'API:et gör det möjligt att väga kvalitet mot processorbelastning. Den senare kan varieras inom ett intervall på ungefär 1:6. Även vid högsta kvalitetsinställningen är libzita-resampler snabbare än de flesta liknande bibliotek, till exempel libsamplerate.', 'Detta paket innehåller det delade biblioteket för libzita-resampler.']], 'sendmail-base': ['Basfiler för den kraftfulla, effektiva och skalbara e-posttransportagenten', ['Sendmail är en alternativ e-posttransportagent (MTA) för Debian. Den lämpar sig för avancerade e-postkonfigurationer, vilket också innebär att konfigurationen kan vara komplicerad.', 'Detta paket innehåller de arkitekturoberoende basdelarna av sendmail-paketen.']]}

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
  formatted=[(' '+p.replace('\n  ', '\n  ')) if '\n' in p else textwrap.fill(p,79,initial_indent=' ',subsequent_indent=' ',break_long_words=False,break_on_hyphens=False) for p in paras]
  long='\n .\n'.join(formatted)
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
