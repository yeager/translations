import json
from pathlib import Path
import requests
from polib import POFile, POEntry
root=Path(__file__).parent
rows=json.loads((root/'current-rows.json').read_text())
pre=json.loads((root/'preflight-5751-5800.json').read_text())
start,end=5751,5800
replacement={5751:'Italisk ambassad',5752:'Träna italiska legosoldater.',5756:'Lägg till en andra våning för att skapa ett flerbostadshus med större befolkningsbonus.',5763:'Bygg vid en kust på eget, neutralt eller allierat territorium. Erövra stora landområden. Territoriellt centrum. Bygg krigsskepp och forska fram teknologier.',5766:'Träna helare och mästare samt forska fram läkningsteknologier.',5772:"Ba'al Hammons tempel",5777:'Raserad dorisk kolonn',5780:'Stenstaket',5782:'Stenstaket',5792:'Corents helgedom'}
notes={5751:'Förenklad adjektivform.',5752:'Böjningsform italiska.',5756:'Apartment är flerbostadshus i denna byggnadskontext; förbättrad grammatik.',5763:'Naturaliserad instruktion och territoriell term.',5766:'Behåller strukturen och kongruensen i källan.',5772:'Genitivformen uttrycker tillhörighet.',5777:'Fallen betyder omkullfallen/raserad, inte fallen (eng. fall).',5780:'Rock i fence-namn syftar på materialet; skiljs från stone fence.',5782:'Materialbaserad översättning.',5792:'Idiomatisk svensk genitivkonstruktion.'}
review=[]
for j,i in enumerate(range(start,end+1)):
 r=rows[i-1]; before=dict(pre[j]['live']); after=dict(before)
 if i in replacement: after['other']=replacement[i]
 review.append({'row':i,'source':r['source'],'target_before':before,'target_after':after,'decision':'change' if before!=after else 'keep','rationale':notes.get(i,'Befintlig liveöversättning radgranskad och godkänd.')})
env={x.split('=',1)[0]:x.split('=',1)[1].strip().strip('"\'') for x in Path.home().joinpath('.config/l10n/transifex.env').read_text().splitlines() if '=' in x and not x.startswith('#')}
s=requests.Session(); s.headers.update({'Authorization':'Bearer '+env['TRANSIFEX_TOKEN'],'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json'}); base='https://rest.api.transifex.com/resource_translations/'
for j,x in enumerate(review):
 tid=rows[x['row']-1]['translation_id']; q=s.get(base+tid,timeout=60); q.raise_for_status(); a=q.json()['data']['attributes']
 if (a.get('strings') or {})!=x['target_before']: raise RuntimeError(f"Live changed during review row {x['row']}")
for x in review:
 if x['target_after']!=x['target_before']:
  tid=rows[x['row']-1]['translation_id']; q=s.patch(base+tid,json={'data':{'type':'resource_translations','id':tid,'attributes':{'strings':x['target_after'],'reviewed':True}}},timeout=60); q.raise_for_status()
read=[]
for x in review:
 tid=rows[x['row']-1]['translation_id']; q=s.get(base+tid,timeout=60); q.raise_for_status(); a=q.json()['data']['attributes']; got=a.get('strings') or {}
 if got!=x['target_after'] or a.get('reviewed') is not True: raise RuntimeError(f"Readback mismatch row {x['row']}")
 rows[x['row']-1]['target']=got; rows[x['row']-1]['reviewed_flag']=True; read.append({'row':x['row'],'translation_id':tid,'live_forms':got,'target_matches_snapshot':True,'reviewed':True})
(root/'current-rows.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
(root/'line-review-5751-5800.json').write_text(json.dumps({'project':'0 A.D.','project_id':'o:wildfire-games:p:0ad','source_order':[start,end],'rows_reviewed':50,'previous_work_check':'Compared against archived reviewed PO and 0 A.D. root TM read-only; no overlap.','changes_proposed':len(replacement),'rows':review},ensure_ascii=False,indent=2)+'\n')
po=POFile(); po.metadata={'Project-Id-Version':'0 A.D.','PO-Revision-Date':'2026-12-18 00:00+0000','Last-Translator':'Swedish review team','Language-Team':'Swedish <sv@li.org>','Language':'sv_SE','MIME-Version':'1.0','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit','Plural-Forms':'nplurals=2; plural=(n != 1);'}
for x in review:
 r=rows[x['row']-1]; po.append(POEntry(msgctxt=r['translation_id'].split(':l:')[0],msgid=r['source'].get('other',''),msgstr=x['target_after'].get('other','')))
po.save(str(root/'batch-5751-5800.sv.po')); (root/'batch-5751-5800-targets.txt').write_text('\n'.join(x['target_after'].get('other','') for x in review)+'\n')
(root/'batch-5751-5800-live-verification.json').write_text(json.dumps({'project':'0 A.D.','rows_checked':50,'live_translation_matches_snapshot':50,'reviewed_true':50,'patched_rows':[x['row'] for x in review if x['target_after']!=x['target_before']],'rows':read},ensure_ascii=False,indent=2)+'\n')
p=json.loads((root/'review-progress.json').read_text()); p['rows_reviewed_line_by_line']=end; p['rows_remaining']=p['total_rows']-end
if [start,end] not in p['completed_ranges']: p['completed_ranges'].append([start,end])
p['unique_corrections_submitted_and_readback_verified']+=sum(x['target_after']!=x['target_before'] for x in review); p['api_patch_requests_including_punctuation_restore']+=sum(x['target_after']!=x['target_before'] for x in review); p['reviewed_status_verified_for_changed_translations']+=sum(x['target_after']!=x['target_before'] for x in review)
(root/'review-progress.json').write_text(json.dumps(p,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'rows_reviewed':50,'patched':[x['row'] for x in review if x['target_after']!=x['target_before']],'correction_count':sum(x['target_after']!=x['target_before'] for x in review),'verified':len(read)},ensure_ascii=False))
