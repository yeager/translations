#!/usr/bin/env python3
"""Correct four exact, independently flagged legacy 011 drafts locally."""
import json
import textwrap
from pathlib import Path
from ddtp_build_debian_fallback import INDEX
from ddtp_bind_model_pending_review import digest
from ddtp_queue_correct_worker import sha, candidate_sha
from ddtp_structure_gate import structure_issues
from ddtp_local_workbench import parts

ROOT=Path(__file__).resolve().parent
SOURCE=ROOT/'DDTP-legacy-independent-011.json'
REVIEW=ROOT/'malin-independent-legacy-011.json'
NOTES={
 'ghc-doc':'Changed standardiserade to vedertagna to convey a de facto standard rather than formal standardization.',
 'valac':'Changed Det to Den to agree with kompilatorn; Vala self-hosting and binding tools retained.',
 'bzip3':'Restored better, faster, stronger and spiritual-successor qualification in the synopsis.',
 'libqt6labssynchronizer6':'Restored the exact Qt Labs Synchronizer module name in the body.',
}
def main():
 review=json.loads(REVIEW.read_text())
 assert review['batch_sha256']==digest(SOURCE)
 findings={r['package']:r for r in review['rows']}
 source={r['package']:r for r in json.loads(SOURCE.read_text())}
 out=[]
 for name in NOTES:
  old=source[name];finding=findings[name]
  assert finding['verdict']=='incorrect' and finding['source_sha256']==old['source_sha256']
  assert finding['candidate_sha256']==candidate_sha(old)
  assert sha(old['original_short'],old['original_long'])==old['source_sha256']
  short=old['candidate_short'];long=old['candidate_long']
  if name=='ghc-doc':
   assert long.count('”standardiserade”')==1
   long=long.replace('”standardiserade”','vedertagna',1)
  elif name=='valac':
   assert long.count('Det använder GObjects')==1
   long=long.replace('Det använder GObjects','Den använder GObjects',1)
  elif name=='bzip3':
   assert short=='Efterföljare till bzip2 – verktyg'
   short='Bättre, snabbare och starkare efterföljare i samma anda som bzip2 – verktyg'
  elif name=='libqt6labssynchronizer6':
   assert long.count('Qt Labs Synkronizer')==1
   long=long.replace('Qt Labs Synkronizer','Qt Labs Synchronizer',1)
  long='\n .\n'.join(textwrap.fill(p,width=78,initial_indent=' ',subsequent_indent=' ',
                    break_long_words=False,break_on_hyphens=False) for p in parts(long))
  assert not structure_issues(old['original_long'],long)
  out.append(dict(old,candidate_short=short,candidate_long=long,local_short=short,
   structured_candidate_long=long,structured_source_sha256=old['source_sha256'],
   structured_candidate_sha256=sha(short,long),language_checked=True,
   second_pass_checked=False,advisory_only=True,signed_release_sha256=digest(INDEX/'InRelease'),
   previous_candidate_sha256=candidate_sha(old),
   provenance='Exact local correction of independently flagged legacy 011'))
 for name,data in [('DDTP-legacy-011-corrected-001-v2.json',out),
                   ('DDTP-legacy-011-corrected-001-v2-notes.json',NOTES)]:
  with (ROOT/name).open('x') as f:json.dump(data,f,ensure_ascii=False,indent=2);f.write('\n')
 print('Prepared',len(out),'exact corrections')
if __name__=='__main__':main()
