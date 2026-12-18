import json,requests
from pathlib import Path
root=Path(__file__).parent
p=root/'line-review-3301-3350.json';doc=json.loads(p.read_text());rows=json.loads((root/'current-rows.json').read_text());env={ln.split('=',1)[0]:ln.split('=',1)[1].strip().strip('"\'') for ln in (Path.home()/'.config/l10n/transifex.env').read_text().splitlines() if '=' in ln and not ln.startswith('#')};s=requests.Session();s.headers.update({'Authorization':'Bearer '+env['TRANSIFEX_TOKEN'],'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json'});base='https://rest.api.transifex.com/resource_translations/';ref=[]
for x in doc['rows']:
 if x['row'] not in {3324,3325,3326,3327,3328,3336}:continue
 live=s.get(base+x['translation_id'],timeout=60);live.raise_for_status();attrs=live.json()['data']['attributes'];got=attrs.get('strings') or {}
 if got!=x['after_forms']:raise RuntimeError(f"unexpected target at row {x['row']}: {got!r}")
 restored=x['before_forms']
 rr=s.patch(base+x['translation_id'],json={'data':{'type':'resource_translations','id':x['translation_id'],'attributes':{'strings':restored,'reviewed':True}}},timeout=60);rr.raise_for_status();rr=s.get(base+x['translation_id'],timeout=60);rr.raise_for_status();a=rr.json()['data']['attributes']
 if (a.get('strings') or {})!=restored or a.get('reviewed') is not True:raise RuntimeError(f"restore readback mismatch row {x['row']}")
 rows[x['row']-1]['target']=restored;rows[x['row']-1]['reviewed_flag']=True
 x['after_forms']=restored;x['decision']='keep';x['rationale']='Behåller den redan idiomatiska menystatusen med stor begynnelsebokstav.'
 ref.append({'row':x['row'],'translation_id':x['translation_id'],'strings':restored,'reviewed':True,'restored_to_live_preflight_value':True})
doc['changes_proposed']=sum(x['decision']=='change' for x in doc['rows']);p.write_text(json.dumps(doc,ensure_ascii=False,indent=2)+'\n');(root/'current-rows.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
(root/'batch-3301-3350-refinement-readback.json').write_text(json.dumps({'project':'0 A.D.','rows_restored':len(ref),'rows':ref},ensure_ascii=False,indent=2)+'\n')
# Regenerate PO and target file using final row review.
import polib
po=polib.POFile();po.metadata={'Project-Id-Version':'0 A.D.','Language':'sv_SE','Plural-Forms':'nplurals=2; plural=(n != 1);','PO-Revision-Date':'2026-12-18 00:00+0000','Last-Translator':'Swedish review team','Language-Team':'Swedish <sv@li.org>','MIME-Version':'1.0','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit'}
for x in doc['rows']:po.append(polib.POEntry(msgctxt=x['resource_string_id'],msgid=x['source_forms'].get('other',''),msgstr=x['after_forms'].get('other','')))
po.save(str(root/'batch-3301-3350.sv.po'));(root/'batch-3301-targets.txt').write_text('\n'.join(x['after_forms'].get('other','') for x in doc['rows'])+'\n')
# Verify every live row in this batch matches the updated snapshot and remains reviewed.
read=[]
for i,r in enumerate(rows[3300:3350],3301):
 q=s.get(base+r['translation_id'],timeout=60);q.raise_for_status();a=q.json()['data']['attributes'];got=a.get('strings') or {}
 if got!=r['target'] or a.get('reviewed') is not True:raise RuntimeError(f"final live verification failed row {i}")
 read.append({'row':i,'translation_id':r['translation_id'],'live_forms':got,'target_matches_snapshot':True,'reviewed':True})
(root/'batch-3301-3350-live-verification.json').write_text(json.dumps({'project':'0 A.D.','rows_checked':50,'live_translation_matches_snapshot':50,'reviewed_true':50,'rows':read},ensure_ascii=False,indent=2)+'\n')
print('restored',len(ref),'final changes',doc['changes_proposed'],'live verified',len(read))
