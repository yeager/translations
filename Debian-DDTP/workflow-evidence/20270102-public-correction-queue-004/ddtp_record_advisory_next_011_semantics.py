#!/usr/bin/env python3
"""Record separate source comparisons for the next ranked read-only batch."""
import hashlib,json,time
from pathlib import Path
from ddtp_queue_correct_worker import sha
ROOT=Path(__file__).resolve().parent
NOTES={'libqt6core5compat6': ('no_change_needed', 'The public Swedish retains the source’s package purpose and technical details.'), 'libqt6quicktemplates2-6': ('no_change_needed', 'The public Swedish retains the source’s package purpose and technical details.'), 'rhythmbox-data': ('no_change_needed', 'The public Swedish retains the source’s package purpose and technical details.'), 'python3-uvicorn': ('no_change_needed', 'The public Swedish retains the source’s package purpose and technical details.'), 'libkrb5-dev': ('correction_recommended', 'Headers are rendered huvudfiler in the short and long text. Headerfiler is the established programming term. Symlinks and development libraries remain intact.'), 'fonts-ipafont-gothic': ('no_change_needed', 'The public Swedish retains the source’s package purpose and technical details.'), 'libkf5dbusaddons-bin': ('no_change_needed', 'The public Swedish retains the source’s package purpose and technical details.'), 'pluma': ('no_change_needed', 'The public Swedish retains the source’s package purpose and technical details.'), 'libmujs3': ('no_change_needed', 'The public Swedish retains the source’s package purpose and technical details.'), 'libkpim6kmanagesieve6': ('no_change_needed', 'The public Swedish retains the source’s package purpose and technical details.'), 'libksieve-data': ('correction_recommended', 'Parser is rendered tolk, which denotes an interpreter. Use syntaxanalysator and lexikal analysator for parser and lexer. RFC and data files remain intact.'), 'libshumate-1.0-1': ('no_change_needed', 'The public Swedish retains the source’s package purpose and technical details.'), 'gir1.2-pluma-1.0': ('no_change_needed', 'The public Swedish retains the source’s package purpose and technical details.'), 'libqb-tools': ('no_change_needed', 'The public Swedish retains the source’s package purpose and technical details.'), 'dovecot-managesieved': ('no_change_needed', 'The public Swedish retains the source’s package purpose and technical details.')}
def main():
 raw=(ROOT/'DDTP-advisory-next-public-observations-011.jsonl').read_bytes()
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
 out=ROOT/'DDTP-advisory-next-semantic-findings-011.json'
 out.write_text(json.dumps(results,ensure_ascii=False,indent=2)+'\n')
 print(out.name,len(results),hashlib.sha256(out.read_bytes()).hexdigest())
if __name__=='__main__':main()
