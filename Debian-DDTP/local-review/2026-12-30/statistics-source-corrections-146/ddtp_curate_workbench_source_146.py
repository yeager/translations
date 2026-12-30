#!/usr/bin/env python3
"""Correct three statistical R package descriptions against their English sources."""
import fcntl
import json
import textwrap
import time
from pathlib import Path
from ddtp_workbench_semantic_stage import ROOT, EVIDENCE, stage
from ddtp_package_flags import flag
from ddtp_queue_correct_worker import candidate_sha, sha
from ddtp_send_parallel import validate
from ddtp_structure_gate import structure_issues
from ddtp_surface_language import issues

TEXT = {
 'r-cran-gparotation': (
  'Faktorrotation med gradientprojektion',
  ['Gradientprojektionsalgoritmer för ortogonal och sned rotation av faktorviktsmatriser i faktoranalys. Paketet omfattar en rad rotationskriterier, däribland quartimax, quartimin, oblimin, geomin, simplimax, Crawford-Ferguson-familjen och målrotation. Det stöder flera slumpmässiga startpunkter. Se Bernaards och Jennrich (2005) för närmare information <doi:10.1177/0013164404272507>.'],
  'Compared rotation methods, factor loading matrices, random starts and DOI.'),
 'r-cran-posterior': (
  'Verktyg för posteriorfördelningar',
  ['Tillhandahåller verktyg för användare och utvecklare av programvara för bayesiansk modellering, med fokus på att bearbeta, sammanfatta och diagnostisera utdata från bayesianska modeller. Paketets främsta mål är att: a) effektivt konvertera dragningar (stickprov) från posterior- eller priorfördelningar mellan flera användbara format. b) Tillhandahålla enhetliga metoder för vanliga operationer på dragningar, till exempel urval, sammanfogning och ändring av dragningar. c) Ge olika sammanfattningar av dragningar i praktiska format. d) Tillhandahålla lätta implementationer av moderna diagnostiska metoder för posteriorinferens. Referenser: Vehtari m.fl. (2021) <doi:10.1214/20-BA1221>.'],
  'Compared Bayesian terminology, all four goals, operations on draws and DOI.'),
 'r-cran-rms': (
  'Strategier för regressionsmodellering i GNU R av Frank Harrell',
  ['Regressionsmodellering, testning, skattning, validering, grafik, prediktion och typsättning genom att utökade attribut för modelldesign lagras i den anpassade modellen. rms är en samling med 229 funktioner som underlättar och effektiviserar modellering. Det innehåller också funktioner för binära och ordinala logistiska regressionsmodeller och Buckley-James multipla regressionsmodell för högercensurerade svar, samt implementerar penaliserad maximum likelihood-skattning för logistiska och vanliga linjära modeller. rms fungerar med nästan alla regressionsmodeller men utformades särskilt för binär eller ordinal logistisk regression, Cox-regression, modeller för accelererad händelsetid, vanliga linjära modeller, Buckley-James-modellen, generaliserade minsta kvadratmetoden för seriellt eller rumsligt korrelerade observationer, generaliserade linjära modeller och kvantilregression.',
   'Se Frank Harrell (2001), Regression Modeling Strategies, Springer Series in Statistics, samt http://biostat.mc.vanderbilt.edu/Rrms.'],
  'Compared model families, estimation methods, censoring, model attributes and reference.')
}

def main():
 with (ROOT/'.ddtp-workbench-stage.lock').open('a') as lock:
  fcntl.flock(lock, fcntl.LOCK_EX)
  original = {r['package']: r for r in json.loads((ROOT/'DDTP-archive-yeager-reviewed-567.json').read_text())}
  staged = {r['package'] for r in json.loads(EVIDENCE.read_text())}
  selected = []
  for name,(short,paras,note) in TEXT.items():
   old = original[name]
   assert sha(old['original_short'],old['original_long']) == old['source_sha256']
   long = '\n .\n'.join(textwrap.fill(p,79,initial_indent=' ',subsequent_indent=' ',
              break_long_words=False,break_on_hyphens=False) for p in paras)
   row = dict(old,candidate_short=short,candidate_long=long)
   validate(row)
   assert not structure_issues(row['original_long'],long), name
   assert not issues(row), name
   assert candidate_sha(row) != candidate_sha(old)
   selected.append((row,dict(manual_note=note,compared_at=time.time())))
  for name in TEXT:
   old=original[name]
   flag(name,'manual_hold','Superseded statistical terminology and grammar',
        old['source_sha256'],candidate_sha(old))
  (ROOT/'DDTP-statistics-correction-proposals-146.json').write_text(
      json.dumps([r for r,_ in selected],ensure_ascii=False,indent=2)+'\n')
  # Stage only if none of these old revisions has already been submitted.
  from ddtp_current_submitted_revisions import current_submitted_index
  receipts,_ = current_submitted_index(ROOT)
  assert not any(name in receipts for name in TEXT), 'Owner correction required'
  stage(selected)
if __name__ == '__main__': main()
