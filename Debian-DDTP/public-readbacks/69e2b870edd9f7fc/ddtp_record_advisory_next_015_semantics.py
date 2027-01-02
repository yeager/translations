#!/usr/bin/env python3
"""Record separate source comparisons for the next ranked read-only batch."""
import hashlib,json,time
from pathlib import Path
from ddtp_queue_correct_worker import sha
ROOT=Path(__file__).resolve().parent
NOTES={'libjs-jquery-metadata': ('no_change_needed', 'The public Swedish retains the source’s package purpose and technical details.'), 'libtext-levenshteinxs-perl': ('no_change_needed', 'The public Swedish retains the source’s package purpose and technical details.'), 'fonts-wqy-zenhei': ('no_change_needed', 'The public Swedish retains the source’s package purpose and technical details.'), 'libdevel-size-perl': ('no_change_needed', 'The public Swedish retains the source’s package purpose and technical details.'), 'fonts-tlwg-loma-otf': ('no_change_needed', 'The public Swedish retains the source’s package purpose and technical details.'), 'php-twig': ('no_change_needed', 'The public Swedish retains the source’s package purpose and technical details.'), 'python3-pure-eval': ('no_change_needed', 'The public Swedish retains the source’s package purpose and technical details.'), 'picom': ('correction_recommended', 'Compositor is rendered kompositör, a composer. Fönsterkompositor preserves the X11 compositing meaning in short and long text. Effects and fork provenance remain intact.'), 'python3-aiodns': ('no_change_needed', 'The public Swedish retains the source’s package purpose and technical details.'), 'liblist-someutils-xs-perl': ('no_change_needed', 'The public Swedish retains the source’s package purpose and technical details.'), 'libxerces-c3.2t64': ('no_change_needed', 'The public Swedish retains the source’s package purpose and technical details.'), 'python3-pycriu': ('no_change_needed', 'The public Swedish retains the source’s package purpose and technical details.'), 'ccache': ('no_change_needed', 'The public Swedish retains the source’s package purpose and technical details.'), 'libteckit0': ('no_change_needed', 'The public Swedish retains the source’s package purpose and technical details.'), 'torsocks': ('no_change_needed', 'The public Swedish retains the source’s package purpose and technical details.')}
def main():
 raw=(ROOT/'DDTP-advisory-next-public-observations-015.jsonl').read_bytes()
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
 out=ROOT/'DDTP-advisory-next-semantic-findings-015.json'
 out.write_text(json.dumps(results,ensure_ascii=False,indent=2)+'\n')
 print(out.name,len(results),hashlib.sha256(out.read_bytes()).hexdigest())
if __name__=='__main__':main()
