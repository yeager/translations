#!/usr/bin/env python3
import json
from pathlib import Path
from ddtp_autonomous_intake import write_json
from ddtp_queue_correct_worker import sha
from ddtp_send_parallel import validate
from ddtp_structure_gate import structure_issues
from ddtp_surface_language import issues
root=Path(__file__).resolve().parent
tail={
 'libecore-evas1':'Detta paket innehåller Ecores omslagsfunktioner för Evas.',
 'libecore-input1':'Detta paket innehåller Ecores modul för inmatningsenheter.',
 'libecore-ipc1':'Detta paket innehåller Ecores funktioner för kommunikation mellan processer.',
 'libecore-x1':'Detta paket innehåller Ecores omslags- och hjälpfunktioner för användning av X Window System.',
}
shorts={
 'libecore-evas1':'Ecores omslagsfunktioner för Evas',
 'libecore-input1':'Ecore-funktioner för inmatningsenheter',
 'libecore-ipc1':'Ecore-funktioner för kommunikation mellan processer',
 'libecore-x1':'Ecore-funktioner för bildskärmar i X Window System',
}
rows=[]
for p in json.loads((root/'DDTP-ecore-preflight-005.json').read_text()):
 assert p['owner']=='yeager' and p['source_matches'] and p['previous_matches']
 n=p['package']
 long=('Ecore är ett bibliotek med hjälpfunktioner. Det tillhandahåller abstraktioner\n'
 'för hantering av tidtagare, markeringar, Xdnd, händelseloopar och mycket mer.\n'
 'En stor del av Ecores funktionalitet implementeras i externa moduler.\n .\n'
 'Detta är en del av Enlightenment Foundation Libraries (EFL).\n .\n'+tail[n])
 r=dict(package=n,original_short=p['source_short'],original_long=p['source_long'],
 source_sha256=p['source_sha256'],candidate_short=shorts[n],candidate_long=long,
 translation_sha256=sha(p['live_short'],p['live_long']),language_checked=True,
 review_stage='yeager_local',review_note='Compared Ecore abstractions, timers, selections, Xdnd, event loops and package-specific functions against the source.',advisory_only=True)
 import textwrap
 r['candidate_long']=long='\n .\n'.join(textwrap.fill(part,width=76) for part in long.split('\n .\n'))
 r['candidate_long']=long='\n'.join(' .' if line.strip()=='.' else ' '+line.strip() for line in long.splitlines())
 assert r['original_long'].count('\n .\n')==long.count('\n .\n')
 validate(r)
 assert not structure_issues(r['original_long'],long)
 assert not issues(r),issues(r)
 rows.append(r)
write_json(root/'DDTP-ecore-owner-correction-007.json',rows)
print('Prepared',len(rows))
