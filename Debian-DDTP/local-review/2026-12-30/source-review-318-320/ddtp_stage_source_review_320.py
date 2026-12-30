#!/usr/bin/env python3
"""Stage manually aligned MAME tool list."""
import json,re,textwrap
import ddtp_workbench_semantic_stage as s
from ddtp_queue_correct_worker import candidate_sha
from ddtp_send_parallel import validate
r=next(x for x in json.load(open('DDTP-source-review-318.json')) if x['package']=='mame-tools')
tools={
'castool':'allmänt verktyg för hantering av kassetter för MAME',
'chdman':'hanterare för MAME-formatet Compressed Hunks of Data (CHD)',
'floptool':'allmänt verktyg för hantering av diskettavbildningar för MESS',
'imgtool':'allmänt verktyg för hantering av avbildningar för MAME',
'jedutil':'konverterare till och från binära filer och JEDEC-filer',
'ldresample':'synkronisering och omsampling av laserdiscljud',
'ldverify':'verifierare för Laserdisc AVI/CHD',
'romcmp':'verktyg för jämförelse av ROM',
}
source_names=re.findall(r'(?m)^  (\w+) -- ',r['original_long'])
assert source_names==list(tools)
wrap=lambda p:textwrap.fill(p,79,initial_indent=' ',subsequent_indent=' ',break_long_words=False,break_on_hyphens=False)
long=wrap('MAME är en maskinvaruemulator som troget återger beteendet hos många arkadmaskiner (det är ingen simulering).')+'\n .\n'+wrap('Detta paket tillhandahåller verktyg som ska användas med MAME. Det innehåller för närvarande:')+'\n'+'\n'.join('  '+k+' -- '+v for k,v in tools.items())
row={k:r[k] for k in ('package','popcon_rank','description_id','description_md5','source_sha256','original_short','original_long')}
row.update(candidate_short='Verktyg för MAME',candidate_long=long,language_checked=True,live_source_checked=True,second_pass_checked=False)
validate(row)

import fcntl,time,hashlib
HASH='7397e33cc32b312f15ca52b024c9e4f147588c4138225a7c68787159735dc914'
from ddtp_workbench_semantic_stage import ROOT,stage,append
from ddtp_surface_language import issues
assert hashlib.sha256((ROOT/'DDTP-source-review-318.json').read_bytes()).hexdigest()==HASH
assert not s.structure_issues(r['original_long'],long) and not s.triage(row)['issues']
assert not issues(row)
entry=dict(package='mame-tools',source_sha256=r['source_sha256'],candidate_sha256=candidate_sha(row),
 item=row,status='compared',protocol='local-assistant-source-v1',
 manual_note='Compared all eight tool names and descriptions in source order.',
 compared_at=time.time(),timestamp=time.time())
with (ROOT/'.ddtp-workbench-stage.lock').open('a') as lock:
 fcntl.flock(lock,fcntl.LOCK_EX)
 existing=json.loads((ROOT/'DDTP-separate-language-reviews.json').read_text())
 assert not any(x['package']=='mame-tools' for x in existing)
 stage([(row,entry)])
 append(entry)
