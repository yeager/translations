#!/usr/bin/env python3
"""Compare BRLTTY description and retain the complete display model list."""
import fcntl,json,time,textwrap
import ddtp_workbench_semantic_stage as s
from ddtp_queue_correct_worker import candidate_sha
from ddtp_send_parallel import validate
from ddtp_structure_gate import structure_issues
from ddtp_advisory_triage import triage

def wrap(p):return textwrap.fill(p,79,initial_indent=' ',subsequent_indent=' ',break_long_words=False,break_on_hyphens=False)
def main():
 with (s.ROOT/'.ddtp-workbench-stage.lock').open('a') as lock:
  fcntl.flock(lock,fcntl.LOCK_EX)
  raw=json.loads((s.ROOT/'DDTP-ubuntu-source-review-444.json').read_text())[0]
  name=raw['package']
  if name in {r['package'] for r in json.loads(s.EVIDENCE.read_text())}:return
  models=raw['original_long'].split('The following display models are supported:',1)[1].split('\n .\n',1)[0].strip('\n')
  long=(wrap('BRLTTY är en bakgrundsprocess som ger en blind person tillgång till konsolen (textläge) med en punktskriftsdisplay. Den styr displayen och erbjuder fullständig skärmgenomgång.')+
    '\n'+wrap('Följande displaymodeller stöds:')+'\n'+models+'\n .\n'+
    wrap('BRLTTY tillhandahåller också en klient/server-baserad infrastruktur för program som vill använda en punktskriftsdisplay. Bakgrundsprocessen lyssnar efter inkommande TCP/IP-anslutningar på en viss port. Ett delat objektbibliotek för klienter finns i paketet libbrlapi0.8. Ett statiskt bibliotek, huvudfiler och dokumentation finns i paketet libbrlapi-dev. Bindningar till andra programspråk finns i cl-brlapi (Lisp), libbrlapi-java (Java) och python3-brlapi (Python).'))
  row={k:raw[k] for k in ('package','popcon_rank','description_id','description_md5','source_sha256','original_short','original_long')}
  row.update(candidate_short='Åtkomstprogram för en blind person med punktskriftsdisplay',candidate_long=long,
   language_checked=True,live_source_checked=True,second_pass_checked=False)
  validate(row)
  assert not structure_issues(row['original_long'],long)
  assert not triage(row)['issues'],triage(row)['issues']
  row.update(draft_variant='ubuntu',ubuntu_sources=raw['ubuntu_sources'])
  entry=dict(package=name,source_sha256=row['source_sha256'],candidate_sha256=candidate_sha(row),
   item=row,status='compared',protocol='local-assistant-source-v1',
   manual_note='Compared source paragraphs and preserved the full list of supported braille displays.',
   compared_at=time.time(),timestamp=time.time())
  s.stage([(row,entry)]);s.append(entry)
if __name__=='__main__':main()
