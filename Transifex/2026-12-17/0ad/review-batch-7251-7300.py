import json,time
from pathlib import Path
import requests
from polib import POFile,POEntry
root=Path(__file__).parent
rows=json.loads((root/'current-rows.json').read_text())
pre=json.loads((root/'preflight-7251-7300.json').read_text())
start,end=7251,7300
replacement={7251:'Inkallade spjutmän kan inte befordras.',7252:'Ge den här stridsveteranen graden centurion.',7255:'Svärdsmän av elitgrad kan befordras till mästarcenturioner.',7261:'Liburna',7266:'Plebej',7274:'Samnitisk skärmytslare',7279:'Dahaeisk beriden bågskytt',7281:'Miliskavallerist',7292:'Tung svärdsman av romersk typ',7296:'Antiochos IV'}
notes={7251:'Conscript översätts här som inkallad; spearmen är en pluralform.',7252:'Svensk gradbeteckning skrivs med liten begynnelsebokstav.',7255:'Elite rank återges idiomatiskt som av elitgrad.',7261:'Liburna är den etablerade benämningen på den romerska biremen, inte Liburn.',7266:'I enhetsnamnet är plebeian substantiv: en plebej, inte adjektivet plebejisk.',7274:'Skirmisher betecknar en soldat, inte en skärmytsling; samnitisk är belagd svensk adjektivform.',7279:'Dahae återges med det svenska adjektivet dahaeisk; horse archer beskriver en beriden bågskytt.',7281:'Enhetsnamnet avser en person i miliskavalleriet, därför miliskavallerist.',7292:'Romanized beskriver en tung svärdsman av romersk typ; den direkta participformen blir otydlig.',7296:'Svensk namnform Antiochos används konsekvent med Antiochos III i närliggande strängar.'}
review=[]
for j,i in enumerate(range(start,end+1)):
 r=rows[i-1]; before=dict(pre[j]['live']); after=dict(before)
 if i in replacement: after['other']=replacement[i]
 review.append({'row':i,'translation_id':r['translation_id'],'source':r['source'],'target_before':before,'target_after':after,'decision':'change' if before!=after else 'keep','rationale':notes.get(i,'Källtext och svensk måltext granskades rad för rad; korrekt befintlig formulering behålls.')})
env={x.split('=',1)[0]:x.split('=',1)[1].strip().strip('"\'') for x in Path.home().joinpath('.config/l10n/transifex.env').read_text().splitlines() if '=' in x and not x.startswith('#')}
s=requests.Session();s.headers.update({'Authorization':'Bearer '+env['TRANSIFEX_TOKEN'],'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json'});base='https://rest.api.transifex.com/resource_translations/'
for x in review:
 q=s.get(base+x['translation_id'],timeout=60);q.raise_for_status();a=q.json()['data']['attributes']
 if (a.get('strings') or {})!=x['target_before']:raise RuntimeError('Live changed before patch at row '+str(x['row']))
 time.sleep(.06)
for x in review:
 if x['target_after']!=x['target_before']:
  q=s.patch(base+x['translation_id'],json={'data':{'type':'resource_translations','id':x['translation_id'],'attributes':{'strings':x['target_after'],'reviewed':True}}},timeout=60);q.raise_for_status();time.sleep(.12)
read=[]
for x in review:
 q=s.get(base+x['translation_id'],timeout=60);q.raise_for_status();a=q.json()['data']['attributes'];got=a.get('strings') or {}
 if got!=x['target_after'] or a.get('reviewed') is not True:raise RuntimeError('Readback mismatch row '+str(x['row']))
 rows[x['row']-1]['target']=got;rows[x['row']-1]['reviewed_flag']=True;read.append({'row':x['row'],'translation_id':x['translation_id'],'live_forms':got,'target_matches_review':True,'reviewed':True});time.sleep(.06)
(root/'current-rows.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
(root/'line-review-7251-7300.json').write_text(json.dumps({'project':'0 A.D.','project_id':'o:wildfire-games:p:0ad','source_order':[start,end],'rows_reviewed':50,'previous_work_check':'Compared against archived reviewed PO and project TM. Roman unit role terms checked against the official 0 A.D. Roman design document; Samnite terminology checked against SAOB.','changes_proposed':sum(x['target_after']!=x['target_before'] for x in review),'rows':review},ensure_ascii=False,indent=2)+'\n')
po=POFile();po.metadata={'Project-Id-Version':'0 A.D.','PO-Revision-Date':'2026-12-19 00:00+0000','Last-Translator':'Swedish review team','Language-Team':'Swedish <sv@li.org>','Language':'sv_SE','MIME-Version':'1.0','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit','Plural-Forms':'nplurals=2; plural=(n != 1);'}
for x in review:
 r=rows[x['row']-1];po.append(POEntry(msgctxt=x['translation_id'].split(':l:')[0],msgid=r['source'].get('other',''),msgstr=x['target_after'].get('other','')))
po.save(str(root/'batch-7251-7300.sv.po'));(root/'batch-7251-7300-targets.txt').write_text('\n'.join(e.msgstr for e in po)+'\n')
(root/'batch-7251-7300-live-verification.json').write_text(json.dumps({'project':'0 A.D.','rows_checked':50,'live_translation_matches_review':50,'reviewed_true':50,'patched_rows':[x['row'] for x in review if x['target_after']!=x['target_before']],'rows':read},ensure_ascii=False,indent=2)+'\n')
p=json.loads((root/'review-progress.json').read_text());p['rows_reviewed_line_by_line']=end;p['rows_remaining']=p['total_rows']-end
if [start,end] not in p['completed_ranges']:p['completed_ranges'].append([start,end])
n=sum(x['target_after']!=x['target_before'] for x in review);p['unique_corrections_submitted_and_readback_verified']+=n;p['api_patch_requests_including_punctuation_restore']+=n;p['reviewed_status_verified_for_changed_translations']+=n;(root/'review-progress.json').write_text(json.dumps(p,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'reviewed':50,'patched':[x['row'] for x in review if x['target_after']!=x['target_before']],'corrections':n},ensure_ascii=False))
