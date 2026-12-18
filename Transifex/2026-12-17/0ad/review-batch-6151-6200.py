import json
from pathlib import Path
import requests
from polib import POFile, POEntry
root=Path(__file__).parent; rows=json.loads((root/'current-rows.json').read_text()); pre=json.loads((root/'preflight-6151-6200.json').read_text()); start,end=6151,6200
replacement={6151:'Skjutbana',6153:'Skjutbana',6155:'Träna kavallerister och forska fram teknologier för kavalleri.',6159:'Föd upp tamdjur för att få mat. För in djuren i inhägnaden för ett jämnt matflöde.',6161:'Skörda spannmål som mat. Varje ytterligare samlare arbetar mindre effektivt.',6167:'Ge din civilisation ära och utöka imperiet med stora landområden.',6174:'Krosskada',6175:'Skada som orsakas av kraftiga slag eller trampning, till exempel ett slag med en klubba.',6176:'Eldskada',6177:'Skada från brinnande föremål, till exempel en fackla eller en eldpil.',6178:'Huggskada',6179:'Skada från vassa föremål som skär eller hugger, till exempel svärd eller yxa.',6180:'Stickskada',6181:'Skada från spetsiga föremål, till exempel pilar eller spjut.',6183:'Skada som orsakas av gift, till exempel från ormar eller förgiftade vapen.',6192:'Så här ser en armé ut på strategikartan.',6195:'Leonidas I:s armé.',6196:'Leonidas I:s armé',6199:'Mindre grekisk stadsstat',6200:'Det här är en mindre grekisk stadsstat.'}
notes={6151:'Övningsbana för distansvapen översätts precist som skjutbana.',6153:'Samma skjutbaneetikett som Practice Range.',6155:'Kavallerister är den naturliga benämningen på träningsbara kavallerienheter.',6159:'Garrison animals syftar på att föra djuren till inhägnaden; trickle of food är ett jämnt matflöde.',6161:'Rättar den jämförande formuleringen och minskar onödig upprepning.',6167:'Gör utökningen av imperiet idiomatisk.',6174:'Skadetypen uttrycks som substantiv och samordnas med övriga typer.',6175:'Ren kraft preciseras som slag och trampning.',6176:'Samma substantivform som de övriga skadetyperna.',6177:'Undviker det engelskpåverkade objekt och skiljer eldpil från ett föremål som bara brinner.',6178:'Skadetypen uttrycks som substantiv.',6179:'Naturlig definition av huggskada.',6180:'Skadetypen uttrycks med etablerad svensk term.',6181:'Kort och tydlig definition av stickskada.',6183:'Gift är skadeorsaken; ormar och förgiftade vapen är exemplen.',6192:'Återger Strat Map som strategikartan.',6195:'Svensk namngivning med romersk siffra och korrekt genitiv.',6196:'Svensk namngivning med romersk siffra och korrekt genitiv.',6199:'Polis är en stadsstat; minor betyder mindre, inte liten.',6200:'Samma stadsstatsterminologi som etiketten.'}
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
(root/'current-rows.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n'); (root/'line-review-6151-6200.json').write_text(json.dumps({'project':'0 A.D.','project_id':'o:wildfire-games:p:0ad','source_order':[start,end],'rows_reviewed':50,'previous_work_check':'Compared against archived reviewed PO and 0 A.D. root TM read-only; found several old damage labels that needed more accurate Swedish; no overlap.','changes_proposed':sum(x['target_after']!=x['target_before'] for x in review),'rows':review},ensure_ascii=False,indent=2)+'\n')
po=POFile(); po.metadata={'Project-Id-Version':'0 A.D.','PO-Revision-Date':'2026-12-18 00:00+0000','Last-Translator':'Swedish review team','Language-Team':'Swedish <sv@li.org>','Language':'sv_SE','MIME-Version':'1.0','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit','Plural-Forms':'nplurals=2; plural=(n != 1);'}
for x in review:
 r=rows[x['row']-1]; po.append(POEntry(msgctxt=r['translation_id'].split(':l:')[0],msgid=r['source'].get('other',''),msgstr=x['target_after'].get('other','')))
po.save(str(root/'batch-6151-6200.sv.po')); (root/'batch-6151-6200-targets.txt').write_text('\n'.join(x['target_after'].get('other','') for x in review)+'\n')
(root/'batch-6151-6200-live-verification.json').write_text(json.dumps({'project':'0 A.D.','rows_checked':50,'live_translation_matches_snapshot':50,'reviewed_true':50,'patched_rows':[x['row'] for x in review if x['target_after']!=x['target_before']],'rows':read},ensure_ascii=False,indent=2)+'\n')
p=json.loads((root/'review-progress.json').read_text()); p['rows_reviewed_line_by_line']=end; p['rows_remaining']=p['total_rows']-end
if [start,end] not in p['completed_ranges']: p['completed_ranges'].append([start,end])
n=sum(x['target_after']!=x['target_before'] for x in review); p['unique_corrections_submitted_and_readback_verified']+=n; p['api_patch_requests_including_punctuation_restore']+=n; p['reviewed_status_verified_for_changed_translations']+=n; (root/'review-progress.json').write_text(json.dumps(p,ensure_ascii=False,indent=2)+'\n'); print(json.dumps({'reviewed':50,'patched':[x['row'] for x in review if x['target_after']!=x['target_before']],'corrections':n},ensure_ascii=False))
