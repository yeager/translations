import json, re
from pathlib import Path
import polib, requests
root=Path(__file__).parent
rows=json.loads((root/'current-rows.json').read_text()); review=[]; changes=[]
fixes={
1218:('Välj en varutyp genom att klicka på den. Ändra sedan de andra varutypernas andelar med pilarna. Du kan också trycka på %(hotkey)s medan en varutyp är vald för att ställa in dess andel på 100%%.','Rewrites the long sentence for clarity and preserves the hotkey and escaped percent token.'),
1219:('Välj först resursen du vill sälja i den övre raden. Varje gång du trycker på en knapp i den nedre raden säljs %(quantity)s av resursen i den övre raden mot den visade mängden av resursen i den nedre. Håll %(hotkey)s nedtryckt för att tillfälligt multiplicera den handlade mängden med %(multiplier)s.','Clarifies the exchange direction and that the multiplier applies to the traded quantity.'),
1223:({'one':'%(numberOfLandTraders)s inaktiv','other':'%(numberOfLandTraders)s inaktiva'},'Both source plural categories say only “inactive”, so the predicate-style “är” in the plural target is extraneous; the count is conveyed by the placeholder.'),
1224:({'one':'%(numberOfLandTraders)s landhandlare inaktiv','other':'%(numberOfLandTraders)s landhandlare inaktiva'},'Uses one gender-neutral Swedish compound noun in both categories; avoids the dated, awkward “landhandelsman/landhandelsmän”.'),
1225:({'one':'%(numberGarrisoned)s inhyst på ett handelsfartyg','other':'%(numberGarrisoned)s inhysta på ett handelsfartyg'},'Corrects adjective agreement and uses a natural Swedish term for a merchant ship.'),
1226:({'one':'Det finns %(numberGarrisoned)s landhandlare inhyst på ett handelsfartyg','other':'Det finns %(numberGarrisoned)s landhandlare inhysta på ett handelsfartyg'},'Corrects plural word choice, adjective agreement and ship terminology.'),
1235:({'one':'Det finns %(numberTrading)s aktivt handelsfartyg','other':'Det finns %(numberTrading)s aktiva handelsfartyg'},'Uses neutral “handelsfartyg” and corrects the plural adjective ending.'),
1236:({'one':'%(numberOfShipTraders)s inaktivt','other':'%(numberOfShipTraders)s inaktiva'},'Both are consistent short forms; count and referent are provided by the surrounding UI.'),
1237:({'one':'%(numberOfShipTraders)s inaktivt handelsfartyg','other':'%(numberOfShipTraders)s inaktiva handelsfartyg'},'Uses consistent ship terminology and corrects plural agreement.'),
}
for i,r in enumerate(rows[1200:1250],1201):
 src=r['source']; before=r['target']; aft=before.copy(); rationale='Radgranskad mot källtext, tidigare arbete i github/yeager/translations och svensk TM; översättning, grammatik, terminologi, platshållare och interpunktion kontrollerade.'
 if i in fixes:
  value,why=fixes[i]
  if isinstance(value,dict): aft=value
  else: aft={'other':value}
  rationale=why
 item={'row':i,'resource':r['resource'],'resource_string_id':r['resource_string_id'],'translation_id':r['translation_id'],'source_forms':src,'before_forms':before,'after_forms':aft,'decision':'change' if aft!=before else 'keep','rationale':rationale,'previous_work_check':'Compared against github/yeager/translations/0AD/0ad-ingame-sv-reviewed-20261011.po and existing 0 A.D. root TMX.'}
 review.append(item)
 if aft!=before: changes.append(item)
# Persist proposed row-by-row evidence and PO before API writes.
(root/'line-review-1201-1250.json').write_text(json.dumps({'project':'0 A.D.','project_id':'o:wildfire-games:p:0ad','source_order':[1201,1250],'rows_reviewed':50,'previous_work_check':'Checked github/yeager/translations; rows overlap the reviewed 0AD in-game PO and earlier 0 A.D. TM entries.','changes_proposed':len(changes),'rows':review},ensure_ascii=False,indent=2)+'\n')
po=polib.POFile(); po.metadata={'Project-Id-Version':'0 A.D.','Language':'sv_SE','Plural-Forms':'nplurals=2; plural=(n != 1);','PO-Revision-Date':'2026-12-17 00:00+0000','Last-Translator':'Swedish review team','Language-Team':'Swedish <sv@li.org>','MIME-Version':'1.0','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit'}
for x in review:
 s=x['source_forms']; a=x['after_forms']; plural='one' in s
 e=polib.POEntry(msgctxt=x['resource_string_id'],msgid=s.get('one','') if plural else s.get('other',''),msgstr='' if plural else a.get('other',''),msgid_plural=s.get('other','') if plural else None,msgstr_plural={0:a.get('one',''),1:a.get('other','')} if plural else {})
 if '%' in str(s): e.flags.append('python-format')
 po.append(e)
po.save(str(root/'batch-1201-1250.sv.po'))
# Guard API writes against stale snapshot; then patch all corrections and read each back.
env={ln.split('=',1)[0]:ln.split('=',1)[1].strip().strip('"\'') for ln in (Path.home()/'.config/l10n/transifex.env').read_text().splitlines() if '=' in ln and not ln.startswith('#')}
s=requests.Session(); s.headers.update({'Authorization':'Bearer '+env['TRANSIFEX_TOKEN'],'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json'})
base='https://rest.api.transifex.com/resource_translations/'
for x in changes:
 u=base+x['translation_id']; g=s.get(u,timeout=60); g.raise_for_status(); attrs=g.json()['data']['attributes']; live=attrs.get('strings') or {}
 if live!=x['before_forms']: raise RuntimeError(f"Snapshot conflict at {x['row']}: {live!r}")
read=[]; patches=0
for x in changes:
 u=base+x['translation_id']; p=s.patch(u,json={'data':{'type':'resource_translations','id':x['translation_id'],'attributes':{'strings':x['after_forms'],'reviewed':True}}},timeout=60); p.raise_for_status(); patches+=1
 g=s.get(u,timeout=60); g.raise_for_status(); a=g.json()['data']['attributes']; got=a.get('strings') or {}
 if got!=x['after_forms'] or a.get('reviewed') is not True: raise RuntimeError(f"Readback mismatch {x['row']}: {got!r}")
 rows[x['row']-1]['target']=got; rows[x['row']-1]['reviewed_flag']=True
 read.append({'row':x['row'],'translation_id':x['translation_id'],'before_forms':x['before_forms'],'after_forms':x['after_forms'],'readback_forms':got,'verified':True,'reviewed_status_readback_verified':True,'rationale':x['rationale']})
(root/'current-rows.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
(root/'line-review-1201-1250-readback.json').write_text(json.dumps({'project_id':'o:wildfire-games:p:0ad','rows_read_back':len(read),'patches_sent':patches,'verified':len(read),'reviewed_status_verified':len(read),'changes':read},ensure_ascii=False,indent=2)+'\n')
targets=[v for x in review for v in x['after_forms'].values()]
(root/'batch-1201-targets.txt').write_text('\n'.join(targets)+'\n')
print(json.dumps({'rows_reviewed':50,'changes':len(changes),'patches_sent':patches,'readback_verified':len(read),'reviewed_status_verified':len(read)},ensure_ascii=False))
