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
EXPECTED_SOURCE={
 'plasma-desktop-data':'24ea2de4d86c64682729e21560fd1fb52c3d5429c1642ded946174a02ff99008',
 'libpcre2-dev':'b1b3930f0e94109acbbd0a7bc80e3aa3eae147808979ad71f513e79902965be8',
 'libperlio-via-timeout-perl':'e68ec181dbdac8bf71c8c5e03d6bef134fd4ff94e963e8402d1b17e109318b81'}
TEXT={
 'plasma-desktop-data':['Verktyg och gränssnittskomponenter för skrivbordet – datafiler',[
 'Plasma Desktop erbjuder ett vackert skrivbord som drar full nytta av modern datorteknik. Visuella effekter och skalbar grafik gör skrivbordsupplevelsen både smidig och behaglig för ögat. Plasma Desktops utseende ger inte bara skönhet, utan används också för att effektivt stödja och förbättra ditt arbete vid datorn utan att distrahera.',
 'Detta paket ingår i KDE Plasma.',
 'Detta paket innehåller datafilerna för Plasma-skalet.']],
 'libpcre2-dev':['PCRE2-biblioteket för Perl-kompatibla reguljära uttryck – utvecklingsfiler',[
 'Detta är PCRE2, den nya implementationen av PCRE, ett bibliotek med funktioner för stöd för reguljära uttryck vars syntax och semantik ligger så nära programspråket Perl 5 som möjligt. Nya projekt bör använda detta bibliotek i stället för det äldre biblioteket, som förvirrande nog kallas pcre3 i Debian.',
 'Till skillnad från föregående version av PCRE ingår inget C++-bibliotek i PCRE2. Användare som vill slippa porta sin C++-kod till PCRE2:s C-API kan överväga paketet libre2-dev i Debian, som försöker tillhandahålla ett C++-API liknande det som libpcrecpp erbjöd i tidigare versioner av PCRE.',
 'Detta paket innehåller utvecklingsfilerna, däribland huvudfiler, statiska bibliotek och dokumentation.']],
 'libperlio-via-timeout-perl':['PerlIO-lager som lägger till tidsgränser för läsning och skrivning',[
 'PerlIO::via::Timeout implementerar ett PerlIO-lager som lägger till tidsgränser för läsning och skrivning. Det kan vara användbart för att undvika att blockeras vid åtkomst till ett handtag för en fil, en sockel eller liknande och för att avbryta efter en viss tid.']]
}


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
