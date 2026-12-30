#!/usr/bin/env python3
"""Replace flagged batch 287 drafts after comparison with the English source."""
import fcntl, hashlib, json, os, shutil, subprocess, sys, tempfile, textwrap
from pathlib import Path
from ddtp_autonomous_intake import write_json
from ddtp_queue_correct_worker import candidate_sha
from ddtp_send_parallel import validate
from ddtp_structure_gate import structure_issues
from ddtp_surface_language import issues
from ddtp_package_flags import blocked_revisions

ROOT=Path(__file__).resolve().parent
TEXT={
 'libuim8': ('Universell inmatningsmetod – uim-biblioteket', ''' Uim är ett bibliotek med moduler för inmatningsmetoder. Det stöder
 flera skriftsystem och kan fungera som gränssnitt för bland annat Anthy,
 Canna och SKK för japanska, Pinyin för kinesiska, Byeoru för koreanska
 och M17n för många andra språk. De flesta funktionerna är implementerade
 i Scheme, vilket gör biblioteket enkelt och flexibelt.
 .
 Detta paket innehåller de delade biblioteken för uim.''',
 'Compared input methods and their languages, preserving the original list.'),
 'alsa-firmware-loaders': ('ALSA-inläsare för viss maskinvaras programvara', ''' En samling program för inläsning av programvara till viss maskinvara
 .
  cspctl        Styrprogram för Sound Blaster 16 ASP/CSP
  hdsploader    Inläsare av fast programvara för RME Hammerfall DSP-kort
  mixartloader  Inläsare av fast programvara för Digigrams miXart-drivrutiner
  pcxhrloader   Inläsare för Digigrams pcxhr-kompatibla ljudkort
  sscape_ctl    Styrverktyg och inläsare av fast programvara för SoundScape
  usx2yloader    Inläsare av fast programvara för Tascam USX2Y USB-ljudkort
  vxloader      Inläsare av fast programvara för Digigram VX-ljudkort''',
 'Compared all seven loader names and hardware targets.'),
 'python3-beniget': ('Samling Python-analysverktyg för kompileringstid', ''' En samling verktyg för att analysera Pythons abstrakta syntaxträd vid
 kompileringstid. De kan användas som byggstenar för statiska analysverktyg
 eller kompilatorer.
  * Ancestors: mappar en nod till en lista över dess överordnade noder
  * DefUseChains: mappar en nod till en lista över dess definitionsställen
  * UseDefChains: mappar en nod till en lista över dess möjliga definitioner
 .
 Detta paket innehåller Python 3-versionen av biblioteket.''',
 'Compared the direction of each AST mapping and retained class names.'),
 'python3-all-dev': ('Paket som beror på alla utvecklingspaket för Python 3 som stöds', ''' Paketet beror för närvarande på python3.14-dev och python 3.15-dev.
 .
 Detta är ett beroendepaket som används som byggberoende för andra paket
 för att undvika hårdkodade beroenden till specifika utvecklingspaket
 för Python 3.''',
 'Preserved versions as written in the source, including its spacing.'),
}

def main():
 batch=ROOT/'DDTP-archive-yeager-reviewed-732.json'
 with (ROOT/'.ddtp-archive-yeager-submit.lock').open('a') as lock:
  fcntl.flock(lock,fcntl.LOCK_EX)
  assert not batch.exists()
  old={r['package']:r for r in json.loads((ROOT/'DDTP-archive-yeager-reviewed-287.json').read_text())}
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
