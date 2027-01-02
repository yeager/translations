#!/usr/bin/env python3
"""Record separate source comparisons for the next ranked read-only batch."""
import hashlib,json,time
from pathlib import Path
from ddtp_queue_correct_worker import sha
ROOT=Path(__file__).resolve().parent
NOTES={'libpoppler-qt6-3t64': ('no_change_needed', 'The public Swedish retains the source’s package purpose and technical details.'), 'gir1.2-geocodeglib-2.0': ('no_change_needed', 'The public Swedish retains the source’s package purpose and technical details.'), 'python3-hyperframe': ('no_change_needed', 'The public Swedish retains the source’s package purpose and technical details.'), 'hwinfo': ('no_change_needed', 'The public Swedish retains the source’s package purpose and technical details.'), 'libpng-tools': ('no_change_needed', 'The public Swedish retains the source’s package purpose and technical details.'), 'libraqm0': ('no_change_needed', 'The public Swedish retains the source’s package purpose and technical details.'), 'gnome-shell-extension-prefs': ('correction_recommended', 'The short description omits graphical enable/disable functionality and transitional status. Include grafiskt verktyg för att aktivera och inaktivera GNOME Shell-tillägg – övergångspaket. The long text already states transitional status.'), 'libkdsingleapplication-qt6-1.0': ('no_change_needed', 'The public Swedish retains the source’s package purpose and technical details.'), 'qml6-module-org-kde-milou': ('no_change_needed', 'The public Swedish retains the source’s package purpose and technical details.'), 'libplayerctl2': ('no_change_needed', 'The public Swedish retains the source’s package purpose and technical details.'), 'libcgi-fast-perl': ('no_change_needed', 'The public Swedish retains the source’s package purpose and technical details.'), 'libhackrf0': ('no_change_needed', 'The public Swedish retains the source’s package purpose and technical details.'), 'tigervnc-standalone-server': ('correction_recommended', 'The short description suggests virtual computers rather than VNC remote display. Use fristående VNC-server; the long text explains the remote display correctly.'), 'sg3-utils-udev': ('no_change_needed', 'The public Swedish retains the source’s package purpose and technical details.'), 'libunibreak8': ('no_change_needed', 'Public Swedish exactly matches the local candidate and the source’s Unicode line-breaking purpose.')}
def main():
 raw=(ROOT/'DDTP-advisory-next-public-observations-013.jsonl').read_bytes()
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
 out=ROOT/'DDTP-advisory-next-semantic-findings-013.json'
 out.write_text(json.dumps(results,ensure_ascii=False,indent=2)+'\n')
 print(out.name,len(results),hashlib.sha256(out.read_bytes()).hexdigest())
if __name__=='__main__':main()
