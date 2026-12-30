#!/usr/bin/env python3
"""Translate the printer description while retaining exact model identifiers."""
import fcntl,json,time,textwrap
import ddtp_workbench_semantic_stage as s
from ddtp_queue_correct_worker import candidate_sha
from ddtp_send_parallel import validate
from ddtp_structure_gate import structure_issues
from ddtp_advisory_triage import triage

def main():
 with (s.ROOT/'.ddtp-workbench-stage.lock').open('a') as lock:
  fcntl.flock(lock,fcntl.LOCK_EX)
  raw=json.loads((s.ROOT/'DDTP-ubuntu-source-review-438.json').read_text())[0]
  name=raw['package']
  if name in {r['package'] for r in json.loads(s.EVIDENCE.read_text())}:return
  source=raw['original_long']
  _,models=source.split(' The following printers are supported:',1)
  lines=[]
  for line in models.splitlines():
   if len(line)<=79:lines.append(line)
   else:lines.append(textwrap.fill(line.strip(),79,initial_indent='  ',subsequent_indent='    ',
                                    break_long_words=False,break_on_hyphens=False))
  long=(' Det här paketet tillhandahåller en PPD-fil och ett PostScript-filter för\n'
        ' Fuji Xerox-skrivare.\n Följande skrivare stöds:\n'+'\n'.join(lines))
  row={k:raw[k] for k in ('package','popcon_rank','description_id','description_md5','source_sha256','original_short','original_long')}
  row.update(candidate_short='Skrivardrivrutin för Fuji Xerox-skrivare',candidate_long=long,
             language_checked=True,live_source_checked=True,second_pass_checked=False)
  validate(row)
  assert not structure_issues(source,long),structure_issues(source,long)
  assert not triage(row)['issues'],triage(row)['issues']
  row.update(draft_variant='ubuntu',ubuntu_sources=raw['ubuntu_sources'])
  entry=dict(package=name,source_sha256=row['source_sha256'],candidate_sha256=candidate_sha(row),
   item=row,status='compared',protocol='local-assistant-source-v1',
   manual_note='Compared source prose and preserved the complete printer model list.',
   compared_at=time.time(),timestamp=time.time())
  s.stage([(row,entry)]);s.append(entry)
if __name__=='__main__':main()
