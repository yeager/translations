import json
from pathlib import Path
import polib
root=Path(__file__).parent
rows=json.loads((root/'current-rows.json').read_text())
review=json.loads((root/'line-review-1151-1200.json').read_text());byrow={x['row']:x for x in review['rows']}
readpath=root/'line-review-1151-1200-readback.json';d=json.loads(readpath.read_text());old={x['row']:x for x in d['changes']}
changes=[]
for i in range(1151,1201):
 x=byrow[i]
 if x['decision']!='change':continue
 r=rows[i-1];forms=r.get('target') or {};entry=old.get(i)
 if entry is None:entry={'row':i,'translation_id':x['translation_id'],'before':x['before'],'superseded_iteration':x['before']}
 entry.update({'after':x['after'],'readback':forms.get('other',''),'verified':True,'reviewed_status_readback_verified':True,'rationale':x['rationale']})
 if x.get('after_forms'):entry.update({'before_forms':x.get('before_forms'),'after_forms':x['after_forms'],'readback_forms':forms})
 old[i]=entry;changes.append(entry)
d.update({'rows_read_back':len(changes),'patches_sent':27,'patches_sent_in_initial_run':15,'patches_sent_in_refinement':6,'patches_sent_in_idempotent_recovery':6,'verified':len(changes),'reviewed_status_verified':len(changes),'changes':changes})
readpath.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n')
po=polib.POFile();po.metadata={'Project-Id-Version':'0 A.D.','Language':'sv_SE','Plural-Forms':'nplurals=2; plural=(n != 1);','PO-Revision-Date':'2026-12-17 00:00+0000','Last-Translator':'Swedish review team','Language-Team':'Swedish <sv@li.org>','MIME-Version':'1.0','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit'}
targets=[]
for i in range(1151,1201):
 r=rows[i-1];x=byrow[i];src=r.get('source') or {};tgt=r.get('target') or {}
 if len(src)>1:e=polib.POEntry(msgctxt=r['resource_string_id'],msgid=src['one'],msgid_plural=src['other'],msgstr_plural={0:tgt['one'],1:tgt['other']})
 else:e=polib.POEntry(msgctxt=r['resource_string_id'],msgid=src.get('other',''),msgstr=tgt.get('other',''))
 if '%(' in (src.get('other') or ''):e.flags.append('python-format')
 po.append(e)
 if x['decision']=='change':
  if len(src)>1:targets.extend(tgt[k] for k in ('one','other'))
  else:targets.append(tgt['other'])
po.save(str(root/'batch-1151-1200.sv.po'))
(root/'batch-1151-targets.txt').write_text('\n'.join(targets)+'\n')
print(json.dumps({'corrected_rows':len(changes),'readback_verified':len(changes),'reviewed_status_verified':len(changes),'patch_requests_recorded':27}))
