#!/usr/bin/env python3
"""Compare the freshly checked libfsxfs descriptions with Swedish drafts."""
import json,textwrap,time
from pathlib import Path
from ddtp_autonomous_intake import write_json
from ddtp_content_scope import requires_scope_review
from ddtp_local_translate import RISK
from ddtp_queue_correct_worker import sha
from ddtp_send_parallel import validate
from ddtp_structure_gate import structure_issues
from ddtp_surface_language import issues
ROOT=Path(__file__).resolve().parent
TEXT={
 'libfsxfs1t64':('Bibliotek för åtkomst till SGI X File System',[
  'libfsxfs är ett bibliotek för åtkomst till SGI X File System (XFS).',
  'Detta paket innehåller det delade biblioteket.']),
 'python3-libfsxfs':('Bibliotek för åtkomst till SGI X File System – Python 3-bindningar',[
  'libfsxfs är ett bibliotek för åtkomst till SGI X File System (XFS).',
  'Detta paket innehåller Python 3-bindningar för libfsxfs.']),
 'libfsxfs-utils':('Verktyg för åtkomst till SGI X File System',[
  'libfsxfs är ett bibliotek för åtkomst till SGI X File System (XFS).',
  'Detta paket innehåller verktyg för åtkomst till data.']),
 'libfsxfs-dev':('Bibliotek för åtkomst till SGI X File System – utvecklingsfiler',[
  'libfsxfs är ett bibliotek för åtkomst till SGI X File System (XFS).',
  'Detta paket innehåller utvecklingsfilerna.']),
}
def main():
 rows=json.loads((ROOT/'DDTP-review-workbench-fallback-074.json').read_text())
 out=[]
 for row in rows:
  name=row['package']
  if name not in TEXT:continue
  assert row['live_source_checked'] and row['status']=='language_review'
  assert sha(row['original_short'],row['original_long'])==row['source_sha256']
  assert not requires_scope_review(row['original_short'],row['original_long'])
  assert not RISK.search(row['original_short']+' '+row['original_long'])
  short,paras=TEXT[name]
  long='\n .\n'.join(textwrap.fill(p,75,initial_indent=' ',subsequent_indent=' ',break_long_words=False,break_on_hyphens=False) for p in paras)
  item=dict(row,candidate_short=short,candidate_long=long,language_checked=True,
    second_pass_checked=True,review_stage='yeager_local',checked_at=time.time(),
    review_note='Assistant compared the shared XFS description and the package-specific contents with the live English source.')
  validate(item)
  assert not structure_issues(row['original_long'],long) and not issues(item)
  out.append(item)
 assert len(out)==len(TEXT)
 path=ROOT/'DDTP-ranked-curated-xfs-089.json'
 if path.exists():raise FileExistsError(path)
 write_json(path,out)
 print('Source compared',len(out))
if __name__=='__main__':main()
