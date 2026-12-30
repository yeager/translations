"""Prepare separate language corrections without modifying the active batch."""
import json,pathlib,sys,textwrap
root=pathlib.Path(__file__).resolve().parent
workspace=root.parent
sys.path.insert(0,str(workspace))
from ddtp_queue_correct_worker import sha,candidate_sha
from ddtp_send_parallel import validate
from ddtp_structure_gate import structure_issues
from ddtp_surface_language import issues
source=workspace/'DDTP-archive-yeager-reviewed-672.json'
rows=json.loads(source.read_text())
out=[]
for old in rows:
 name=old['package']
 if name not in ('libhpdf-2.3.0','parley'):continue
 assert sha(old['original_short'],old['original_long'])==old['source_sha256']
 if name=='parley':
  assert 'minneskort' in old['candidate_long']
  long=old['candidate_long'].replace('minneskort','gloskort')
  note='Flash cards i språkinlärning betyder gloskort.'
 else:
  items=[
   'Skapa PDF-filer med linjer, text och bilder.',
   'Dokumentbokmärken samt text- och länkannoteringar.',
   'Dokumentkomprimering med deflate-decode.',
   'Inbäddade PNG- och JPEG-bilder.',
   'Inbäddade Type1- och TrueType-typsnitt.',
   'Skapa krypterade PDF-filer.',
   'Olika teckenuppsättningar (ISO8859-1~16, MSCP1250~8, KOI8-R).',
   'Stöd för CJK-typsnitt och -kodningar.',
  ]
  intro='Haru är ett fritt och plattformsoberoende C-bibliotek med öppen källkod för att skapa PDF-filer. Det stöder följande funktioner:'
  long=textwrap.fill(intro,79,initial_indent=' ',subsequent_indent=' ',break_long_words=False)
  for i,item in enumerate(items,1):
   long+='\n'+textwrap.fill(item,79,initial_indent=f'  {i}. ',subsequent_indent='     ',break_long_words=False,break_on_hyphens=False)
  note='PDF-objektens outlines och annotations återges som bokmärken och annoteringar. Numrerad lista bevaras.'
 row=dict(old,candidate_long=long,previous_sha256=candidate_sha(old),
          language_checked=True,second_pass_checked=False,advisory_only=True,review_note=note)
 validate(row)
 assert not structure_issues(row['original_long'],long),(name,structure_issues(row['original_long'],long))
 assert not issues(row),(name,issues(row))
 out.append(row)
assert len(out)==2
(root/'proposals.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
print('Prepared',len(out),'separate corrections')
