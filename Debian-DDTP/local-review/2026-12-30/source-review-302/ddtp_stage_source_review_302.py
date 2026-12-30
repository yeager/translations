#!/usr/bin/env python3
"""Stage manually aligned GNU GLOBAL list translation."""
import json,textwrap
from pathlib import Path
import ddtp_workbench_semantic_stage as s
from ddtp_queue_correct_worker import candidate_sha
from ddtp_send_parallel import validate
r=next(x for x in json.load(open('DDTP-source-review-300.json')) if x['package']=='global')
paras=[
'GNU GLOBAL är ett system för källkodstaggar som fungerar på samma sätt i olika miljöer. Det stöder för närvarande följande:',
'  o kommandoraden och frågeskalet \'globash\'.\n  o insticksmodulen för vim och stöd för andra vi-kloner.\n  o less\n  o emacs\n  o webbläsare',
'Språk som stöds är C, C++, yacc och Java. Du kan hitta en angiven funktion i källfilerna och enkelt navigera dit. Det är särskilt användbart när du arbetar med stora projekt som innehåller många underkataloger, många \'#ifdef\' och många main()-funktioner, till exempel källkoden till X eller kärnan.',
'Doxygen stöder nu användning av global som källkodsläsare med alternativet USE_HTAGS.'
]
wrap=lambda p:textwrap.fill(p,79,initial_indent=' ',subsequent_indent=' ',break_long_words=False,break_on_hyphens=False)
long='\n .\n'.join([wrap(paras[0]),paras[1],wrap(paras[2]),wrap(paras[3])])
row={k:r[k] for k in ('package','popcon_rank','description_id','description_md5','source_sha256','original_short','original_long')}
row.update(candidate_short='Verktyg för att söka och bläddra i källkod',candidate_long=long,language_checked=True,live_source_checked=True,second_pass_checked=False)
validate(row)

import fcntl,time,re,hashlib
HASH='58e7e0d17d1ba3f873e6c69021b610a1b13d889b554b8e81afc62f64350bea5e'
from ddtp_workbench_semantic_stage import stage,append,ROOT
assert hashlib.sha256((ROOT/'DDTP-source-review-300.json').read_bytes()).hexdigest()==HASH
assert not s.structure_issues(r['original_long'],long) and not s.triage(row)['issues']
assert len(re.findall(r'^   o ',r['original_long'],re.M))==len(re.findall(r'^  o ',long,re.M))==5
entry=dict(package='global',source_sha256=r['source_sha256'],candidate_sha256=candidate_sha(row),
 item=row,status='compared',protocol='local-assistant-source-v1',
 manual_note='Compared source and Swedish list item by item, language list, identifiers and Doxygen option.',
 compared_at=time.time(),timestamp=time.time())
with (ROOT/'.ddtp-workbench-stage.lock').open('a') as lock:
 fcntl.flock(lock,fcntl.LOCK_EX)
 existing=json.loads((ROOT/'DDTP-separate-language-reviews.json').read_text())
 assert not any(x['package']=='global' for x in existing)
 stage([(row,entry)])
 append(entry)
