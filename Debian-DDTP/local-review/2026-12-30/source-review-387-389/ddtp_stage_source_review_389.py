#!/usr/bin/env python3
"""Stage a source-compared description with its literal command example intact."""
import fcntl,hashlib,json,time
from pathlib import Path
import ddtp_workbench_semantic_stage as s
from ddtp_queue_correct_worker import candidate_sha

r=json.loads(Path('DDTP-source-review-389.json').read_text())[0]
assert r['package']=='xkcdpass'
assert s.sha(r['original_short'],r['original_long'])==r['source_sha256']
long=""" Ett flexibelt och skriptbart lösenordsgenereringsverktyg som skapar starka
 lösenfraser inspirerade av XKCD 936.
 .
     $ xkcdpass
     > correct horse battery staple
 .
 Detta paket installerar kommandoradsprogrammet."""
row={k:r[k] for k in ('package','popcon_rank','description_id','description_md5','source_sha256','original_short','original_long')}
row.update(candidate_short='Säker lösenfrasgenerator inspirerad av XKCD 936 – kommandoradsverktyg',
           candidate_long=long,language_checked=True,live_source_checked=True,second_pass_checked=False)
s.validate(row)
assert not s.triage(row)['issues']
assert not s.structure_issues(row['original_long'],long)
assert not __import__('ddtp_surface_language').issues(row)
with (s.ROOT/'.ddtp-workbench-stage.lock').open('a') as lock:
 fcntl.flock(lock,fcntl.LOCK_EX)
 entry=dict(package=row['package'],source_sha256=row['source_sha256'],candidate_sha256=candidate_sha(row),
            item=row,status='compared',protocol='local-assistant-source-v1',
            manual_note='Compared source and retained literal shell example and output.',
            compared_at=time.time(),timestamp=time.time())
 s.stage([(row,entry)]);s.append(entry)
