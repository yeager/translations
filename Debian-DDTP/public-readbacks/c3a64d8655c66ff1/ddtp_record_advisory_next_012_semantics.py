#!/usr/bin/env python3
"""Record separate source comparisons for the next ranked read-only batch."""
import hashlib,json,time
from pathlib import Path
from ddtp_queue_correct_worker import sha
ROOT=Path(__file__).resolve().parent
NOTES={'libsysfs2': ('no_change_needed', 'The public Swedish retains the source’s package purpose and technical details.'), 'php-symfony-service-contracts': ('no_change_needed', 'The public Swedish retains the source’s package purpose and technical details.'), 'python3-colorama': ('no_change_needed', 'The public Swedish retains the source’s package purpose and technical details.'), 'gnuplot-data': ('no_change_needed', 'The public Swedish retains the source’s package purpose and technical details.'), 'qml6-module-org-kde-plasma-workspace': ('no_change_needed', 'The public Swedish retains the source’s package purpose and technical details.'), 'python3-paramiko': ('no_change_needed', 'The public Swedish retains the source’s package purpose and technical details.'), 'flex': ('no_change_needed', 'The public Swedish retains the source’s package purpose and technical details.'), 'qml6-module-org-kde-plasma-clock': ('no_change_needed', 'The public Swedish retains the source’s package purpose and technical details.'), 'lxqt-panel': ('no_change_needed', 'The public Swedish retains the source’s package purpose and technical details.'), 'python3-hyperlink': ('no_change_needed', 'The public Swedish retains the source’s package purpose and technical details.'), 'libkvazaar7': ('optional_clarification', 'Multi- and manycore processors are both rendered as processors with many cores. Flerkärniga processorer och processorer med mycket många kärnor preserves the distinction more explicitly.'), 'fonts-inter': ('no_change_needed', 'The public Swedish retains the source’s package purpose and technical details.'), 'libmpcdec6': ('no_change_needed', 'The public Swedish retains the source’s package purpose and technical details.'), 'python3-incremental': ('no_change_needed', 'The public Swedish retains the source’s package purpose and technical details.'), 'libwebcam0': ('no_change_needed', 'The public Swedish retains the source’s package purpose and technical details.')}
def main():
 raw=(ROOT/'DDTP-advisory-next-public-observations-012.jsonl').read_bytes()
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
 out=ROOT/'DDTP-advisory-next-semantic-findings-012.json'
 out.write_text(json.dumps(results,ensure_ascii=False,indent=2)+'\n')
 print(out.name,len(results),hashlib.sha256(out.read_bytes()).hexdigest())
if __name__=='__main__':main()
