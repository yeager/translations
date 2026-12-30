#!/usr/bin/env python3
"""Stage a source-compared Haskell description with literal type signatures."""
import fcntl,json,re,time,textwrap
from pathlib import Path
import ddtp_workbench_semantic_stage as s
from ddtp_queue_correct_worker import candidate_sha

def main():
 r=json.loads(Path('DDTP-source-review-412.json').read_text())[0]
 assert r['package']=='libghc-assoc-dev'
 assert s.sha(r['original_short'],r['original_long'])==r['source_sha256']
 source=re.split(r'\n[ \t]*\.[ \t]*\n',r['original_long'])
 assert len(source)==5
 parts=['Tillhandahåller generaliseringar av',
        source[1].replace(' and',' och'),source[2],
        'till bifunktorer som stöder liknande operationer (till exempel Either, These).',
        'Detta paket tillhandahåller ett bibliotek för programspråket Haskell. Se http://www.haskell.org/ för mer information om Haskell.']
 row={k:r[k] for k in ('package','popcon_rank','description_id','description_md5','source_sha256','original_short','original_long')}
 row.update(candidate_short='swap och assoc: symmetriska och semigruppsliknande bifunktorer',
            candidate_long='\n .\n'.join(textwrap.fill(p.strip(), width=78, initial_indent=' ', subsequent_indent=' ', break_long_words=False, break_on_hyphens=False) for p in parts),
            language_checked=True,live_source_checked=True,second_pass_checked=False)
 s.validate(row)
 assert not s.structure_issues(r['original_long'],row['candidate_long'])
 assert not s.triage(row)['issues'],s.triage(row)['issues']
 assert not __import__('ddtp_surface_language').issues(row),__import__('ddtp_surface_language').issues(row)
 entry=dict(package=r['package'],source_sha256=r['source_sha256'],candidate_sha256=candidate_sha(row),item=row,
            status='compared',protocol='local-assistant-source-v1',manual_note='Compared bifunctor terminology and retained Haskell type signatures.',
            compared_at=time.time(),timestamp=time.time())
 with (s.ROOT/'.ddtp-workbench-stage.lock').open('a') as lock:
  fcntl.flock(lock,fcntl.LOCK_EX)
  s.stage([(row,entry)]);s.append(entry)
if __name__=='__main__':main()
