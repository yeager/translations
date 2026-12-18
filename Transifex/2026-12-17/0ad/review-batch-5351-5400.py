import json
from pathlib import Path
import requests
from polib import POFile, POEntry
root=Path(__file__).parent
rows=json.loads((root/'current-rows.json').read_text())
start,end=5351,5400
replacement={5352:'Krypteia var en övergångsrit inom agogen. Soldaterna lärde sig att kamouflera sig och fick stridserfarenhet. Spartanerna förklarade krig mot heloterna varje år och kunde mörda dem utan tvekan eller skuldkänslor. Under invigningsriten sov ungdomarna på dagen och strövade omkring på natten. De mördade alla heloter de mötte.',5356:'De långa murarna i Aten byggdes under den listige Themistokles ledning och sträckte sig 6 km från staden till hamnen i Pireus. De säkrade stadens försörjning via sjövägen och hindrade fienden från att svälta ut staden under en belägring.',5367:'Ökar synradien från utposter.',5368:'Utposter: +33 % synradie.',5371:'Byggnadsteknik',5383:'Utvecklas från en livlig stad till en verklig metropol, fylld av den moderna teknikens underverk. Detta är akemenidernas storstadsfas.\nBonusen ”Krigstid” minskar träningstiden per omgång i stall. Större omgångar gynnas mer än mindre.\nMatematiskt: Träningstiden för en omgång delas med `batchSize^0.1`.',5384:'Gå vidare till storstadsfasen för att låsa upp fler enheter och teknologier. Samhällscentrum: +25 % radie för territoriellt inflytande. Byggnader: +20 % attackskada och +1 erövringspoäng per sekund och stationerad enhet. Minskar träningstiden per omgång för enheter som tränas i stall.',5386:'Utvecklas från en livlig stad till en verklig metropol, fylld av den moderna teknikens underverk. Detta är atenarnas storstadsfas. Bonusen ”Silverugglor” ökar insamlingshastigheten för metall.',5387:'Gå vidare till storstadsfasen för att låsa upp fler enheter och teknologier. Samhällscentrum: +25 % radie för territoriellt inflytande. Byggnader: +20 % attackskada och +1 erövringspoäng per sekund och stationerad enhet. Arbetare: +10 % insamlingshastighet för metall.',5397:'Gå vidare till storstadsfasen för att låsa upp fler enheter och teknologier. Samhällscentrum: +25 % radie för territoriellt inflytande. Byggnader: +20 % attackskada och +1 erövringspoäng per sekund och stationerad enhet.',5399:'Teknik som används som platshållare i mallkrav och ersätts av phase_town_generic eller phase_town_{civ}.'}
notes={5352:'Återger murdering med mördade i stället för det svagare dödade.',5356:'Behåller enemy som fienden och gör formuleringen idiomatisk.',5367:'Använder konsekvent synradie för vision.',5368:'Använder konsekvent synradie för vision range.',5371:'Civil engineering i byggnadskontext återges som byggnadsteknik.',5383:'Standardiserar City Phase till projektets UI-term storstadsfas.',5384:'Standardiserar City Phase, anger påverkansradien uttryckligt och återger erövringspoängens återhämtning per sekund och stationerad enhet.',5386:'Standardiserar City Phase till storstadsfas.',5387:'Standardiserar City Phase och anger påverkansradien samt erövringspoängens återhämtning per sekund och stationerad enhet.',5397:'Standardiserar City Phase och anger påverkansradien samt erövringspoängens återhämtning per sekund och stationerad enhet.',5399:'Gör dummy technology begriplig som teknisk platshållare.'}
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
(root/'line-review-5351-5400.json').write_text(json.dumps({'project':'0 A.D.','project_id':'o:wildfire-games:p:0ad','source_order':[start,end],'rows_reviewed':50,'previous_work_check':'Compared against archived reviewed PO and 0 A.D. root TM read-only; no overlap.','changes_proposed':len(replacement),'rows':review},ensure_ascii=False,indent=2)+'\n')
po=POFile(); po.metadata={'Project-Id-Version':'0 A.D.','PO-Revision-Date':'2026-12-18 00:00+0000','Last-Translator':'Swedish review team','Language-Team':'Swedish <sv@li.org>','Language':'sv_SE','MIME-Version':'1.0','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit','Plural-Forms':'nplurals=2; plural=(n != 1);'}
for x in review:
 r=rows[x['row']-1]; po.append(POEntry(msgctxt=r['translation_id'].split(':l:')[0],msgid=r['source'].get('other',''),msgstr=x['target_after'].get('other','')))
po.save(str(root/'batch-5351-5400.sv.po')); (root/'batch-5351-5400-targets.txt').write_text('\n'.join(x['target_after'].get('other','') for x in review)+'\n')
(root/'batch-5351-5400-live-verification.json').write_text(json.dumps({'project':'0 A.D.','rows_checked':50,'live_translation_matches_snapshot':50,'reviewed_true':50,'patched_rows':list(replacement),'rows':read},ensure_ascii=False,indent=2)+'\n')
p=json.loads((root/'review-progress.json').read_text()); p['rows_reviewed_line_by_line']=end; p['rows_remaining']=p['total_rows']-end
if [start,end] not in p['completed_ranges']: p['completed_ranges'].append([start,end])
p['unique_corrections_submitted_and_readback_verified']+=len(replacement); p['api_patch_requests_including_punctuation_restore']+=len(replacement); p['reviewed_status_verified_for_changed_translations']+=len(replacement)
(root/'review-progress.json').write_text(json.dumps(p,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'rows_reviewed':50,'patched':list(replacement),'correction_count':len(replacement),'verified':len(read)},ensure_ascii=False))
