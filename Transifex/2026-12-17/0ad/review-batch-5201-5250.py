import json
from pathlib import Path
import requests
from polib import POFile, POEntry
root=Path(__file__).parent
rows=json.loads((root/'current-rows.json').read_text())
start,end=5201,5250
replacement={5202:'Mauryadynastin byggde stadsmurarna av trä, en riklig naturresurs i Indien.',5204:'Soltorkat lertegel',5211:'Det seleukidiska riket låg i en mycket bördig region med näringsrik jord. Gårdarna blev billigare och gick snabbare att bygga.',5217:'Alla byggnader: +20 % hälsa.',5219:'Ministrar: −50 % träningstid.',5224:'Kartagerna anlade många handelscentrum som kolonier och kom till slut att härska över 300 städer och samhällen bara i Nordafrika.',5227:'Offer var vanligt förekommande i antiken, vare sig syftet var att blidka gudarna, avvärja naturkatastrofer eller förbättra skördarna.',5243:'Handlare och skepp: +20 % synradie.'}
notes={5202:'Förtydligar att muren byggdes av Mauryadynastin och behåller den rikliga förekomsten av trä.',5204:'Återger mud bricks som lertegel i teknikens namn.',5211:'Tar bort upprepningen av bördig och återger produktiva jordar naturligt.',5217:'Följer projektets etikettformat med kolon.',5219:'Följer projektets etikettformat med kolon.',5224:'Återställer både towns och alone i källans geografiska omfattning.',5227:'Gör pluralen idiomatisk utan att byta offer mot ritualer.',5243:'Använder konsekvent svensk spelterm synradie.'}
review=[]
for i in range(start,end+1):
 r=rows[i-1]; before=dict(r.get('target') or {}); after=dict(before)
 if i in replacement: after['other']=replacement[i]
 review.append({'row':i,'source':r['source'],'target_before':before,'target_after':after,'decision':'change' if before!=after else 'keep','rationale':notes.get(i,'Befintlig liveöversättning radgranskad och godkänd.')})
env={x.split('=',1)[0]:x.split('=',1)[1].strip().strip('"\'') for x in Path.home().joinpath('.config/l10n/transifex.env').read_text().splitlines() if '=' in x and not x.startswith('#')}
s=requests.Session(); s.headers.update({'Authorization':'Bearer '+env['TRANSIFEX_TOKEN'],'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json'}); base='https://rest.api.transifex.com/resource_translations/'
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
(root/'current-rows.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
(root/'line-review-5201-5250.json').write_text(json.dumps({'project':'0 A.D.','project_id':'o:wildfire-games:p:0ad','source_order':[start,end],'rows_reviewed':50,'previous_work_check':'Compared against archived reviewed PO and 0 A.D. root TM read-only; no overlap.','changes_proposed':len(replacement),'rows':review},ensure_ascii=False,indent=2)+'\n')
po=POFile(); po.metadata={'Project-Id-Version':'0 A.D.','PO-Revision-Date':'2026-12-18 00:00+0000','Last-Translator':'Swedish review team','Language-Team':'Swedish <sv@li.org>','Language':'sv_SE','MIME-Version':'1.0','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit','Plural-Forms':'nplurals=2; plural=(n != 1);'}
for x in review:
 r=rows[x['row']-1]; po.append(POEntry(msgctxt=r['translation_id'].split(':l:')[0],msgid=r['source'].get('other',''),msgstr=x['target_after'].get('other','')))
po.save(str(root/'batch-5201-5250.sv.po')); (root/'batch-5201-5250-targets.txt').write_text('\n'.join(x['target_after'].get('other','') for x in review)+'\n')
(root/'batch-5201-5250-live-verification.json').write_text(json.dumps({'project':'0 A.D.','rows_checked':50,'live_translation_matches_snapshot':50,'reviewed_true':50,'patched_rows':list(replacement),'rows':read},ensure_ascii=False,indent=2)+'\n')
p=json.loads((root/'review-progress.json').read_text()); p['rows_reviewed_line_by_line']=end; p['rows_remaining']=p['total_rows']-end
if [start,end] not in p['completed_ranges']: p['completed_ranges'].append([start,end])
p['unique_corrections_submitted_and_readback_verified']+=len(replacement); p['api_patch_requests_including_punctuation_restore']+=len(replacement); p['reviewed_status_verified_for_changed_translations']+=len(replacement)
(root/'review-progress.json').write_text(json.dumps(p,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'rows_reviewed':50,'patched':list(replacement),'correction_count':len(replacement),'verified':len(read)},ensure_ascii=False))
