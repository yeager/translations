import json
from pathlib import Path
import requests
from polib import POFile, POEntry
root=Path(__file__).parent
rows=json.loads((root/'current-rows.json').read_text())
start,end=4951,5000
replacement={4951:'Jag tänker fortsätta kriget trots dina upprepade fredsförslag, %(_player_)s!',4962:'%(_player_)s, skicka snart en del av tributen på %(_amount_)s %(_resource_)s, annars avbryter jag förhandlingarna.',4963:'Jag tänker inte sluta en neutralitetspakt med dig, %(_player_)s.',4967:'%(_player_)s, jag accepterar ditt förslag om neutralitet. Jag hoppas att det gynnar båda våra civilisationer.',4970:'%(_player_)s, jag accepterar inte ditt neutralitetsförslag om du inte snart betalar tribut till mig på %(_amount_)s %(_resource_)s.',4974:'%(_player_)s, jag vill föreslå en neutralitetspakt mellan våra civilisationer. Om du går med på neutralitet gör jag detsamma.',4975:'%(_player_)s, det skulle gynna oss båda att förhandla om en neutralitetspakt. Jag går med på neutralitet om du gör detsamma.',4978:'Mina arméer besegrades när de försvarade mitt imperium. Hedra vår allians och skicka förstärkningar!',4979:'Mina arméer är svaga och utmattade. Min civilisation är beroende av vår allians. Skicka hjälp!',4988:'%(name)s kan inte byggas i terräng där byggande inte är tillåtet',4990:'eget, ej sammanhängande',4992:'allierat, ej sammanhängande'}
notes={4951:'Återger att spelaren fortsätter välja krig i stället för fred.',4962:'Gör uppmaningen idiomatisk och skiljer följdsatsen med komma.',4963:'Uttrycker avvisande av att sluta en neutralitetspakt.',4967:'Gör önskan om nytta idiomatisk och mindre arkaisk.',4970:'Återger tribute som betalning till motparten.',4974:'Gör neutralitetsförslaget och villkoret tydliga.',4975:'Förtydligar att båda behöver gå med på neutralitet.',4978:'Återger failed i försvarssammanhang som besegrades.',4979:'Tar bort det onaturliga snälla som direkt motsvarighet till please.',4988:'Förklarar invalid terrain funktionellt på svenska.',4990:'Behåller gemen enligt källsträngens etikettform.',4992:'Behåller gemen enligt källsträngens etikettform.'}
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
(root/'line-review-4951-5000.json').write_text(json.dumps({'project':'0 A.D.','project_id':'o:wildfire-games:p:0ad','source_order':[start,end],'rows_reviewed':50,'previous_work_check':'Compared against archived reviewed PO and 0 A.D. root TM read-only; no overlap.','changes_proposed':len(replacement),'rows':review},ensure_ascii=False,indent=2)+'\n')
po=POFile(); po.metadata={'Project-Id-Version':'0 A.D.','PO-Revision-Date':'2026-12-18 00:00+0000','Last-Translator':'Swedish review team','Language-Team':'Swedish <sv@li.org>','Language':'sv_SE','MIME-Version':'1.0','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit','Plural-Forms':'nplurals=2; plural=(n != 1);'}
for x in review:
 r=rows[x['row']-1]; po.append(POEntry(msgctxt=r['translation_id'].split(':l:')[0],msgid=r['source'].get('other',''),msgstr=x['target_after'].get('other','')))
po.save(str(root/'batch-4951-5000.sv.po')); (root/'batch-4951-5000-targets.txt').write_text('\n'.join(x['target_after'].get('other','') for x in review)+'\n')
(root/'batch-4951-5000-live-verification.json').write_text(json.dumps({'project':'0 A.D.','rows_checked':50,'live_translation_matches_snapshot':50,'reviewed_true':50,'patched_rows':list(replacement),'rows':read},ensure_ascii=False,indent=2)+'\n')
p=json.loads((root/'review-progress.json').read_text()); p['rows_reviewed_line_by_line']=end; p['rows_remaining']=p['total_rows']-end
if [start,end] not in p['completed_ranges']: p['completed_ranges'].append([start,end])
p['unique_corrections_submitted_and_readback_verified']+=len(replacement); p['api_patch_requests_including_punctuation_restore']+=len(replacement); p['reviewed_status_verified_for_changed_translations']+=len(replacement)
(root/'review-progress.json').write_text(json.dumps(p,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'rows_reviewed':50,'patched':list(replacement),'correction_count':len(replacement),'verified':len(read)},ensure_ascii=False))
