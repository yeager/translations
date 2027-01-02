#!/usr/bin/env python3
"""Record separate source comparisons for the next ranked read-only batch."""
import hashlib,json,time
from pathlib import Path
from ddtp_queue_correct_worker import sha
ROOT=Path(__file__).resolve().parent
NOTES={'libcharon-extauth-plugins': ('no_change_needed', 'The public Swedish retains the source’s package purpose and technical details.'), 'multipath-tools': ('no_change_needed', 'The public Swedish retains the source’s package purpose and technical details.'), 'libc6-dev-i386': ('no_change_needed', 'The public Swedish retains the source’s package purpose and technical details.'), 'snap': ('optional_clarification', 'Allmänt program conveys general purpose, though ett program för allmän användning is more idiomatic. Both genome types and the acronym are retained.'), 'joystick': ('no_change_needed', 'The public Swedish retains the source’s package purpose and technical details.'), 'libgdiplus': ('no_change_needed', 'The public Swedish retains the source’s package purpose and technical details.'), 'python3-distlib': ('no_change_needed', 'The public Swedish retains the source’s package purpose and technical details.'), 'libjs-bootstrap': ('no_change_needed', 'The public Swedish retains the source’s package purpose and technical details.'), 'oddjob': ('no_change_needed', 'The public Swedish retains the source’s package purpose and technical details.'), 'quodlibet': ('no_change_needed', 'The public Swedish retains the source’s package purpose and technical details.'), 'lintian': ('no_change_needed', 'The public Swedish retains the source’s package purpose and technical details.'), 'printer-driver-dymo': ('no_change_needed', 'The public Swedish retains the source’s package purpose and technical details.'), 'foomatic-db-compressed-ppds': ('no_change_needed', 'The public Swedish retains the source’s package purpose and technical details.'), 'libjs-jquery-timepicker': ('no_change_needed', 'The public Swedish retains the source’s package purpose and technical details.'), 'libdbd-pg-perl': ('no_change_needed', 'The public Swedish retains the source’s package purpose and technical details.')}
def main():
 raw=(ROOT/'DDTP-advisory-next-public-observations-014.jsonl').read_bytes()
 rows=[json.loads(l) for l in raw.splitlines() if l.strip()]
 if {r['package'] for r in rows}!=set(NOTES):raise ValueError('Observation set changed')
 results=[]
 for r in rows:
  if sha(*r['expected_english'])!=r['source_sha256'] or sha(*r['proposed_swedish'])!=r['candidate_sha256']:
   raise ValueError(r['package']+': hash mismatch')
  status,note=NOTES[r['package']]
  attempt=next((x for x in r.get('attempts',[]) if x['description_id']==r.get('matched_description_id')),None)
  if not (attempt and attempt.get('swedish')):raise ValueError(r['package']+': no matched public Swedish')
  results.append(dict(package=r['package'],popcon_rank=r['popcon_rank'],source_sha256=r['source_sha256'],
   candidate_sha256=r['candidate_sha256'],description_id=r['matched_description_id'],
   public_html_sha256=attempt['html_sha256'],observed_at=attempt['observed_at'],
   observation_file_sha256=hashlib.sha256(raw).hexdigest(),
   method='assistant_separate_public_source_comparison',status=status,note=note,
   compared_at=time.time(),owner_observed=None,approval_observed=None,ddtss_action=False))
 out=ROOT/'DDTP-advisory-next-semantic-findings-014.json'
 out.write_text(json.dumps(results,ensure_ascii=False,indent=2)+'\n')
 print(out.name,len(results),hashlib.sha256(out.read_bytes()).hexdigest())
if __name__=='__main__':main()
