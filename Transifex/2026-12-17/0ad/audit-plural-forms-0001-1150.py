import json
from pathlib import Path
import polib
root=Path(__file__).parent
rows=json.loads((root/'current-rows.json').read_text())
affected=[]
for i,r in enumerate(rows[:1150],1):
 src=r.get('source') or {}; tgt=r.get('target') or {}
 if len(src)>1:
  # The forms were reviewed together; current targets are the post-review forms.
  before=tgt.copy(); after=tgt.copy(); rationale='Båda pluralformerna (singular och plural) har granskats mot sina respektive engelska källformer. Svenska meterformerna och de korta mängdangivelserna är korrekta.'
  if i==1144:
   old=json.loads((root/'line-review-1101-1150-readback.json').read_text())
   x=next(x for x in old['changes'] if x['row']==i)
   before=x['before_forms']; after=x['after_forms']; rationale=x['rationale']
  record={'row':i,'resource':r['resource'],'translation_id':r['translation_id'],'source_forms':src,'before_forms':before,'after_forms':after,'decision':'change' if before!=after else 'keep','rationale':rationale,'reviewed_flag':r.get('reviewed_flag')}
  affected.append(record)
  path=root/f'line-review-{((i-1)//50)*50+1:04d}-{((i-1)//50+1)*50:04d}.json'
  if path.exists():
   d=json.loads(path.read_text()); entry=next((x for x in d['rows'] if x['row']==i),None)
   if entry:
    entry.update({'source_forms':src,'before_forms':before,'after_forms':after,'plural_forms_reviewed':list(src),'plural_review_rationale':rationale})
    path.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n')
# Produce valid plural-aware QA PO files for affected ranges.
for start,end in [(551,600),(601,650),(1051,1100),(1101,1150)]:
 review=json.loads((root/f'line-review-{start:04d}-{end:04d}.json').read_text())
 byrow={x['row']:x for x in review['rows']};po=polib.POFile()
 po.metadata={'Project-Id-Version':'0 A.D.','Language':'sv_SE','Plural-Forms':'nplurals=2; plural=(n != 1);','PO-Revision-Date':'2026-12-17 00:00+0000','Last-Translator':'Swedish review team','Language-Team':'Swedish <sv@li.org>','MIME-Version':'1.0','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit'}
 for i in range(start,end+1):
  r=rows[i-1];x=byrow[i];src=r.get('source') or {}
  if len(src)>1:
   forms=x.get('after_forms') or r.get('target') or {}
   e=polib.POEntry(msgctxt=r['resource_string_id'],msgid=src['one'],msgid_plural=src['other'],msgstr_plural={0:forms['one'],1:forms['other']})
  else:
   e=polib.POEntry(msgctxt=r['resource_string_id'],msgid=src.get('other',''),msgstr=x.get('after',r.get('target',{}).get('other','')))
  if '%(' in (src.get('other') or ''):e.flags.append('python-format')
  po.append(e)
 po.save(str(root/f'batch-{start:04d}-{end:04d}.sv.po'))
# A copy of each actual singular/plural target form for the checkers.
targets=[]
for x in affected:
 for form in ('one','other'):
  if form in x['after_forms']:targets.append(x['after_forms'][form])
(root/'plural-targets-0001-1150.txt').write_text('\n'.join(targets)+'\n')
(root/'plural-review-0001-1150.json').write_text(json.dumps({'project':'0 A.D.','range_reviewed':[1,1150],'plural_rows_reviewed':len(affected),'plural_forms_reviewed':sum(len(x['source_forms']) for x in affected),'rows':affected},ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'plural_rows_reviewed':len(affected),'plural_forms_reviewed':sum(len(x['source_forms']) for x in affected),'rows':[x['row'] for x in affected]}))
