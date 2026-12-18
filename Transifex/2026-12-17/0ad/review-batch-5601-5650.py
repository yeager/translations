import json
from pathlib import Path
import requests
from polib import POFile, POEntry
root=Path(__file__).parent
rows=json.loads((root/'current-rows.json').read_text())
start,end=5601,5650
replacement={5602:'Lås upp möjligheten att träna kvinnor i hus.',5604:'I det antika Sparta kallades heloter som staten frigav som belöning för militärtjänst neodamoder.',5605:'Lås upp möjligheten att träna spjutbärande neodamoder i kasernerna.',5607:'När handeln växte etablerade sig köpmän och deras familjer permanent i främmande länder, där de kunde dra nytta av ländernas rikedomar.',5608:'Gör det möjligt att använda allierades resurslämningsplatser.',5610:'Genom handel och resor utforskade människor områden bortom sina länders gränser och ritade kartor över dem för att dela och minnas sina upptäckter.',5611:'Se vad dina allierade ser, gå igenom deras sammanfattning och kontrollera deras resurser och befolkningsantal i panelen högst upp.',5614:'Gör det möjligt att muta andra spelares enheter för att få del av deras synfält.',5615:'Krigskunskap',5616:'Leja in professionella legosoldater till din armé.',5617:'Legosoldater börjar på avancerad nivå.',5620:'Förrådsvagnar: +5 i befolkningskapacitet. Vagnläger: +10 i befolkningskapacitet.',5621:'Sjöburen oxybeles',5622:'När ballistor monteras på skepp ökar deras eldkraft.',5623:'Pilskepp: +10 skada vid krossattack och +10 % attackräckvidd.',5625:'Tjära kan tillverkas av petroleum, stenkolstjära eller talltjära. Den kan användas för att täta båtskrov och för att sätta eld på fiendens skepp.',5626:'Brandskepp: +25 % hälsa och +25 % attackskada.',5629:'Pilskepp och ramningsskepp: +20 % hälsa.',5631:'Bronsnäbb',5632:'En bronsnäbb i skeppets för, som används för att ramma fiendens skepp.',5633:'Ramningsskepp: +30 % attackskada.',5637:'Krigsskepp för distansattacker: +10 % attackskada.',5639:'Montering av kraftigare katapulter på skepp ökar eldkraften.',5640:'Belägringsskepp: +20 % attackräckvidd och synradie.',5643:'Aktivera auran ”Strålande expansion”: +20 % befolkningsgräns per ägt underverk.'}
notes={5602:'Gör train from houses till naturlig UI-formulering.',5604:'Tar bort upprepningen som som och gör statlig frigivning tydlig.',5605:'Gör spear Neodamodes till begriplig svensk enhetsbenämning.',5607:'Storekeepers återges i handelssammanhang som köpmän; rättar även extension till handelns utbredning.',5608:'Använder tydlig term för resurslämningsplats.',5610:'Återställer att kartorna ritades över de utforskade områdena.',5611:'Gör browse their summary till gå igenom och förbättrar uppräkningen.',5614:'Share their vision avser att få del av enheternas synfält.',5615:'Gör Expertise in War idiomatiskt som tekniknamn.',5616:'Använder naturlig svensk verbfras för att anlita legosoldater.',5617:'Återger rank som nivå i UI.',5620:'Befolkningskapacitet är tydligare än befolkningsutrymme och separerar bonusarna.',5621:'Bevarar den historiska vapentypen oxybeles i stället för en generell kanon.',5622:'Standardiserar bolt shooter som ballista och återger monteringen som sakförhållande.',5623:'Gör etiketten tydlig och bevarar fast skada skild från procentbonus.',5625:'Rättar pronomenets genus så att det syftar på tjära.',5626:'Lägger till etikettavskiljare.',5629:'Standardiserar Arrow Ships som pilskepp och Ramming Ships som ramningsskepp.',5631:'Använder samma namn som bronsnäbben i beskrivningen av skeppsväduren.',5632:'Gör bronsnäbben konsekvent med tekniknamnet.',5633:'Lägger till etikettavskiljare och behåller den enhetliga skeppstermen.',5637:'Förtydligar att det gäller krigsskepp med distansattacker.',5639:'Återger källans sakbeskrivning som en nominalfras, inte en uppmaning.',5640:'Använder konsekvent synradie för vision range.',5643:'Skriver ut bonusens plusvärde och gör per owned wonder tydligt.'}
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
(root/'line-review-5601-5650.json').write_text(json.dumps({'project':'0 A.D.','project_id':'o:wildfire-games:p:0ad','source_order':[start,end],'rows_reviewed':50,'previous_work_check':'Compared against archived reviewed PO and 0 A.D. root TM read-only; no overlap.','changes_proposed':len(replacement),'rows':review},ensure_ascii=False,indent=2)+'\n')
po=POFile(); po.metadata={'Project-Id-Version':'0 A.D.','PO-Revision-Date':'2026-12-18 00:00+0000','Last-Translator':'Swedish review team','Language-Team':'Swedish <sv@li.org>','Language':'sv_SE','MIME-Version':'1.0','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit','Plural-Forms':'nplurals=2; plural=(n != 1);'}
for x in review:
 r=rows[x['row']-1]; po.append(POEntry(msgctxt=r['translation_id'].split(':l:')[0],msgid=r['source'].get('other',''),msgstr=x['target_after'].get('other','')))
po.save(str(root/'batch-5601-5650.sv.po')); (root/'batch-5601-5650-targets.txt').write_text('\n'.join(x['target_after'].get('other','') for x in review)+'\n')
(root/'batch-5601-5650-live-verification.json').write_text(json.dumps({'project':'0 A.D.','rows_checked':50,'live_translation_matches_snapshot':50,'reviewed_true':50,'patched_rows':list(replacement),'rows':read},ensure_ascii=False,indent=2)+'\n')
p=json.loads((root/'review-progress.json').read_text()); p['rows_reviewed_line_by_line']=end; p['rows_remaining']=p['total_rows']-end
if [start,end] not in p['completed_ranges']: p['completed_ranges'].append([start,end])
p['unique_corrections_submitted_and_readback_verified']+=len(replacement); p['api_patch_requests_including_punctuation_restore']+=len(replacement); p['reviewed_status_verified_for_changed_translations']+=len(replacement)
(root/'review-progress.json').write_text(json.dumps(p,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'rows_reviewed':50,'patched':list(replacement),'correction_count':len(replacement),'verified':len(read)},ensure_ascii=False))
