#!/usr/bin/env python3
"""Compare full exact-memory suggestions in context before staging."""
import json,re,time
from pathlib import Path
from ddtp_reviewed_memory import paragraphs,normalize
from ddtp_queue_correct_worker import sha
from ddtp_send_parallel import validate
from ddtp_structure_gate import structure_issues
from ddtp_surface_language import issues
from ddtp_autonomous_intake import write_json
root=Path(__file__).resolve().parent
coverage=json.loads((root/'DDTP-exact-memory-coverage-023.json').read_text())
matches={(r['package'],r['source_sha256']):r for r in coverage['rows']}
sources={}
for path in root.glob('DDTP-advisory-memory-*.json'):
 if not re.fullmatch(r'DDTP-advisory-memory-[a-f0-9]{16}\.json',path.name):continue
 for r in json.loads(path.read_text()):
  key=(r['package'],r['source_sha256'])
  if key in matches:sources[key]=r
notes={
 'librelp0':'Compared reliable logging, possible duplicate messages, extensibility and the shared library.',
 'libkf6package-dev':'Compared KPackage, non-binary assets, KDE Frameworks 6 and development files.',
 'libkf5itemviews-dev':'Compared ItemModels, grouping, filtering, KDE Frameworks 5 and development files.',
 'libkf5package-dev':'Compared KPackage, non-binary assets, KDE Frameworks 5 and development files.',
 'kirigami2-dev':'Compared platform support, QtQuick, interface guidelines and development files.',
 'libapriltag3t64':'Compared visual fiducial detection, 3D position, orientation, identity and embedded portability.',
}
rows=[]
for key,m in matches.items():
 r=sources[key]; n=key[0]
 assert sha(r['original_short'],r['original_long'])==key[1]
 assert len(paragraphs(r['original_long']))==len(m['paragraphs'])
 short=m['short']['text']; long='\n .\n'.join(p['text'].strip() if p['text'].startswith(' ') else ' '+p['text'] for p in m['paragraphs'])
 if n in ('libkf6package-dev','libkf5package-dev'):short='Utvecklingsfiler för KPackage'
 if n=='libkf5itemviews-dev':long=long.replace('Detta paket innehåller utvecklingsfilerna.','Detta paket innehåller utvecklingsfilerna.')
 row={k:r[k] for k in ('package','popcon_rank','description_md5','description_id','original_short','original_long','source_sha256')}
 row.update(candidate_short=short,candidate_long=long,language_checked=True,second_pass_checked=True,
  live_source_checked=True,review_stage='yeager_local',review_note=notes[n],advisory_only=True,
  memory_provenance=dict(short=m['short']['origin'],paragraphs=[p['origin'] for p in m['paragraphs']]))
 validate(row)
 assert not structure_issues(row['original_long'],long),(n,structure_issues(row['original_long'],long))
 assert not issues(row),(n,issues(row))
 rows.append(row)
write_json(root/'DDTP-ranked-curated-024.json',rows)
print('Source-compared',len(rows))
