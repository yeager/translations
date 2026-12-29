#!/usr/bin/env python3
"""Find saved DDTP revisions with possible untranslated prose."""
import json
import time
from pathlib import Path
from ddtp_batch_paths import archive_batches
from ddtp_package_flags import blocked_revisions
from ddtp_queue_correct_worker import candidate_sha,sha
from ddtp_surface_language import untranslated_parts

ROOT=Path(__file__).resolve().parent

def main():
 saved={(r['package'],r.get('source_sha256'),r.get('candidate_sha256')):r
        for r in map(json.loads,(ROOT/'DDTP-archive-yeager-submissions.jsonl').read_text().splitlines())
        if r.get('status')=='saved_verified'}
 held=blocked_revisions(); findings={}
 for path in archive_batches(ROOT):
  for row in json.loads(path.read_text()):
   key=(row['package'],row['source_sha256'],candidate_sha(row))
   if (key not in saved or sha(row['original_short'],row['original_long'])!=key[1]
       or saved[key].get('live_candidate_sha256')!=key[2]):continue
   issues=untranslated_parts(row)
   if issues:
    findings[key]=dict(package=key[0],source_sha256=key[1],candidate_sha256=key[2],
      batch=path.name,description_id=saved[key]['description_id'],signals=issues,
      disposition='held' if key in held else 'inspect_code_or_prose')
 out=dict(checked_at=time.time(),scope='saved exact revisions in archive batches',
          findings=list(findings.values()),advisory_only=True)
 (ROOT/'DDTP-untranslated-saved-audit.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
 print('Potential untranslated revisions:',len(findings),'held:',sum(r['disposition']=='held' for r in findings.values()))
if __name__=='__main__':main()
