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
EXPECTED_SOURCE = {'brasero-common': 'e1907aedbb222621d7dfa6d7363d230d86f7e27c45c6635099f16b662da07e6f', 'libdbus-1-dev': '47c3f548d585446a8b42419faaf015f5e502ad78ca9195799975e01c5eabcb20', 'libbrasero-media3-1': 'b96993aeef1d2f00d46df611ea9896742ebdd5439c3806d6eda36a035942070f', 'libkf6dnssd-data': '9d8b0c071967ba1069aba9f5f4ce12ab1531be6ae90db661d401ae731e5a9e2f', 'libkf6calendarcore-data': '8bf058817a4970b514eb2bae9d0f42af1aa0bb25efab78af0d2f69fc183b6ba7', 'dovecot-mysql': 'd90123a76b7253cc8c86141216a614f72368abcce536f425c03c32476a05045c', 'cloud-init': 'ef39fa4e846df2fb8daf9f4511285961f5a92b5d0e5ef923ef9196022d30bd34'}  # gitleaks:allow - public source SHA256
TEXT = {'brasero-common': ['gemensamma filer för CD-bränningsprogrammet och biblioteket Brasero', ['Brasero är ett enkelt program för att bränna, kopiera och radera CD- och DVD-skivor.', 'Detta paket innehåller de gemensamma filerna och översättningarna.']], 'libdbus-1-dev': ['enkelt system för meddelanden mellan processer (headerfiler för utveckling)', ['D-Bus är en meddelandebuss som används för att skicka meddelanden mellan program. Begreppsmässigt ligger det någonstans mellan råa socketar och CORBA i fråga om komplexitet.', 'Se beskrivningen av dbus för mer information om D-Bus i allmänhet.']], 'libbrasero-media3-1': ['CD/DVD-brännarbibliotek för GNOME – körningsbibliotek', ['Libbrasero är ett enkelt bibliotek för att bränna, kopiera och radera CD- och DVD-skivor.', 'Detta paket innehåller det delade biblioteket.']], 'libkf6dnssd-data': ['abstraktion för systemets DNS-SD-funktioner', ['KDNSSD är ett bibliotek för att hantera det DNS-baserade tjänsteupptäcktsprotokollet (DNS-SD), det lager i Zeroconf som möjliggör nätverkstjänster.', 'Detta paket innehåller datafilerna.']], 'libkf6calendarcore-data': ['ramverk för kalenderåtkomst (datafiler)', ['Detta bibliotek ger åtkomst till och hantering av kalenderdata. Det stöder standardformaten iCalendar och vCalendar samt standarden iTIP för gruppschemaläggning.', 'Detta paket innehåller översättningarna.']], 'dovecot-mysql': ['övergångspaket för uppgradering till dovecot-mariadb', ['Detta övergångspaket underlättar smidiga uppgraderingar på system som tidigare använde paketet dovecot-mysql. Det ser till att ersättningspaketet dovecot-mariadb installeras och kan i övrigt tas bort utan risk.']], 'cloud-init': ['initieringssystem för molninstanser i infrastrukturen', ['Cloud-init tillhandahåller ett ramverk och verktyg för att konfigurera och anpassa virtuella maskininstanser på molnplattformar för Infrastructure as a Service (IaaS). Det kan exempelvis ange standardspråkvariant och värdnamn, generera privata SSH-värdnycklar, installera offentliga SSH-nycklar för inloggning på ett standardkonto, ställa in tillfälliga monteringspunkter och köra skript som användaren tillhandahåller.', 'Flera metoder för att överföra data till instansen vid start stöds, däribland standardgränssnitt för olika plattformar.']]}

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
