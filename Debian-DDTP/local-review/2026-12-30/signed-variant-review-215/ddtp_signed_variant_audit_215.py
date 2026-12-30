#!/usr/bin/env python3
"""Assess newly observed signed variants against verified live Swedish revisions."""
import hashlib
import json
import time
from pathlib import Path
from ddtp_signed_published_sources import signed_pairs
from ddtp_current_submitted_revisions import current_submitted_index
from ddtp_queue_correct_worker import candidate_sha, sha
from ddtp_queue_review_corrected import canon
from ddtp_autonomous_intake import write_json

ROOT=Path(__file__).resolve().parent
NOTES={
 'libp11-kit-dev':('equivalent','Both versions preserve module loading, discovery, coordination and development headers.'),
 'libpulse-dev':('equivalent','Both versions preserve PulseAudio, ESD, supported systems and development headers and libraries.'),
 'libpsl-dev':('equivalent','Both versions preserve Public Suffix List, privacy examples, URL and development documentation.'),
 'libssh2-1-dev':('equivalent','Both versions preserve SSH2, session types, forwarding, authentication and development files.'),
 'libxfixes-dev':('correction','Signed text says developers have little use for the package. Source says non-developers; live text restores the negation.'),
 'libxi-dev':('correction','Signed text reverses non-developers to developers and omits removal during hotplugging. Live text restores both.'),
 'libwayland-dev':('correction','Signed text says developers have little use for the package. Source says non-developers; live text restores the negation.'),
}

def main():
 signed=json.loads((ROOT/'DDTP-signed-exact-publication.json').read_text())
 audit=json.loads((ROOT/'DDTP-assistant-chain-audit.json').read_text())
 verified={tuple(k) for k in audit['verified_keys']}
 pairs=signed_pairs()
 _,current=current_submitted_index(ROOT)
 rows=[]
 qa=[]
 for entry in signed['rows']:
  name=entry['package']
  key=tuple(entry.get(k) for k in ('package','source_sha256','candidate_sha256'))
  if name not in NOTES or entry['status']!='signed_other_translation' or key not in verified:
   continue
  live=current.get(name)
  if not live or sha(live['original_short'],live['original_long'])!=key[1] or candidate_sha(live)!=key[2]:
   continue
  for md5 in entry['description_md5']:
   old=pairs.get(md5)
   if not old or canon(old['original_short'])!=canon(live['original_short']) or canon(old['original_long'])!=canon(live['original_long']):
    continue
   kind,note=NOTES[name]
   rows.append(dict(package=name,description_md5=md5,source_sha256=key[1],
    signed_candidate_sha256=candidate_sha(old),live_candidate_sha256=key[2],
    assessment=kind,note=note,signed_short=old['candidate_short'],signed_long=old['candidate_long'],
    live_short=live['candidate_short'],live_long=live['candidate_long']))
   if kind=='correction':qa.append(dict(live,advisory_only=True))
   break
 missing=set(NOTES)-{r['package'] for r in rows}
 if missing:raise ValueError(f'Exact source or review evidence missing for {sorted(missing)}')
 write_json(ROOT/'DDTP-signed-variant-audit-215.json',dict(
  release_sha256=signed['release_sha256'],checked_at=time.time(),
  scope='Signed alternatives compared with exact ordered live-public revisions',
  action='No new write. Live corrections await signed release.',rows=rows))
 write_json(ROOT/'DDTP-signed-variant-live-qa-215.json',qa)
 print('Compared',len(rows),'variants and identified',len(qa),'live corrections')

if __name__=='__main__':main()
