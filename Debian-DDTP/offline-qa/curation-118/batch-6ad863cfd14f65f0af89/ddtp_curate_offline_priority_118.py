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
EXPECTED_SOURCE = {'hwloc-nox': '4495b3290f7799baac84f9f7a39059db07272684fd86c0e9a3774a784d1ddcad', 'compizconfig-settings-manager': '3de7f88dfc50140ac7cda160b0eba9f408fdc9c3a69c708d5723d3195665d1b2', 'libcpp-httplib0.41': 'df8e1e89a2a1e3f19bb719f98a69cdcb54a938ddd8d1b3096f14392f68cb368c'}  # gitleaks:allow - public source SHA256
TEXT = {'hwloc-nox': ('hierarkisk vy av datorn – verktyg utan X-stöd', ['Hardware Locality (hwloc) tillhandahåller en portabel abstraktion av moderna arkitekturers hierarkiska topologi över olika operativsystem, versioner och arkitekturer. Syftet är främst att hjälpa program för högprestandaberäkningar att samla in information om maskinvaran så att de kan utnyttja den effektivt.', 'hwloc ger en hierarkisk vy av datorn, NUMA-minnesnoder, socklar, delade cacheminnen, kärnor och samtidig flertrådning. Det samlar också in olika attribut, såsom information om cache och minne.', 'hwloc stöder äldre kärnor som saknar topologiinformation i sysfs, med stöd för cpusets, frånkopplade processorer och Kerrighed.', 'Detta paket innehåller verktyg för att visa datorns topologi (lstopo och hwloc-ls, utan X-stöd), hantera processormasker (hwloc-calc) och binda processer till processorer (hwloc-bind).']), 'compizconfig-settings-manager': ('grafisk inställningshanterare för Compizconfig', ['Compiz Reloaded är resultatet av återföreningen av Beryl-projektet och gemenskapen kring fönsterhanteraren Compiz. Det syftar till att erbjuda en lättanvänd och underhållande fönstermiljö som utnyttjar grafikhårdvaran för imponerande effekter, hög hastighet och stor användbarhet.', 'Detta paket tillhandahåller en Python-baserad inställningshanterare, ett grafiskt gränssnitt för att administrera de olika alternativen för Compiz.']), 'libcpp-httplib0.41': ('C++-bibliotek för HTTP/HTTPS-servrar och klienter', ['cpp-httplib är ett plattformsoberoende HTTP/HTTPS-bibliotek för C++11 med fokus på enkel användning. Det är ett flertrådat HTTP-bibliotek med blockerande anrop. Om du söker ett bibliotek med icke-blockerande anrop är detta inte rätt bibliotek.'])}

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
