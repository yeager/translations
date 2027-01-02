#!/usr/bin/env python3
"""Correct eight exact legacy 006 holds; retain literal FIPS and huge CTAN holds."""
import json
from pathlib import Path
from ddtp_build_debian_fallback import INDEX
from ddtp_bind_model_pending_review import digest
from ddtp_queue_correct_worker import sha,candidate_sha
from ddtp_structure_gate import structure_issues
from ddtp_correct_fallback_lists_001 import para
ROOT=Path(__file__).resolve().parent
SOURCE=ROOT/'DDTP-legacy-independent-006.json'
NAMES=['gddrescue','slurm-wlm-basic-plugins','ydotool','recordmydesktop','tightvncserver','python3-fsspec','r-cran-rcppeigen','r-cran-e1071']
NOTES={
'gddrescue':'GNU product name retained with initial uppercase Swedish noun; automatic backup merging keeps source colon and all recovery/logfile behavior.',
'slurm-wlm-basic-plugins':'Terminal punctuation aligned with source; Slurm resource manager features and basic plugins retained.',
'ydotool':'Linux command-line synopsis corrected; ydotoold communication explicitly uses a socket, while xdotool X events and uinput remain distinct.',
'recordmydesktop':'Terminal punctuation aligned with source; Theora/Vorbis in Ogg and changed-screen-region processing retained.',
'tightvncserver':'Source Note colon retained; bandwidth, jpeg/zlib, encoding version and viewer/network constraints unchanged.',
'python3-fsspec':'Synopsis now has one Python mention with explicit Python 3; filesystem interface contract and backend independence retained.',
'r-cran-rcppeigen':'Source colon before matrix/vector scope restored; C++ Eigen headers, linear algebra and RcppEigen package role retained.',
'r-cran-e1071':'Source ellipsis retained after the non-exhaustive function list; e1017 upstream typo and all named statistics functions preserved.',
}
def build():
 source={r['package']:r for r in json.loads(SOURCE.read_text())}
 release=digest(INDEX/'InRelease')
 out=[]
 for name in NAMES:
  old=source[name]
  short=old['candidate_short'];long=old['candidate_long']
  if name=='gddrescue':
   long=long.replace('gddrescue kopierar data','Verktyget gddrescue kopierar data',1)
   long=long.replace('Automatisk sammanslagning av säkerhetskopior. Om','Automatisk sammanslagning av säkerhetskopior: Om')
  elif name in ('slurm-wlm-basic-plugins','recordmydesktop'):long=long.rstrip('.')
  elif name=='r-cran-e1071':long=long.replace('naiv Bayes-klassificering med mera.','naiv Bayes-klassificering …')
  elif name=='ydotool':
   short='Kommandoradsverktyg för automatisering i Linux – klient'
   long=long.replace('Allmänt automatiseringsverktyg för Linux kommandorad',
                     'Allmänt automatiseringsverktyg för Linux via kommandoraden')
   long=long.replace('ett uttag','en socket')
  elif name=='tightvncserver':long=long.replace('Observera att servern','Observera: servern')
  elif name=='python3-fsspec':short='Filsystemsspecifikation för Python 3'
  elif name=='r-cran-rcppeigen':long=long.replace('linjär algebra med matriser','linjär algebra: matriser')
  if name in ('gddrescue','ydotool','tightvncserver','r-cran-rcppeigen'):
   long='\n .\n'.join(para(p.replace('\n ',' ')) for p in long.split('\n .\n'))
  issues=structure_issues(old['original_long'],long)
  if issues:raise ValueError((name,issues))
  out.append(dict(old,candidate_short=short,candidate_long=long,local_short=short,
                  structured_candidate_long=long,structured_source_sha256=old['source_sha256'],
                  structured_candidate_sha256=sha(short,long),language_checked=True,
                  second_pass_checked=False,advisory_only=True,signed_release_sha256=release,
                  previous_candidate_sha256=candidate_sha(old),
                  provenance='manual exact-source correction of legacy 006 hold'))
 return out
if __name__=='__main__':
 out=ROOT/'DDTP-legacy-006-corrected-001-v2.json'
 rows=build();out.write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
 print(out,len(rows))
