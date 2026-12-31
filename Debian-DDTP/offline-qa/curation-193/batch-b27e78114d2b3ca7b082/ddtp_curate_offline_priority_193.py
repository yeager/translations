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
EXPECTED_SOURCE = {'libtorsocks': '9f992f4228c49d19040702980e2e5d6af5580c9b768f5ebca290e0c92ec03509', 'libcharon-extauth-plugins': '46cf4dfeed0a175d76552c4598586468ad313a54b02de1779e0b9953d077ea74'}  # gitleaks:allow - public source SHA256
TEXT = {'libtorsocks': ['använd SOCKS-kompatibla program med Tor (bibliotek)', ['Torsocks låter dig dirigera nätverkstrafiken från enskilda SOCKS-kompatibla program genom Tor-nätverket. Det ser också till att DNS-frågor hanteras korrekt och blockerar uttryckligen all UDP-trafik från det aktuella programmet. Ett program kan dock läcka användar- eller systemdata på en nivå som varken Tor eller torsocks kan kontrollera, så det går inte att ge en hundraprocentig garanti för att program är säkra att använda med Tor.', 'Detta är det interna bibliotek som används i LD_PRELOAD för att torsocks ska fungera. Ett flerarkitekturskript medföljer.']], 'libcharon-extauth-plugins': ['strongSwan-biblioteket charon (insticksmoduler för utökad autentisering)', ['VPN-paketet strongSwan använder den inbyggda IPsec-stacken i standardkärnan för Linux och använder IKEv2-protokollet för att upprätta anslutningar.', 'Detta paket tillhandahåller eap-mschapv2, en insticksmodul för utökad autentisering till charon-biblioteket. Den hanterar protokollet EAP-MSCHAPv2 med lösenord/NT-hashvärden. Den används på klientsidan för att ansluta till vissa VPN-koncentratorer som konfigurerats för Windows 7 eller senare och moderna versioner av OS X/iOS med IKEv2 (identifiering med publik nyckel, autentisering med MSCHAPv2).']]}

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
