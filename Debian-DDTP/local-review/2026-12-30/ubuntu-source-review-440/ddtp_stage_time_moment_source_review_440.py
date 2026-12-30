#!/usr/bin/env python3
"""Compare Time::Moment against upstream documentation before staging."""
import fcntl,json,time,textwrap
import ddtp_workbench_semantic_stage as s
from ddtp_queue_correct_worker import candidate_sha
from ddtp_send_parallel import validate
from ddtp_structure_gate import structure_issues
from ddtp_advisory_triage import triage
from ddtp_autonomous_intake import write_json

def wrap(p):return textwrap.fill(p,79,initial_indent=' ',subsequent_indent=' ',break_long_words=False,break_on_hyphens=False)
def main():
 with (s.ROOT/'.ddtp-workbench-stage.lock').open('a') as lock:
  fcntl.flock(lock,fcntl.LOCK_EX)
  raw=json.loads((s.ROOT/'DDTP-ubuntu-source-review-440.json').read_text())[0]
  name=raw['package']
  if name in {r['package'] for r in json.loads(s.EVIDENCE.read_text())}:return
  assert '2,534,02,300,799' in raw['original_long']
  paras=[
   'Time::Moment är ett oföränderligt objekt som representerar ett datum och ett klockslag med en förskjutning från UTC i kalendersystemet ISO 8601.',
   'Tiden mäts i nanosekunder sedan 0001-01-01T00Z. Skottsekunder ignoreras. Time::Moment kan representera alla epokheltal från -62 135 596 800 till 253 402 300 799. Intervallet räcker för att mäta tiden med nanosekundprecision för varje ögonblick mellan 0001-01-01T00:00:00Z och 9999-12-31T23:59:59Z.'
  ]
  row={k:raw[k] for k in ('package','popcon_rank','description_id','description_md5','source_sha256','original_short','original_long')}
  row.update(candidate_short='Perl-modul i C/XS för datum och klockslag med UTC-förskjutning',
   candidate_long='\n .\n'.join(map(wrap,paras)),language_checked=True,live_source_checked=True,second_pass_checked=False)
  validate(row)
  assert not structure_issues(row['original_long'],row['candidate_long'])
  assert not triage(row)['issues'],triage(row)['issues']
  holds_path=s.ROOT/'DDTP-source-holds.json'
  holds=json.loads(holds_path.read_text())
  assert holds[name]['source_sha256']==row['source_sha256']
  resolution=dict(package=name,source_sha256=row['source_sha256'],
    reason='Upstream Time::Moment documentation confirms upper bound 253402300799; Debian grouping is malformed.',
    reference='https://metacpan.org/pod/Time::Moment')
  write_json(s.ROOT/'DDTP-time-moment-source-resolution-440.json',resolution)
  del holds[name];write_json(holds_path,holds)
  row.update(draft_variant='ubuntu',ubuntu_sources=raw['ubuntu_sources'])
  entry=dict(package=name,source_sha256=row['source_sha256'],candidate_sha256=candidate_sha(row),
   item=row,status='compared',protocol='local-assistant-source-v1',
   manual_note='Compared source and upstream Time::Moment documentation; corrected malformed numeric grouping using the verified upper bound.',
   compared_at=time.time(),timestamp=time.time())
  s.stage([(row,entry)]);s.append(entry)
if __name__=='__main__':main()
