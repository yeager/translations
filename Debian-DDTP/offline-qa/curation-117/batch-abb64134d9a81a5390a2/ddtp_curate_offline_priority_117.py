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
EXPECTED_SOURCE = {'wine32-preloader': '672c991800f8c8cfd1bd327d7866cd53683dcd9fa838c15725809bf3e39403c3', 'wine64-preloader': '19605ad74d12c602804dc67652d8f5ab7a29449725331fdae5b7cef74cd730b4', 'libstdc++6-armhf-cross': 'ab44337364cfdc92db00d6b19ee18bdd2687ee8a26d628b9313edb77bea9d32d', 'bacula-director-pgsql': '601c433a6cdbfb7f978dc9996819eced0896325bf70da4321e085d6163ad50ae'}  # gitleaks:allow - public source SHA256
TEXT = {'wine32-preloader': ('Windows API-implementation – förlänkad 32-bitarsladdare', ['Wine är en fri implementation av MS-Windows API.', 'Detta paket tillhandahåller den förlänkade laddaren för 32-bitars Windows-program.']), 'wine64-preloader': ('Windows API-implementation – förlänkad 64-bitarsladdare', ['Wine är en fri implementation av MS-Windows API.', 'Detta paket tillhandahåller den förlänkade laddaren för 64-bitars Windows-program.']), 'libstdc++6-armhf-cross': ('GNU:s C++-standardbibliotek v3 (armhf)', ['Detta paket innehåller ett extra körbibliotek för C++-program byggda med GNU-kompilatorn.', 'libstdc++-v3 är en fullständig omskrivning av det tidigare libstdc++-v2, som ingick till och med g++-2.95. Den första versionen av libstdc++-v3 kom i g++-3.0.', 'Detta paket innehåller filer för armhf-arkitekturen för användning vid korskompilering.']), 'bacula-director-pgsql': ('nätverksbaserad säkerhetskopieringstjänst – PostgreSQL-lagring för Director', ['Bacula är en uppsättning program för att hantera säkerhetskopiering, återställning och verifiering av data över ett nätverk med datorer av olika slag.', 'Tjänsten Bacula Director övervakar alla säkerhetskopierings-, återställnings-, verifierings- och arkiveringsåtgärder. Den kan köras som en demon eller som en förgrundstjänst som administratörer kan använda för att schemalägga säkerhetskopieringar och återställa filer.', 'Detta paket lagrar Baculas katalog i en PostgreSQL-databas och lämpar sig därför för stora installationer.'])}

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
