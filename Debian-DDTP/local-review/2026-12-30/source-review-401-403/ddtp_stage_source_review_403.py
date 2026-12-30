#!/usr/bin/env python3
"""Stage a source-compared description with its literal JavaScript example."""
import fcntl,json,time
from pathlib import Path
import ddtp_workbench_semantic_stage as s
from ddtp_queue_correct_worker import candidate_sha

def main():
 r=json.loads(Path('DDTP-source-review-403.json').read_text())[0]
 assert r['package']=='node-http-proxy'
 assert s.sha(r['original_short'],r['original_long'])==r['source_sha256']
 long=""" Ett programmerbart bibliotek för HTTP-proxyer som stöder WebSockets.
 Det lämpar sig för att implementera komponenter som omvända proxyservrar
 och lastbalanserare.
 En ny proxy skapas genom att anropa createProxyServer och skicka med ett
 options-objekt som argument.
 var httpProxy = require('http-proxy');
 var proxy = httpProxy.createProxyServer(options);
 .
 Detta bibliotek är användbart för Node.js-webbprogram som vill stödja
 WebSockets."""
 row={k:r[k] for k in ('package','popcon_rank','description_id','description_md5','source_sha256','original_short','original_long')}
 row.update(candidate_short='Programmerbart HTTP-proxybibliotek med stöd för WebSockets',candidate_long=long,
            language_checked=True,live_source_checked=True,second_pass_checked=False)
 s.validate(row)
 assert not s.structure_issues(r['original_long'],long)
 assert not s.triage(row)['issues'],s.triage(row)['issues']
 assert not __import__('ddtp_surface_language').issues(row),__import__('ddtp_surface_language').issues(row)
 entry=dict(package=r['package'],source_sha256=r['source_sha256'],candidate_sha256=candidate_sha(row),item=row,
            status='compared',protocol='local-assistant-source-v1',manual_note='Compared proxy behavior and retained literal JavaScript example.',
            compared_at=time.time(),timestamp=time.time())
 with (s.ROOT/'.ddtp-workbench-stage.lock').open('a') as lock:
  fcntl.flock(lock,fcntl.LOCK_EX)
  s.stage([(row,entry)]);s.append(entry)
if __name__=='__main__':main()
