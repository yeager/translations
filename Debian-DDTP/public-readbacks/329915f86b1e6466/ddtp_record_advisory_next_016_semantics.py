#!/usr/bin/env python3
"""Record separate source comparisons for the next ranked read-only batch."""
import hashlib,json,time
from pathlib import Path
from ddtp_queue_correct_worker import sha
ROOT=Path(__file__).resolve().parent
NOTES={'ceph-fuse': ('no_change_needed', 'The public Swedish retains the source’s package purpose and technical details.'), 'pim-sieve-editor': ('no_change_needed', 'The public Swedish retains the source’s package purpose and technical details.'), 'python3-wsproto': ('no_change_needed', 'The public Swedish retains the source’s package purpose and technical details.'), 'racc': ('no_change_needed', 'The public Swedish retains the source’s package purpose and technical details.'), 'gufw': ('no_change_needed', 'The public Swedish retains the source’s package purpose and technical details.'), 'dvdauthor': ('no_change_needed', 'The public Swedish retains the source’s package purpose and technical details.'), 'libjs-bootstrap4': ('no_change_needed', 'The public Swedish retains the source’s package purpose and technical details.'), 'native-architecture': ('no_change_needed', 'The public Swedish retains the source’s package purpose and technical details.'), 'libmikmod3': ('no_change_needed', 'The public Swedish retains the source’s package purpose and technical details.'), 'libpixman-1-dev': ('no_change_needed', 'The public Swedish retains the source’s package purpose and technical details.'), 'cloud-guest-utils': ('no_change_needed', 'The public Swedish retains the source’s package purpose and technical details.'), 'python3-tomlkit': ('no_change_needed', 'The public Swedish retains the source’s package purpose and technical details.'), 'python3-ldap': ('no_change_needed', 'The public Swedish retains the source’s package purpose and technical details.'), 'python3-gbinder': ('optional_clarification', 'Cython extension module is rendered utökningsmodul; tilläggsmodul would be more idiomatic. C++ and Python interoperation remain intact.'), 'xfburn': ('no_change_needed', 'The public Swedish retains the source’s package purpose and technical details.')}
def main():
 raw=(ROOT/'DDTP-advisory-next-public-observations-016.jsonl').read_bytes()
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
 out=ROOT/'DDTP-advisory-next-semantic-findings-016.json'
 out.write_text(json.dumps(results,ensure_ascii=False,indent=2)+'\n')
 print(out.name,len(results),hashlib.sha256(out.read_bytes()).hexdigest())
if __name__=='__main__':main()
