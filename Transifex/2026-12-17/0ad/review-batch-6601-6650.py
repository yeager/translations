import json
from pathlib import Path
import requests
from polib import POFile, POEntry
root=Path(__file__).parent; rows=json.loads((root/'current-rows.json').read_text()); pre=json.loads((root/'preflight-6601-6650.json').read_text()); start,end=6601,6650
replacement={6604:'Mästartrumpetare till fots',6612:'Döda för att få kött till mat.',6613:'Döda för att snabbt få kött till mat.',6614:'Slakta för att få mat.',6618:'Beriden hjälteyxkämpe',6621:'Beriden hjältestridsklubbsoldat',6627:'Hjälteyxkämpe',6628:'Hjältearmborstskytt till fots',6629:'Hjältespjutkastare till fots',6630:'Hjältestridsklubbsoldat till fots',6632:'Effektivitet: 3× mot kavalleri.',6637:'Stridsklubbsoldat till fots',6638:'Armborstskytt till fots',6639:'Spjutkastare till fots',6645:'Effektivitet: 3× mot skepp och byggnader. Kan inte ta ombord enheter och kan inte repareras efter att den tänts. Stark mot murbräckeskepp.',6648:'Fyll på bränsle för att få brandskeppet att flamma upp och orsaka skada i ett område.'}
notes={6604:'Infanteri tydliggörs som till fots.',6612:'Undviker den bokstavliga och oidiomatiska insamlingen av kött.',6613:'Quick food betyder att snabbt få mat, inte snabbmat.',6614:'Källans dubbla döda/slakta förenklas till korrekt slakta.',6618:'Yxman byts mot idiomatiskt yxkämpe.',6621:'Rättar hjälteklubbman och följer den etablerade stridsklubbstermen.',6627:'Yxbärare är en calque; hjälteyxkämpe är idiomatiskt.',6628:'Rättar parentesen till naturlig svensk enhetstyp.',6629:'Samma tydliga fotstridande term som armborstskytt.',6630:'Rättar hjälteklubbman och anger att enheten strider till fots.',6632:'Tydliggör multiplikatorns effekt.',6637:'Klubbman är en falsk vän; stridsklubbsoldat till fots är tydligt.',6638:'Infanteriarmborstskytt ersätts med idiomatisk svensk fras.',6639:'Infanterispjutkastare ersätts med idiomatisk svensk fras.',6645:'Rättar skadeeffekt och ersätter bräckskepp med begriplig murbräckeskeppsterm.',6648:'Flamma upp och skada i ett område beskriver area damage idiomatiskt.'}
review=[]
for j,i in enumerate(range(start,end+1)):
 r=rows[i-1]; before=dict(pre[j]['live']); after=dict(before)
 if i in replacement: after['other']=replacement[i]
 review.append({'row':i,'source':r['source'],'target_before':before,'target_after':after,'decision':'change' if before!=after else 'keep','rationale':notes.get(i,'Befintlig liveöversättning radgranskad och godkänd.')})
env={x.split('=',1)[0]:x.split('=',1)[1].strip().strip('"\'') for x in Path.home().joinpath('.config/l10n/transifex.env').read_text().splitlines() if '=' in x and not x.startswith('#')}; s=requests.Session(); s.headers.update({'Authorization':'Bearer '+env['TRANSIFEX_TOKEN'],'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json'}); base='https://rest.api.transifex.com/resource_translations/'
for x in review:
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
(root/'current-rows.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n'); (root/'line-review-6601-6650.json').write_text(json.dumps({'project':'0 A.D.','project_id':'o:wildfire-games:p:0ad','source_order':[start,end],'rows_reviewed':50,'previous_work_check':'Compared against archived reviewed PO and 0 A.D. root TM read-only; unit terminology cross-checked against the preceding batch.','changes_proposed':sum(x['target_after']!=x['target_before'] for x in review),'rows':review},ensure_ascii=False,indent=2)+'\n')
po=POFile(); po.metadata={'Project-Id-Version':'0 A.D.','PO-Revision-Date':'2026-12-18 00:00+0000','Last-Translator':'Swedish review team','Language-Team':'Swedish <sv@li.org>','Language':'sv_SE','MIME-Version':'1.0','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit','Plural-Forms':'nplurals=2; plural=(n != 1);'}
for x in review:
 r=rows[x['row']-1]; po.append(POEntry(msgctxt=r['translation_id'].split(':l:')[0],msgid=r['source'].get('other',''),msgstr=x['target_after'].get('other','')))
po.save(str(root/'batch-6601-6650.sv.po')); (root/'batch-6601-6650-targets.txt').write_text('\n'.join(x['target_after'].get('other','') for x in review)+'\n')
(root/'batch-6601-6650-live-verification.json').write_text(json.dumps({'project':'0 A.D.','rows_checked':50,'live_translation_matches_snapshot':50,'reviewed_true':50,'patched_rows':[x['row'] for x in review if x['target_after']!=x['target_before']],'rows':read},ensure_ascii=False,indent=2)+'\n')
p=json.loads((root/'review-progress.json').read_text()); p['rows_reviewed_line_by_line']=end; p['rows_remaining']=p['total_rows']-end
if [start,end] not in p['completed_ranges']: p['completed_ranges'].append([start,end])
n=sum(x['target_after']!=x['target_before'] for x in review); p['unique_corrections_submitted_and_readback_verified']+=n; p['api_patch_requests_including_punctuation_restore']+=n; p['reviewed_status_verified_for_changed_translations']+=n; (root/'review-progress.json').write_text(json.dumps(p,ensure_ascii=False,indent=2)+'\n'); print(json.dumps({'reviewed':50,'patched':[x['row'] for x in review if x['target_after']!=x['target_before']],'corrections':n},ensure_ascii=False))
