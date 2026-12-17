import json,time,requests,polib
from pathlib import Path
root=Path(__file__).parent
rows=json.loads((root/'current-rows.json').read_text())
fixes={12:'Lezginska',14:'Tredelad',19:'&Efter antal kopior',26:'Redigeraren körs!',41:'Fel vid filpositionering.',42:'Liggande',44:'Visa styrtecken i texten',47:'Färgremsor',48:'Romani'}
reasons={
12:'Lezgi är språkets/folkets engelska namn; svensk språkbenämning är lezginska.',
14:'I Scribus syftar 3-Fold på en tredelad sidlayout; 3-vik är en oidiomatisk direktöversättning.',
19:'Alternativet är en flik för att ange antal kopior; ”efter antal kopior” återger indelningsgrunden utan det vaga ”baserat på”.',
26:'Lägger till bestämd form på redigeraren; det är ett statusmeddelande om att den körs.',
41:'File seek är filpositionering, inte filsökning.',
42:'I dokumentinställningarna anger Landscape sidans orientering: liggande.',
44:'Tydliggör att det är styrtecken i texten som visas.',
47:'Color Bars är färgremsor/tryckkontrollremsor i PDF-förtryck, inte färgmärken.',
48:'Uppdaterar det äldre engelska språk-/folknamnet Romany till den svenska språkbenämningen Romani.'}
explains={30:'Behålls enligt tidigare Scribus-radgranskning (14 nov): ”Brett mellanslag”. Den befintliga termen följs; ingen dubbeländring görs.'}
env={l.split('=',1)[0]:l.split('=',1)[1].strip().strip('"\'') for l in (Path.home()/'.config/l10n/transifex.env').read_text().splitlines() if '=' in l and not l.startswith('#')}
s=requests.Session();s.headers.update({'Authorization':'Bearer '+env['TRANSIFEX_TOKEN'],'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json'})
review=[];changed=[]
for i,r in enumerate(rows[:50],1):
 src=r['source_forms'];before=r['target_forms'];after=dict(before)
 if i in fixes:after['other']=fixes[i]
 x={'row':i,'resource':r['resource'],'context':r.get('context',''),'resource_string_id':r['resource_string_id'],'translation_id':r['translation_id'],'source_forms':src,'before_forms':before,'after_forms':after,'decision':'change' if after!=before else 'keep','rationale':reasons.get(i,explains.get(i,'Radgranskad mot källtext, UI-kontext, tidigare svensk Scribus-PO och befintliga ändringsarkiv.')),'previous_work_check':'Compared against GitHub yeager/translations Transifex/2026-12-15/scribus snapshot and readbacks; this ID was not previously changed in that selected-row pass. Earlier local Scribus review artifacts were checked for approved terminology.'}
 review.append(x)
 if after!=before:changed.append(x)
for x in review:
 u='https://rest.api.transifex.com/resource_translations/'+x['translation_id']
 for n in range(6):
  try:
   g=s.get(u,timeout=45);g.raise_for_status();a=g.json()['data']['attributes'];live=a.get('strings') or {}
   if live!=x['before_forms'] and live!=x['after_forms']:raise RuntimeError('snapshot conflict at row '+str(x['row']))
   if live!=x['after_forms']:
    p=s.patch(u,json={'data':{'type':'resource_translations','id':x['translation_id'],'attributes':{'strings':x['after_forms']}}},timeout=45);p.raise_for_status()
   g=s.get(u,timeout=45);g.raise_for_status();a=g.json()['data']['attributes']
   if (a.get('strings') or {})!=x['after_forms']:raise RuntimeError('readback mismatch at row '+str(x['row']))
   rows[x['row']-1]['target_forms']=a.get('strings') or {};rows[x['row']-1]['reviewed_flag']=a.get('reviewed');x['readback_verified']=True;x['transifex_reviewed_flag']=a.get('reviewed');break
  except requests.RequestException:
   if n==5:raise
   time.sleep(2**n)
(root/'current-rows.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
(root/'line-review-0001-0050.json').write_text(json.dumps({'project':'Scribus','project_id':'o:scribus:p:scribus','resource':'o:scribus:p:scribus:r:scribus','language':'sv','source_order':[1,50],'rows_reviewed':50,'previous_work_check':'No overlap with the Dec 15 selected-row readbacks. Prior Scribus batch 2 term choices were respected.','changes_submitted':len(changed),'transifex_readback_verified':50,'transifex_reviewed_flag':'The authenticated account is a translator; it cannot set formal reviewer status. Existing false flags were not altered.','rows':review},ensure_ascii=False,indent=2)+'\n')
po=polib.POFile();po.metadata={'Project-Id-Version':'Scribus','Language':'sv_SE','Plural-Forms':'nplurals=2; plural=(n != 1);','PO-Revision-Date':'2026-12-17 00:00+0000','Last-Translator':'Swedish review team','Language-Team':'Swedish <sv@li.org>','MIME-Version':'1.0','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit'}
for x in review:po.append(polib.POEntry(msgctxt=x['resource_string_id']+'|'+x['context'],msgid=x['source_forms'].get('other',''),msgstr=x['after_forms'].get('other','')))
po.save(str(root/'batch-0001-0050.sv.po'))
print(json.dumps({'rows_reviewed':50,'changes_submitted':len(changed),'readback_verified':50}))
