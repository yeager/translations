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
EXPECTED_SOURCE = {'xmlstarlet': 'f9ca6d24cb0b713ea5ed20a33a06201b928bb0cd6bf3bbe3c9de9020ca4358b2'}
TEXT = {'xmlstarlet': ['Kommandoradsverktyg för XML', ['XMLStarlet är en uppsättning kommandoradsverktyg som kan användas för att omvandla, söka i, validera och redigera XML-dokument och filer med enkla skalkommandon, på samma sätt som man arbetar med vanliga textfiler med UNIX-kommandon som grep, sed, awk, diff, patch och join.', 'Dessa kommandoradsverktyg kan användas både av dem som hanterar många XML-dokument vid UNIX-skalets kommandoprompt och för automatiserad XML-bearbetning med skalskript.', 'Verktygssatsen omfattar alternativ för följande\nKontrollera eller validera XML-filer (kontroll av välformadhet, DTD, XSD, RelaxNG)\nBeräkna värden av XPath-uttryck i XML-filer (till exempel löpande summor)\nSöka i XML-filer efter träffar på angivna XPath-uttryck\nTillämpa XSLT-stilmallar på XML-dokument (inklusive stöd för EXSLT och överföring av parametrar till stilmallar)\nStälla frågor till XML-dokument (till exempel om värden för vissa element eller attribut, sortering med mera)\nÄndra eller redigera XML-dokument (till exempel ta bort vissa element)\nFormatera eller ”snygga till” XML-dokument (till exempel ändra indrag)\nHämta XML-dokument via http://- eller ftp://-adresser\nBläddra i XML-dokuments trädstruktur (på samma sätt som kommandot ”ls” för kataloger)\nInfoga ett XML-dokument i ett annat med XInclude\nKanonisera XML med c14n\nKoda eller avkoda särskilda XML-tecken i indatatext\nSkriva ut en katalog som ett XML-dokument\nKonvertera XML till PYX-format (baserat på ESIS – ISO 8879) och omvänt']]}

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
  def format_paragraph(p):
   lines=p.splitlines()
   return '\n'.join(textwrap.fill(line,79,initial_indent='  ' if i else ' ',subsequent_indent='   ' if i else ' ',break_long_words=False,break_on_hyphens=False) for i,line in enumerate(lines))
  long = '\n .\n'.join(format_paragraph(p) for p in paras)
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
    db.execute("INSERT INTO jobs(package,source,candidate,rank,release,item,status,evidence) VALUES(?,?,?,?,?,?,'assistant_compared',?) ON CONFLICT(package,source,candidate) DO UPDATE SET item=excluded.item,evidence=excluded.evidence,status=excluded.status,retry=0 WHERE jobs.status='superseded'",(name,source,new,rank,release,json.dumps(item,ensure_ascii=False),json.dumps(entry,ensure_ascii=False)))
   print(name,'local comparison recorded',flush=True)
 db.close()

if __name__=='__main__':main()
