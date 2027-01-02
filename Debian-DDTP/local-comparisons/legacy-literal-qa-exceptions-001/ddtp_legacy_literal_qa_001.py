#!/usr/bin/env python3
"""Four exact-source literal QA false-positive candidates; no automatic acceptance."""
import json
from pathlib import Path
from ddtp_build_debian_fallback import INDEX
from ddtp_bind_model_pending_review import digest
from ddtp_queue_correct_worker import sha,candidate_sha
from ddtp_structure_gate import structure_issues
from ddtp_correct_fallback_lists_001 import para
ROOT=Path(__file__).resolve().parent
SOURCES=('DDTP-legacy-independent-004.json','DDTP-legacy-independent-005.json','DDTP-legacy-independent-006.json')
NAMES=['lsp-plugins-lv2','python3-fastjsonschema','lximage-qt','rng-tools-debian']
NOTES={
'lsp-plugins-lv2':'Linux Studio Plugins is a proper product name and LSP expansion, not an untranslated common noun. Terminal Tools punctuation was aligned with source; every effect, synth, framework and utility remains.',
'python3-fastjsonschema':'04/06/07 are literal JSON Schema draft identifiers, not dates. All three are required by the English source and unchanged in Swedish.',
'lximage-qt':'qt6-image-formats-plugins is the literal Debian package name and must not be translated; initial synopsis capitalization was corrected. LXQt image viewer scope retained.',
'rng-tools-debian':'FIPS 140-2 and 2002-10-10 are exact standard identifier and date, not numeric ranges to rewrite; the whole source and candidate remain unchanged.',
}
def build():
 source={r['package']:r for f in SOURCES for r in json.loads((ROOT/f).read_text())}
 release=digest(INDEX/'InRelease');out=[]
 for name in NAMES:
  old=source[name];short=old['candidate_short'];long=old['candidate_long']
  if name=='lsp-plugins-lv2':long=long.replace('MIDI-triggers.\n .\n','MIDI-triggers\n .\n')
  if name=='lximage-qt':short='Bildvisare för LXQt'
  if name=='rng-tools-debian':
   short='Demon för maskinvaru-RNG (klassisk version)'
   long=long.replace('slumptalsgenerator i maskinvara\n (HWRNG)','maskinvaru-RNG (HWRNG)')
   first,*rest=long.split('\n .\n')
   long=para(first.replace('\n ',' '))+'\n .\n'+'\n .\n'.join(rest)
  if structure_issues(old['original_long'],long):raise ValueError(name)
  out.append(dict(old,candidate_short=short,candidate_long=long,local_short=short,
                  structured_candidate_long=long,structured_source_sha256=old['source_sha256'],
                  structured_candidate_sha256=sha(short,long),language_checked=True,
                  second_pass_checked=False,advisory_only=True,signed_release_sha256=release,
                  previous_candidate_sha256=candidate_sha(old),
                  provenance='manual exact-source literal warning triage; independent exception review pending'))
 return out
if __name__=='__main__':
 out=ROOT/'DDTP-legacy-literal-qa-001-v3.json'
 rows=build();out.write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
 print(out,len(rows))
