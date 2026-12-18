import json
from pathlib import Path
import requests
from polib import POFile, POEntry
root=Path(__file__).parent
rows=json.loads((root/'current-rows.json').read_text())
start,end=5551,5600
replacement={5552:'Rekrytera soldater som bemannar och försvarar befästningarna.',5553:'Fästningar: +6 pilar per salva som standard.',5555:'Förstärk fundamenten så att de står emot angrepp.',5557:'Skottgluggar i tornens golv',5558:'Skottgluggar i tornens golv gör det möjligt att angripa fiender vid tornfoten.',5560:'Ökad pilräckvidd',5561:'Ökar den maximala räckvidden för brandpilar.',5562:'Vakt- och stentorn: +8 i attackräckvidd.',5566:'En nattlig vakt ökar vaksamheten.',5567:'Vakt- och stentorn: +50 % fler pilar avfyras som standard.',5570:'Ökar vinsten på internationell handel.',5571:'Handlare: +10 % handelsvinst mellan allierade.',5574:'Handlare: +15 % handelsintäkter.',5577:'Handlare som färdas i karavaner är mindre sårbara.',5578:'Landhandlare: +50 % hälsa.',5580:'Den makedonska armétypen utgjorde den seleukidiska arméns kärna.',5581:'Lås upp en pikenerare av mästarklass för infanteriet.',5585:'Avancerade enheter och elitenheter: +20 % träningstid, +25 % hälsa, +0,7 attackstyrka för erövring, +20 % byte och −30 % insamlingstakt. Helare: +5 läkningsstyrka och +3 läkningsräckvidd. Närstridsenheter: +10 % attackskada. Distansenheter: −20 % spridning.',5586:'Elitstyrkor: +20 % träningstid, +25 % hälsa, +0,8 attackstyrka för erövring, +20 % byte och −30 % insamlingstakt. Helare: +5 läkningsstyrka och +3 läkningsräckvidd. Närstridsenheter: +10 % attackskada. Distansenheter: −20 % spridning.',5589:'Vaktenheter (mästare) är yrkessoldater som använder de bästa vapnen och får den bästa utbildningen.'}
notes={5552:'Gör uppgiften tydlig som bemanning och försvar av befästningar.',5553:'Återger default arrows som pilar per salva, inte som en piltyp.',5555:'Gör förberedelse inför angrepp idiomatisk.',5557:'Beskriver den faktiska öppningen i tornets golv i stället för en svårtolkad ordagrann term.',5558:'Förklarar funktionen hos skottgluggar i tornets golv.',5560:'Ger en begriplig teknikrubrik utifrån effekten på pilarnas räckvidd.',5561:'Bevarar den fullständiga källmeningen och slutpunkten.',5562:'Följer enhetliga bonusetiketter och använder i för mätvärdet.',5566:'Rättar den saknade bestämda formen i vaksamheten.',5567:'Återger default arrow count som hur många pilar som avfyras.',5570:'Gör international trading profit idiomatiskt.',5571:'Gör trade profit till en tydlig bonusetikett.',5574:'Klargör att bonusen avser handelsintäkter.',5577:'Standardiserar traders som handlare och gör meningen idiomatisk.',5578:'Standardiserar land traders som landhandlare.',5580:'Ersätter den onaturliga sammansättningen makedonsk-aktig med en naturlig beskrivning av arméns typ.',5581:'Gör Champion Infantry Pikeman begripligt utan svårläst sammansättning.',5585:'Strukturerar de långa bonusarna i tydliga enhetsklasser och lägger till etikettavskiljare.',5586:'Strukturerar de långa bonusarna i tydliga klasser och lägger till etikettavskiljare.',5589:'Gör beskrivningen av yrkessoldater idiomatisk och korrekt.'}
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
(root/'line-review-5551-5600.json').write_text(json.dumps({'project':'0 A.D.','project_id':'o:wildfire-games:p:0ad','source_order':[start,end],'rows_reviewed':50,'previous_work_check':'Compared against archived reviewed PO and 0 A.D. root TM read-only; no overlap.','changes_proposed':len(replacement),'rows':review},ensure_ascii=False,indent=2)+'\n')
po=POFile(); po.metadata={'Project-Id-Version':'0 A.D.','PO-Revision-Date':'2026-12-18 00:00+0000','Last-Translator':'Swedish review team','Language-Team':'Swedish <sv@li.org>','Language':'sv_SE','MIME-Version':'1.0','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit','Plural-Forms':'nplurals=2; plural=(n != 1);'}
for x in review:
 r=rows[x['row']-1]; po.append(POEntry(msgctxt=r['translation_id'].split(':l:')[0],msgid=r['source'].get('other',''),msgstr=x['target_after'].get('other','')))
po.save(str(root/'batch-5551-5600.sv.po')); (root/'batch-5551-5600-targets.txt').write_text('\n'.join(x['target_after'].get('other','') for x in review)+'\n')
(root/'batch-5551-5600-live-verification.json').write_text(json.dumps({'project':'0 A.D.','rows_checked':50,'live_translation_matches_snapshot':50,'reviewed_true':50,'patched_rows':list(replacement),'rows':read},ensure_ascii=False,indent=2)+'\n')
p=json.loads((root/'review-progress.json').read_text()); p['rows_reviewed_line_by_line']=end; p['rows_remaining']=p['total_rows']-end
if [start,end] not in p['completed_ranges']: p['completed_ranges'].append([start,end])
p['unique_corrections_submitted_and_readback_verified']+=len(replacement); p['api_patch_requests_including_punctuation_restore']+=len(replacement); p['reviewed_status_verified_for_changed_translations']+=len(replacement)
(root/'review-progress.json').write_text(json.dumps(p,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'rows_reviewed':50,'patched':list(replacement),'correction_count':len(replacement),'verified':len(read)},ensure_ascii=False))
