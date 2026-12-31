#!/usr/bin/env python3
"""Select high-priority, signed-source-matched Ubuntu drafts for local review."""
import json,re
from pathlib import Path
from ddtp_build_debian_fallback import INDEX,descriptions,verify_indexes
from ddtp_content_scope import requires_scope_review
from ddtp_queue_correct_worker import sha,candidate_sha
from ddtp_queue_review_corrected import canon
from ddtp_submitted_batch_index import submitted_batch_index
ROOT=Path(__file__).resolve().parent
ALLOW=re.compile(r'^(?:fonts-|libreoffice-|python3-|libkf[56]|libqt[56]|gnome-|kde-|libgtk|libgdk|libpango|libcairo|libxml|libjson|libyaml|libsqlite|libexpat|libicu|libboost|libeigen|libgsl|libblas|liblapack|libjpe?g|libpng|libtiff|libwebp|libopenjp|libpoppler|hedgewars|pcb-rnd)')
RISK=re.compile(r'\b(?:security|audit\w*|sniff\w*|fuzz\w*|proxy|discover\w*|brute\w*|fingerprint\w*|penetration|exploit\w*|password\w*|credential\w*|authentication|intercept\w*|forensic\w*|vulnerab\w*|sequen\w*|biolog\w*|neuro\w*|malware|attack\w*|scan\w*|weapon\w*|crypt\w*|cipher\w*|phish\w*|injection|backdoor|payload|recon\w*|trojan|virus|botnet|keylog\w*|spoof\w*|forg\w*|man-in-the-middle)\b',re.I)
def main():
 verify_indexes()
 sources={}
 for path in (INDEX/'Translation-en.xz',INDEX/'Translation-contrib-en.xz'):
  for md5,_,lines in descriptions(path):
   if lines and lines[0].startswith('Description-en: '):
    sources[md5]=(lines[0].split(': ',1)[1],'\n'.join(lines[1:]))
 work={r['package']:r for r in json.loads((ROOT/'DDTP-review-workbench-ubuntu-current-signed.json').read_text())}
 drafts=json.loads((ROOT/'DDTP-advisory-ubuntu-ubuntu-current-signed-753207d385a3.json').read_text())
 _,submitted=submitted_batch_index(ROOT)
 staged={(r['package'],r.get('source_sha256')) for r in
         json.loads((ROOT/'DDTP-separate-language-reviews.json').read_text())}
 from ddtp_package_flags import blocked_revisions
 blocked=blocked_revisions()
 # Preserve scope holds for the exact source revision across selection runs.
 held=set()
 for path in ROOT.glob('DDTP-ubuntu-comparisons-[0-9][0-9][0-9].json'):
  for entry in json.loads(path.read_text()):
   if entry.get('comparison')=='held':
    held.add((entry['package'],entry.get('source_sha256')))
 previous = {(r['package'],r['source_sha256']) for r in json.loads(
     (ROOT/'DDTP-ubuntu-proposals-036.json').read_text())}
 previous.update((r['package'],r['source_sha256']) for r in json.loads((ROOT/'DDTP-ubuntu-review-selection-037.json').read_text()))
 previous.update((r['package'],r['source_sha256']) for r in json.loads((ROOT/'DDTP-ubuntu-review-selection-039.json').read_text()))
 previous.update((r['package'],r['source_sha256']) for r in json.loads((ROOT/'DDTP-ubuntu-review-selection-040.json').read_text()))
 previous.update((r['package'],r['source_sha256']) for r in json.loads((ROOT/'DDTP-ubuntu-review-selection-041.json').read_text()))
 previous.update((r['package'],r['source_sha256']) for r in json.loads((ROOT/'DDTP-ubuntu-review-selection-042.json').read_text()))
 previous.update((r['package'],r['source_sha256']) for r in json.loads((ROOT/'DDTP-ubuntu-review-selection-043.json').read_text()))
 selected=[]
 for r in sorted(drafts,key=lambda r:(work.get(r['package'],{}).get('popcon_rank') or 2**31,r['package'])):
  name=r['package']; w=work.get(name)
  text=' '.join(r[k] for k in ('package','original_short','original_long'))
  if re.match(r'^python3-lib',name):continue
  if name=='python3-location':continue
  if re.match(r'^python3-(?:lib(?:creg|esedb|evt|evtx|fwsi|lnk|msiecf|olecf|regf)|lib(?:fsext|fvde|fwnt|luksde)|pyvisa-py)',name):continue
  if (name,r['source_sha256']) in held or (name,r['source_sha256']) in previous:continue
  if (name,r['source_sha256']) in staged or (name,r['source_sha256'],candidate_sha(r)) in blocked:continue
  if not w or name in submitted or not ALLOW.search(name) or RISK.search(text) or requires_scope_review(r['original_short'],r['original_long']):continue
  if sha(r['original_short'],r['original_long'])!=r['source_sha256'] or w['source_sha256']!=r['source_sha256']:continue
  pair=sources.get(w['description_md5'])
  if not pair or canon(pair[0])!=canon(r['original_short']) or canon(pair[1])!=canon(r['original_long']):continue
  if not w.get('ubuntu_sources') or w.get('ubuntu_upstream_reviewed'):continue
  selected.append(dict(r,popcon_rank=w['popcon_rank'],description_md5=w['description_md5'],
      ubuntu_sources=w['ubuntu_sources'],ubuntu_upstream_reviewed=False,
      candidate_sha256=candidate_sha(r),signed_source_checked=True,live_source_checked=False))
  if len(selected)==20:break
 out=ROOT/'DDTP-ubuntu-review-selection-044.json'
 out.write_text(json.dumps(selected,ensure_ascii=False,indent=2)+'\n')
 print('Selected',len(selected),'signed-source matches for advisory review')
if __name__=='__main__':main()
