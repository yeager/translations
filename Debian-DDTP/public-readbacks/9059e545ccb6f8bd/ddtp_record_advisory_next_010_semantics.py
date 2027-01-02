#!/usr/bin/env python3
"""Record separate source comparisons for the next ranked read-only batch."""
import hashlib,json,time
from pathlib import Path
from ddtp_queue_correct_worker import sha
ROOT=Path(__file__).resolve().parent
NOTES={'eom': ('no_change_needed', 'The public Swedish retains the source’s package purpose, technical details and relevant limitations.'), 'gir1.2-gnomeqr-4.0': ('no_change_needed', 'The public Swedish retains the source’s package purpose, technical details and relevant limitations.'), 'libsdl3-0': ('no_change_needed', 'The public Swedish retains the source’s package purpose, technical details and relevant limitations.'), 'qml6-module-org-kde-ki18n': ('correction_recommended', 'Gettext-wrapper is rendered Gettext-omslag, suggesting a cover. Ett gränssnitt som omsluter Gettext or ett skal runt Gettext preserves the programming meaning. Additional functionality is retained.'), 'proftpd-core': ('no_change_needed', 'The public Swedish retains the source’s package purpose, technical details and relevant limitations.'), 'apticron': ('no_change_needed', 'The public Swedish retains the source’s package purpose, technical details and relevant limitations.'), 'libgnome-desktop-3-21': ('no_change_needed', 'The public Swedish retains the source’s package purpose, technical details and relevant limitations.'), 'libopenblas0-pthread': ('optional_clarification', 'The architecture-specific kernels are rendered kärnor, potentially ambiguous with processor cores. Beräkningskärnor makes the distinction explicit. Architectures and configuration remain intact.'), 'libqt5sql5-mysql': ('no_change_needed', 'The public Swedish retains the source’s package purpose, technical details and relevant limitations.'), 'krb5-multidev': ('correction_recommended', 'The source explicitly names headers installed in /usr/include/mit-krb5. Huvudfiler is misleading; use headerfiler. Paths and co-installability are retained.'), 'xfce4-notes': ('no_change_needed', 'The public Swedish retains the source’s package purpose, technical details and relevant limitations.'), 'python3-pathspec': ('no_change_needed', 'The public Swedish retains the source’s package purpose, technical details and relevant limitations.'), 'python3-coverage': ('no_change_needed', 'The public Swedish retains the source’s package purpose, technical details and relevant limitations.'), 'python3-pylibacl': ('no_change_needed', 'The public Swedish retains the source’s package purpose, technical details and relevant limitations.'), 'python3-jmespath': ('no_change_needed', 'The public Swedish retains the source’s package purpose, technical details and relevant limitations.')}
def main():
 raw=(ROOT/'DDTP-advisory-next-public-observations-010.jsonl').read_bytes()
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
 out=ROOT/'DDTP-advisory-next-semantic-findings-010.json'
 out.write_text(json.dumps(results,ensure_ascii=False,indent=2)+'\n')
 print(out.name,len(results),hashlib.sha256(out.read_bytes()).hexdigest())
if __name__=='__main__':main()
