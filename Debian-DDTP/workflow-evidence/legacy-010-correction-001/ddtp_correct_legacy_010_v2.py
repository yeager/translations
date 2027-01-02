#!/usr/bin/env python3
"""Correct three exact, independently flagged legacy 010 drafts locally."""
import json
import textwrap
from pathlib import Path
from ddtp_build_debian_fallback import INDEX
from ddtp_bind_model_pending_review import digest
from ddtp_queue_correct_worker import sha, candidate_sha
from ddtp_structure_gate import structure_issues
from ddtp_local_workbench import parts

ROOT=Path(__file__).resolve().parent
SOURCE=ROOT/'DDTP-legacy-independent-010.json'
REVIEW=ROOT/'malin-independent-legacy-010.json'
NOTES={
 'clang-tools-21':'Changed gränssnitt to frontände for the compiler front end; LLVM, languages, standards and scan-build retained.',
 'libx32itm1':'Restored the manual coverage of libitm internals; transactional memory and shared-memory synchronization retained.',
 'libopenjfx-jni':'Changed inbyggda to plattformsspecifika in both synopsis and body for native libraries; JavaFX APIs retained.',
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
  if name=='clang-tools-21':
   assert long.count('ett gränssnitt för')==1
   long=long.replace('ett gränssnitt för','en frontände för',1)
  elif name=='libx32itm1':
   before='Denna handbok beskriver hur libitm används. Det ger'
   assert long.count(before)==1
   long=long.replace(before,'Denna handbok beskriver användningen av libitm och dess interna funktioner. Biblioteket ger',1)
  elif name=='libopenjfx-jni':
   assert short.count('inbyggda bibliotek')==1 and long.count('inbyggda biblioteken')==1
   short=short.replace('inbyggda bibliotek','plattformsspecifika bibliotek',1)
   long=long.replace('inbyggda biblioteken','plattformsspecifika biblioteken',1)
  if name=='libx32itm1':
   before='synkronisera\n åtkomsten från flera trådar'
   assert long.count(before)==1
   long=long.replace(before,'synkronisera flera trådars åtkomst till delat minne',1)
  long='\n .\n'.join(textwrap.fill(p, width=78, initial_indent=' ',subsequent_indent=' ',
                    break_long_words=False,break_on_hyphens=False) for p in parts(long))
  assert not structure_issues(old['original_long'],long)
  out.append(dict(old,candidate_short=short,candidate_long=long,local_short=short,
   structured_candidate_long=long,structured_source_sha256=old['source_sha256'],
   structured_candidate_sha256=sha(short,long),language_checked=True,
   second_pass_checked=False,advisory_only=True,signed_release_sha256=digest(INDEX/'InRelease'),
   previous_candidate_sha256=candidate_sha(old),
   provenance='Exact local correction of independently flagged legacy 010'))
 for name,data in [('DDTP-legacy-010-corrected-001-v2.json',out),
                   ('DDTP-legacy-010-corrected-001-v2-notes.json',NOTES)]:
  with (ROOT/name).open('x') as f:json.dump(data,f,ensure_ascii=False,indent=2);f.write('\n')
 print('Prepared',len(out),'exact corrections')
if __name__=='__main__':main()
