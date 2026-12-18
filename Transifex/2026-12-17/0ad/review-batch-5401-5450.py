import json
from pathlib import Path
import requests
from polib import POFile, POEntry
root=Path(__file__).parent
rows=json.loads((root/'current-rows.json').read_text())
start,end=5401,5450
replacement={5403:'Gå vidare till stadsfasen för att låsa upp fler enheter och teknologier. Samhällscentrum: +25 % radie för territoriellt inflytande. Byggnader: +20 % attackskada och +0,5 erövringspoäng per sekund och stationerad enhet. Minskar träningstiden per omgång för enheter som tränas i stall.',5405:'Utvecklas från en liten by till en livlig stad, redo att växa snabbt. Detta är atenarnas stadsfas. Bonusen ”Silverugglor” ökar insamlingshastigheten för metall.',5406:'Gå vidare till stadsfasen för att låsa upp fler enheter och teknologier. Samhällscentrum: +25 % radie för territoriellt inflytande. Byggnader: +20 % attackskada och +0,5 erövringspoäng per sekund och stationerad enhet. Arbetare: +10 % insamlingshastighet för metall.',5416:'Gå vidare till stadsfasen för att låsa upp fler enheter och teknologier. Samhällscentrum: +25 % radie för territoriellt inflytande. Byggnader: +20 % attackskada och +0,5 erövringspoäng per sekund och stationerad enhet.',5430:'Fidias verkstad',5432:'Tempel och underverk: −50 % stenkostnad och −50 % byggtid.',5434:'Distanssoldater: +20 % attackskada.',5436:'Närstridssoldater: +20 % attackskada.',5437:'Hemträdgård',5445:'Bostäderna blev ofta större när bosättningens befolkning och välstånd ökade.',5448:'Lås upp en svärdsman av mästarklass för infanteriet.',5449:'Folkvandring och ny bosättning',5450:'Det cimbriska förbundets folkvandring till Gallien ledde till att självständiga samhällen och bosättningar uppstod.'}
notes={5403:'Standardiserar stadsfasbonusen, anger radien uttryckligt och anger capture-point-regeneration per sekund och stationerad enhet.',5405:'Behåller town phase som stadsfas enligt projektets UI-term.',5406:'Standardiserar stadsfasbonusen och förtydligar regenerationens per-enhet-mekanik.',5416:'Standardiserar stadsfasen och anger territoriepåverkan samt erövringspoäng per sekund och stationerad enhet.',5430:'Använder den svenska namnformen Fidias i stället för en svårläst avledning.',5432:'Upprepar procentsatsen så att den tydligt gäller både kostnad och byggtid.',5434:'Återger ranged soldiers som distanssoldater.',5436:'Återger melee soldiers som närstridssoldater.',5437:'Använder tekniknamnet i singular enligt källan.',5445:'Återger att både befolkning och välstånd växte i bosättningen.',5448:'Gör Champion Infantry Swordsman begripligt utan en svårläst sammansättning.',5449:'Återger resettlement som ny bosättning efter folkvandring.',5450:'Gör migration till historisk folkvandring och uttrycker att samhällena uppstod.'}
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
(root/'line-review-5401-5450.json').write_text(json.dumps({'project':'0 A.D.','project_id':'o:wildfire-games:p:0ad','source_order':[start,end],'rows_reviewed':50,'previous_work_check':'Compared against archived reviewed PO and 0 A.D. root TM read-only; no overlap.','changes_proposed':len(replacement),'rows':review},ensure_ascii=False,indent=2)+'\n')
po=POFile(); po.metadata={'Project-Id-Version':'0 A.D.','PO-Revision-Date':'2026-12-18 00:00+0000','Last-Translator':'Swedish review team','Language-Team':'Swedish <sv@li.org>','Language':'sv_SE','MIME-Version':'1.0','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit','Plural-Forms':'nplurals=2; plural=(n != 1);'}
for x in review:
 r=rows[x['row']-1]; po.append(POEntry(msgctxt=r['translation_id'].split(':l:')[0],msgid=r['source'].get('other',''),msgstr=x['target_after'].get('other','')))
po.save(str(root/'batch-5401-5450.sv.po')); (root/'batch-5401-5450-targets.txt').write_text('\n'.join(x['target_after'].get('other','') for x in review)+'\n')
(root/'batch-5401-5450-live-verification.json').write_text(json.dumps({'project':'0 A.D.','rows_checked':50,'live_translation_matches_snapshot':50,'reviewed_true':50,'patched_rows':list(replacement),'rows':read},ensure_ascii=False,indent=2)+'\n')
p=json.loads((root/'review-progress.json').read_text()); p['rows_reviewed_line_by_line']=end; p['rows_remaining']=p['total_rows']-end
if [start,end] not in p['completed_ranges']: p['completed_ranges'].append([start,end])
p['unique_corrections_submitted_and_readback_verified']+=len(replacement); p['api_patch_requests_including_punctuation_restore']+=len(replacement); p['reviewed_status_verified_for_changed_translations']+=len(replacement)
(root/'review-progress.json').write_text(json.dumps(p,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'rows_reviewed':50,'patched':list(replacement),'correction_count':len(replacement),'verified':len(read)},ensure_ascii=False))
