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
EXPECTED_SOURCE = {'librelp0': 'dfef51aa647b9e15ac279ecee9d1eb06f2de01785a5f7733870cb680913311c9', 'lximage-qt': '117b5b55f396f3d80cd211a46398b3e20124e9592fe62e0fcc0b2b50f00fab25', 'python3-powerline': 'f42e6903e8d11f6158ebb8e1d557d8168166955c11f89e8196f8f03ad1a1576b', 'libxxhash-dev': '1c86bdc81cd442d04779e2e57c7fedab03d82bd62440e6181723352676b8cffd', 'ruby-minitest': '476bbb6be8ddd7823365b8cbd402e4c322661e10c31ed87a894c0bc5e577c218', 'dolphin-emu': '98db36e80b66bb3ed808db1cfba72b45a26daedbc5a6c7d94492713c23e8e6bd', 'linux-perf': 'e0fa410b907435ea0925804e1002b50fe3521f9e72b9c139e5be14dd4a55122b'}  # gitleaks:allow - public source SHA256
TEXT = {'librelp0': ['bibliotek för Reliable Event Logging Protocol (RELP)', ['RELP tillhandahåller tillförlitlig händelseloggning över nätverket.', 'RELP och därmed librelp ser till att inga meddelanden går förlorade, inte ens när anslutningar bryts och en motpart blir otillgänglig. I den nuvarande versionen av RELP finns ett litet tidsfönster då meddelanden kan dupliceras efter att en session brutits på grund av nätverksproblem. I sådana fall kan några meddelanden förekomma dubbelt, ett problem som även finns med vanlig syslog över TCP. Framtida versioner av RELP kommer att åtgärda denna brist.', 'Observera att RELP är ett allmänt och utbyggbart loggningsprotokoll. Även om det utformades för att lösa det akuta behovet av kommunikation mellan rsyslog-instanser stöder RELP många fler tillämpningar. Utbyggbara kommandonamn ger goda möjligheter att utvidga protokollet utan att påverka befintliga program.', 'Detta paket innehåller det delade biblioteket.']], 'lximage-qt': ['bildvisare för LXQt', ['En enkel bildvisare för LXQt. Ytterligare filformat kan behandlas om qt6-image-formats-plugins installeras.', 'Detta paket innehåller programfilerna.']], 'python3-powerline': ['verktyg för kommandoprompt och statusrad (Python 3.x-modul)', ['Powerline är en insticksmodul för statusraden i vim och tillhandahåller statusrader och prompter för flera andra program, däribland zsh, bash, tmux, IPython, Awesome och Qtile.', 'Detta paket innehåller Powerline-modulen för Python 3.x.']], 'libxxhash-dev': ['headerfiler och statiskt bibliotek för libxxhash', ['xxHash är en extremt snabb hash-algoritm som når hastigheter i nivå med RAM-minnet. Den klarar testsviten SMHasher, som utvärderar hashfunktioners kollisioner, spridning och slumpmässighet. Koden är mycket portabel och hashvärdena är identiska på alla plattformar med såväl liten som stor byteordning.', 'Detta paket innehåller det statiska biblioteket och headerfilerna för xxHash.']], 'ruby-minitest': ['testverktyg för Ruby med stöd för TDD, BDD, mockobjekt och prestandamätning', ['minitest tillhandahåller en komplett uppsättning testverktyg med stöd för TDD, BDD, mockobjekt och prestandamätning.', 'minitest/unit är ett litet och otroligt snabbt ramverk för enhetstestning. Det tillhandahåller en rik uppsättning assertioner för att göra testerna rena och läsbara.', 'minitest/spec är en funktionellt komplett specifikationsmotor. Den bygger vidare på minitest/unit och kopplar sömlöst testernas assertioner till specifikationernas förväntningar.', 'minitest/benchmark är ett utmärkt sätt att kontrollera algoritmernas prestanda på ett upprepningsbart sätt. Nu kan du kontrollera att din oerfarna kollega inte ersätter din linjära algoritm med en exponentiell!', 'minitest/mock av Steven Baker är ett elegant litet ramverk för mockobjekt.', 'minitest/pride visar stolthet över testningen och färglägger testutdata.', 'minitest/unit är avsett att ha en ren implementation för språkimplementatörer som behöver en minimal uppsättning metoder för att få igång en fungerande testsvit. Exempelvis används ingen magi för att upptäcka testfall.']], 'dolphin-emu': ['emulator för GameCube och Wii', ['Dolphin är en emulator för två av Nintendos nyare spelkonsoler, GameCube och Wii. Den låter PC-spelare spela spel för dessa konsoler i full HD (1080p) med flera förbättringar, däribland kompatibilitet med alla PC-handkontroller, turbofart, nätverksspel för flera spelare och mycket mer.']], 'linux-perf': ['verktyg för prestandaanalys i Linux', ['Detta paket innehåller verktygen ”perf” för prestandaanalys i Linux.']]}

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
