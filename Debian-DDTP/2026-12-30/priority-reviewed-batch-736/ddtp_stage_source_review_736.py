#!/usr/bin/env python3
"""Replace flagged batch 528 drafts after comparison with the English source."""
import fcntl, hashlib, json, os, shutil, subprocess, sys, tempfile, textwrap
from pathlib import Path
from ddtp_autonomous_intake import write_json
from ddtp_queue_correct_worker import candidate_sha
from ddtp_send_parallel import validate
from ddtp_structure_gate import structure_issues
from ddtp_surface_language import issues
from ddtp_package_flags import blocked_revisions

ROOT=Path(__file__).resolve().parent
TEXT={'python3-pyproject-hooks': ('Omslag för att anropa byggbakändars krokar enligt pyproject.toml', ' Detta är ett lågnivåbibliotek för att anropa byggbakändar i projekt som\n använder pyproject.toml. Det tillhandahåller grundfunktionerna för att\n skriva verktyg som skapar distributionsfiler från Python-projekt.\n .\n För ett verktyg som bygger Python-paket bör du i stället använda\n https://github.com/pypa/build. Detta bibliotek används under huven av pip,\n build och andra bygggränssnitt för att anropa byggbakändarnas krokar.\n .\n Mer information finns i dokumentationen\n <https://pyproject-hooks.readthedocs.io/>.\n .\n Observera att projektet pep517 har ersatts av detta projekt på låg nivå\n och projektet build på hög nivå.', 'Compared build hooks, backends and frontend roles.'), 'python3-keyrings.alt': ('Alternativa bakändar för python3-keyring', ' Python-biblioteket keyring ger ett enkelt sätt att använda systemets\n nyckelringstjänst från Python. Det kan användas i alla program som behöver\n lagra lösenord säkert.\n .\n Modulen keyrings.alt innehåller alternativa bakändar för python-keyring,\n framför allt filbakänden som inte behöver några externa tjänster.\n .\n Nyckelringarna i detta paket kan medföra säkerhetsrisker eller andra\n konsekvenser. Bakändarna flyttades ut från huvudprojektet keyring för\n att vara tillgängliga för dem som vill använda dem, men de rekommenderas\n inte för allmän produktionsanvändning. Inkludera modulen och använd dess\n bakändar på egen risk.\n .\n Detta paket innehåller Python 3-versionen av keyrings.alt.', 'Compared backend roles and retained the security warning and module names.')}

def main():
 batch=ROOT/'DDTP-archive-yeager-reviewed-736.json'
 with (ROOT/'.ddtp-archive-yeager-submit.lock').open('a') as lock:
  fcntl.flock(lock,fcntl.LOCK_EX)
  assert not batch.exists()
  old={r['package']:r for b in (348,350) for r in json.loads((ROOT/f'DDTP-archive-yeager-reviewed-{b}.json').read_text())}
  journal=[json.loads(l) for l in (ROOT/'DDTP-archive-yeager-submissions.jsonl').read_text().splitlines()]
  blocked=blocked_revisions()
  rows=[]
  for n,(short,long,note) in TEXT.items():
   r=old[n]; digest=candidate_sha(r)
   assert (n,r['source_sha256'],digest) in blocked
   assert not any(j['package']==n and j.get('candidate_sha256')==digest and j['status'] in ('attempt_started','saved_verified') for j in journal)
   row=dict(r,candidate_short=short,candidate_long=long,review_stage='yeager_local',
       review_note=note,language_checked=True,second_pass_checked=False,advisory_only=True)
   validate(row)
   assert not structure_issues(row['original_long'],row['candidate_long'])
   assert not issues(row)
   rows.append(row)
  with tempfile.TemporaryDirectory() as tmp:
   stage=Path(tmp)/batch.name
   write_json(stage,rows)
   subprocess.run([sys.executable,str(ROOT/'ddtp_alla_granskningar.py'),str(stage)],check=True,cwd=ROOT)
   qa=json.loads(stage.with_name(stage.stem+'-alla-granskningar.json').read_text())
   assert qa['batch_sha256']==hashlib.sha256(stage.read_bytes()).hexdigest()
   assert qa['all_five_reports_current']==len(rows) and not qa['lint_errors']
   with (ROOT/'.ddtp-independent-evidence.lock').open('a') as elock:
    fcntl.flock(elock,fcntl.LOCK_EX)
    ep=ROOT/'DDTP-separate-language-reviews.json'
    ev=json.loads(ep.read_text())
    for r in rows:
     prev=next(e for e in ev if e['package']==r['package'])
     assert prev['candidate_sha256']==candidate_sha(old[r['package']])
     with (ROOT/'DDTP-language-review-replacements.jsonl').open('a') as history:
      history.write(json.dumps(prev,ensure_ascii=False)+'\n')
     prev.update(batch=batch.name,candidate_sha256=candidate_sha(r),
       review_method='local_assistant_source_comparison',review_note=r['review_note'])
    write_json(ep,ev)
    for p in [x for x in Path(tmp).iterdir() if x!=stage]+[stage]:
     fd,temp=tempfile.mkstemp(dir=ROOT,prefix='.'+p.name+'.')
     os.close(fd);shutil.copyfile(p,temp);os.replace(temp,ROOT/p.name)
 print('Staged',len(rows),'corrected translations')
if __name__=='__main__':main()
