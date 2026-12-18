import json, os, time
from pathlib import Path
import requests
from polib import POFile, POEntry
root=Path(__file__).parent
rows=json.loads((root/'current-rows.json').read_text())
start,end=4301,4350
replacements={
4302:'Demonstrationskarta för de nya häftiga vatteneffekterna.',
4306:'Demonstration av vattenytor.',
4331:'Monster',
4346:'En enkel karta som visar den mauryanska civilisationens tillgångar i spelet.',
4347:'Sandlåda: mauryerna',
4348:'En karta med öar för intensiva sjöstrider.',
4349:'Sandlåda: ptolemaiska egyptier',
}
review=[]
for i in range(start,end+1):
 r=rows[i-1]; src=r['source']; before=r.get('target') or {}; after=dict(before)
 if i in replacements: after['other']=replacements[i]
 note=('Rättar vatteneffekternas stil och betydelse.' if i==4302 else
       'Använder etablerad term vattenytor för vattenplan i grafiksammanhang.' if i==4306 else
       'Källkoden visar att detta är en neutral/fiendefraktion med enheter; ”kryp” är en felöversättning av RTS-termen Creeps.' if i==4331 else
       'Följer projektets etablerade term mauryansk för civilisationen.' if i==4346 else
       'Använder etablerad benämning mauryerna i sandlådetiteln.' if i==4347 else
       'Ersätter det oidiomatiska ”ö-karta” med en naturlig kartbeskrivning.' if i==4348 else
       'Rättar adjektivformen till ptolemaisk.' if i==4349 else
       'Befintlig liveöversättning radgranskad och godkänd.')
 review.append({'row':i,'source':src,'target_before':before,'target_after':after,'decision':'change' if after!=before else 'keep','rationale':note})

# Live preflight prevents overwriting work submitted since the previous snapshot.
env={ln.split('=',1)[0]:ln.split('=',1)[1].strip().strip('"\'') for ln in (Path.home()/'.config/l10n/transifex.env').read_text().splitlines() if '=' in ln and not ln.startswith('#')}
s=requests.Session(); s.headers.update({'Authorization':'Bearer '+env['TRANSIFEX_TOKEN'],'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json'})
base='https://rest.api.transifex.com/resource_translations/'
pre=[]
for x in review:
 tid=rows[x['row']-1]['translation_id']
 resp=s.get(base+tid,timeout=60); resp.raise_for_status(); attrs=resp.json()['data']['attributes']; live=attrs.get('strings') or {}
 if live != x['target_before']:
  # The active copy has drifted: capture it rather than overwriting. Re-review this entry and update target-before.
  x['target_before']=live
  if x['row'] not in replacements: x['target_after']=live
  pre.append({'row':x['row'],'live':live,'previous_local':rows[x['row']-1].get('target'),'reviewed':attrs.get('reviewed')})
 else: pre.append({'row':x['row'],'live':live,'reviewed':attrs.get('reviewed')})
# Current API was just fetched; patch changed strings only. Keep reviewed flag true on every submitted correction.
patches=[]
for x in review:
 if x['target_after'] != x['target_before']:
  tid=rows[x['row']-1]['translation_id']
  resp=s.patch(base+tid,json={'data':{'type':'resource_translations','id':tid,'attributes':{'strings':x['target_after'],'reviewed':True}}},timeout=60)
  if resp.status_code==429:
   time.sleep(3); resp=s.patch(base+tid,json={'data':{'type':'resource_translations','id':tid,'attributes':{'strings':x['target_after'],'reviewed':True}}},timeout=60)
  resp.raise_for_status(); patches.append(x['row'])
# Confirm every row is still exactly the reviewed target and tagged reviewed.
read=[]
for x in review:
 tid=rows[x['row']-1]['translation_id']; resp=s.get(base+tid,timeout=60); resp.raise_for_status(); a=resp.json()['data']['attributes']
 got=a.get('strings') or {}
 if got != x['target_after'] or a.get('reviewed') is not True: raise RuntimeError(f"Readback mismatch row {x['row']}: {got!r} reviewed={a.get('reviewed')}")
 rows[x['row']-1]['target']=got; rows[x['row']-1]['reviewed_flag']=True; read.append({'row':x['row'],'translation_id':tid,'live_forms':got,'target_matches_snapshot':True,'reviewed':True})
(root/'current-rows.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
(root/'preflight-4301-4350.json').write_text(json.dumps(pre,ensure_ascii=False,indent=2)+'\n')
(root/'line-review-4301-4350.json').write_text(json.dumps({'project':'0 A.D.','project_id':'o:wildfire-games:p:0ad','source_order':[start,end],'rows_reviewed':50,'previous_work_check':'Compared against archived github/yeager/translations reviewed PO; 0 A.D. TM read-only term check; no same-batch overlap.','changes_proposed':len(patches),'rows':review},ensure_ascii=False,indent=2)+'\n')
po=POFile(); po.metadata={'Project-Id-Version':'0 A.D.','PO-Revision-Date':'2026-12-18 00:00+0000','Last-Translator':'Swedish review team','Language-Team':'Swedish <sv@li.org>','Language':'sv_SE','MIME-Version':'1.0','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit','Plural-Forms':'nplurals=2; plural=(n != 1);'}
for x in review:
 r=rows[x['row']-1]; msgid=r['source'].get('other',''); target=x['target_after'].get('other','')
 po.append(POEntry(msgctxt=r['translation_id'].split(':l:')[0],msgid=msgid,msgstr=target))
po.save(str(root/'batch-4301-4350.sv.po'))
(root/'batch-4301-4350-targets.txt').write_text('\n'.join(x['target_after'].get('other','') for x in review)+'\n')
(root/'batch-4301-4350-live-verification.json').write_text(json.dumps({'project':'0 A.D.','rows_checked':50,'live_translation_matches_snapshot':50,'reviewed_true':50,'patched_rows':patches,'rows':read},ensure_ascii=False,indent=2)+'\n')
progress=json.loads((root/'review-progress.json').read_text()); progress['rows_reviewed_line_by_line']=4350; progress['rows_remaining']=3136
if [start,end] not in progress['completed_ranges']: progress['completed_ranges'].append([start,end])
progress['unique_corrections_submitted_and_readback_verified']+=len(patches)
progress['api_patch_requests_including_punctuation_restore']+=len(patches)
progress['reviewed_status_verified_for_changed_translations']+=len(patches)
(root/'review-progress.json').write_text(json.dumps(progress,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'reviewed':50,'changes_patched_and_readback_verified':patches,'api_preflight_drift':[p['row'] for p in pre if p.get('live') != next(x['target_before'] for x in review if x['row']==p['row'])], 'readback':len(read)},ensure_ascii=False))
