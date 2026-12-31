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
EXPECTED_SOURCE = {'libzipios++0v5': '80ee17fc440aba6478924a44fe6f6163d38bd9d64ac3401fa9c82017e728b347', 'fonts-tlwg-sawasdee-otf': 'fa22c5e9cb85f9e0893d9aa011a956038b765df27d458f9ff9f990dc4ed53ec6', 'fonts-tlwg-waree-otf': 'a2613e329f7306ebf0ad9bc533c8b83b8c2a606569af7001761d8f9de154f049', 'fonts-tlwg-norasi-otf': '1d0cf351c60554091150789b62944d1b6be49481cdadcf3859a224194bf21d95', 'fonts-tlwg-purisa-otf': '614f1557745b0de33f1158596ea7fd3f4c210ea32e4e00ad9d7dbb06873e9b72', 'libcommons-compress-java': 'a5e83b45f7e07e5da2ed09a78cdcbffb3bd1252a2e243de35158530c12fabd65', 'libwacom-bin': '89048028b224786b6781f0e0c018ff743b1411c06b4bc2b0acf3ff78713745ab'}
TEXT = {'libzipios++0v5': ['Litet C++-bibliotek för läsning av zip-filer (bibliotek)', ['Zipios++ är ett C++-bibliotek liknande java.util.zip för att läsa och skriva zip-filer. Åtkomst till enskilda poster ges via standardbibliotekets iostreams i C++. Ett enkelt skrivskyddat virtuellt filsystem som monterar vanliga kataloger och zip-filer tillhandahålls också.', 'Detta paket innehåller det delade biblioteket.']], 'fonts-tlwg-sawasdee-otf': ['Thailändskt OpenType-teckensnitt Sawasdee', ['Detta paket tillhandahåller det dekorativa thailändska teckensnittet Sawasdee från TLWG i OpenType-format.', 'Teckensnittet har runda thailändska glyfer för dekoration. Det kan också användas i stilfull brödtext.']], 'fonts-tlwg-waree-otf': ['Thailändskt OpenType-teckensnitt Waree', ['Detta paket tillhandahåller det thailändska teckensnittet Waree från TLWG i OpenType-format.', 'Teckensnittet har DejaVu-kompatibla thailändska glyfer med mått optimerade för användargränssnitt på skärmen. Till exempel är radavståndet mindre än i vanliga typografiska utformningar, så att fler rader kan visas på skärmen.']], 'fonts-tlwg-norasi-otf': ['Thailändskt OpenType-teckensnitt Norasi', ['Detta paket tillhandahåller det thailändska teckensnittet Norasi, med kodnamnet ”NF3”, från National Font Project i OpenType-format.', 'Teckensnittet har Times-kompatibla thailändska glyfer med en rik uppsättning latinska glyfer för boksättning. Det skapades ursprungligen för Omega-projektet (en Unicode-baserad TeX-kärna).']], 'fonts-tlwg-purisa-otf': ['Thailändskt OpenType-teckensnitt Purisa', ['Detta paket tillhandahåller det thailändska handskriftsteckensnittet Purisa från TLWG i OpenType-format.', 'Teckensnittet har handskriftsglyfer för thailändska. Det finns också handskriftsglyfer för latinska tecken.']], 'libcommons-compress-java': ['Java-API för arbete med komprimering och arkivformat', ['Apache Commons Compress definierar ett Java-API för arbete med komprimering och arkivformat. Dessa omfattar bzip2, gzip, pack200, xz samt ar, cpio, jar, tar, zip och dump.']], 'libwacom-bin': ['Bibliotek för att fråga efter Wacom-modellers funktioner – binärfiler', ['libwacom är ett bibliotek för att identifiera Wacom-ritplattor och deras modellspecifika funktioner. Det ger enkel åtkomst till information som ”är detta en inbyggd skärmritplatta” och ”vad är storleken på denna modell”.', 'Detta paket innehåller de verktyg som används av biblioteken.']]}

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
    db.execute("INSERT INTO jobs(package,source,candidate,rank,release,item,status,evidence) VALUES(?,?,?,?,?,?,'assistant_compared',?) ON CONFLICT(package,source,candidate) DO UPDATE SET item=excluded.item,evidence=excluded.evidence,status=excluded.status,retry=0 WHERE jobs.status='superseded'",(name,source,new,rank,release,json.dumps(item,ensure_ascii=False),json.dumps(entry,ensure_ascii=False)))
   print(name,'local comparison recorded',flush=True)
 db.close()

if __name__=='__main__':main()
