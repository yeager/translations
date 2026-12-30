#!/usr/bin/env python3
"""Compare Exporter::Lite prose and preserve the source's Perl examples."""
import fcntl,json,time,runpy
import ddtp_workbench_semantic_stage as s
from ddtp_queue_correct_worker import candidate_sha
from ddtp_send_parallel import validate
from ddtp_structure_gate import structure_issues
from ddtp_advisory_triage import triage

def main():
 raw=next(r for r in json.loads((s.ROOT/'DDTP-ubuntu-source-review-431.json').read_text())
          if r['package']=='libexporter-lite-perl')
 short,paras=runpy.run_path(str(s.ROOT/'ddtp_stage_ubuntu_source_review_431.py'))['REVIEW'][raw['package']]
 paras=paras[:]
 paras[6:]=['vilket importerar funktionen import från Exporter till ditt namnutrymme.',
            'Därför rekommenderas nu Exporter, eftersom det är en kärnmodul som levereras med Perl.']
 with (s.ROOT/'.ddtp-workbench-stage.lock').open('a') as lock:
  fcntl.flock(lock,fcntl.LOCK_EX)
  if raw['package'] in {r['package'] for r in json.loads(s.EVIDENCE.read_text())}: return
  row=s.draft(dict(raw,status='language_review',local_short=short,local_paragraphs=paras))
  if not row: raise ValueError('Draft gates rejected exporter')
  # Preserve the line break and indentation in the first Perl example.
  row['candidate_long']=row['candidate_long'].replace(
      ' use Exporter; our @ISA = qw/ Exporter /;',
      '  use Exporter;\n  our @ISA = qw/ Exporter /;')
  row.update(draft_variant='ubuntu',ubuntu_sources=raw['ubuntu_sources'])
  validate(row)
  assert not structure_issues(row['original_long'],row['candidate_long'])
  assert not triage(row)['issues'],triage(row)['issues']
  entry=dict(package=row['package'],source_sha256=row['source_sha256'],
    candidate_sha256=candidate_sha(row),item=row,status='compared',
    protocol='local-assistant-source-v1',
    manual_note='Compared all eight source paragraphs; preserved Perl examples and corrected paragraph boundaries.',
    compared_at=time.time(),timestamp=time.time())
  s.stage([(row,entry)])
  print('Exporter source review staged or held by final language checks',flush=True)

if __name__=='__main__': main()
