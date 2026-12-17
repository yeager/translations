import json
from pathlib import Path
import polib, requests
root=Path(__file__).parent
rows=json.loads((root/'current-rows.json').read_text())
fixes={3101:('Hindra fler observatörer från att ansluta när gränsen har nåtts.','Naturligare villkorssats.'),3102:('Största tillåtna fördröjning för observatörer','Tydliggör att värdet är en gräns.'),3103:('Pausa spelet när du är värd om observatörerna ligger efter med fler än så här många spelsteg. Värdet −1 innebär att observatörernas fördröjning ignoreras.','Rättar “om satt till” och förtydligar den tekniska inställningen.'),3104:('(Observatör) Öka hastigheten vid fördröjning.','Naturligt UI-verb.'),3105:('Öka automatiskt hastigheten när du tittar på en match och börjar hamna efter, så att du kommer ikapp den pågående matchen.','Översätter “live match” och gör instruktionen idiomatisk.'),3107:('Konfigurera chatten i spelet.','Naturligt; behålls.'),3108:('Tidsstämpel i chatten','Naturligare bestämd form.'),3109:('Visa när ett chattmeddelande skickades.','Undviker direktöversättningen “postades”.'),3112:('Chattavisering vid resursöverföring','Använder svensk term för tribute i spelet.'),3113:('Visa en chattavisering när en allierad skickar resurser till en lagkamrat om lagen är låsta. I observatörsläget visas alla resursöverföringar.','Delar upp en lång sats och översätter “tribute” tydligt.'),3114:('Chattavisering vid byteshandel','Naturlig rubrik.'),3115:('Visa en chattavisering för observatörer när en spelare byter resurser.','Rättar verbet “byteshandlar”.'),3116:('Chattavisering vid signal','En flare är en signal i spelet, inte en fackla.'),3117:('Visa en chattavisering när en spelare skickar en signal.','Översätter spelets signalåtgärd korrekt.'),3119:('Inaktivera chattaviseringar för signaler.','Korrigerar felöversättningen “fackla”.'),3121:('Visa chattaviseringar för signaler endast när du är observatör.','Korrigerar termen.'),3123:('Visa alltid chattaviseringar för signaler, både som spelare och observatör.','Korrigerar termen och stramar upp texten.'),3124:('Chattavisering vid fasbyte','Kompakt och begriplig inställningsrubrik.'),3125:('Visa en chattavisering när du eller en allierad börjar, avbryter eller slutför en ny fas. I observatörsläget visas alla spelares fasbyten.','Delar upp och förtydligar den långa källtexten.'),3127:('Slutförda','Matchar alternativet som begränsar vilka aviseringar som visas.'),3128:('Alla visas','Gör alternativets innebörd tydlig.'),3132:('Visa detaljerade verktygstips för enheter som kan utbildas i byggnader.','Översätter “trainable” idiomatiskt.'),3135:('Namngivning av spelobjekt','Använder naturlig svensk term för spelets entities.'),3136:('Så visas spelobjektens namn.','Undviker den oidiomatiska termen “entitetsnamn”.'),3138:('Visa specifika namn före generella namn.','Naturlig svensk ordföljd.'),3140:('Visa generella namn före specifika namn.','Naturlig svensk ordföljd.'),3142:('Visa endast specifika namn på spelobjekt.','Följer den svenska termen.'),3144:('Visa endast generella namn på spelobjekt.','Följer den svenska termen.'),3145:('Sortering i resurs- och befolkningsverktygstips','Kortare och tydligare rubrik.'),3146:('Sortera spelarna dynamiskt efter värde i verktygstipsen för resurser och befolkning.','Rättar den oidiomatiska sammansättningen.'),3150:('Bildfrekvensvisning','Naturlig svensk term i stället för “överlägg”.')}
old=polib.pofile('/home/yeager/.codex/worktrees/0ad-review/translations/0AD/0ad-gui-other-sv-review-pass1-20261011.po')
review=[];changes=[];targets=[]
for i,r in enumerate(rows[3100:3150],3101):
 src=r['source'];before=r['target'];after=dict(before);note='Radgranskad mot källtext, tidigare svensk 0 A.D.-översättning och TM.'
 if i in fixes: after['other'],note=fixes[i]
 ctx=r.get('context') or '';m=[e for e in old if e.msgid==src.get('other','') and (e.msgctxt or '')==ctx]
 if not m:m=[e for e in old if e.msgid==src.get('other','')]
 prev={'other':m[0].msgstr} if m and m[0].msgstr else before
 x={'row':i,'resource':r['resource'],'resource_string_id':r['resource_string_id'],'translation_id':r['translation_id'],'source_forms':src,'before_forms':before,'previous_review_forms':prev,'after_forms':after,'decision':'change' if after!=before else 'keep','rationale':note,'previous_work_check':'Compared against archived github/yeager/translations reviewed PO and current root TM.'}
 review.append(x);targets.extend(after.values())
 if after!=before:changes.append(x)
(root/'line-review-3101-3150.json').write_text(json.dumps({'project':'0 A.D.','project_id':'o:wildfire-games:p:0ad','source_order':[3101,3150],'rows_reviewed':50,'previous_work_check':'Compared against archived reviewed PO and root TM.','changes_proposed':len(changes),'rows':review},ensure_ascii=False,indent=2)+'\n')
po=polib.POFile();po.metadata={'Project-Id-Version':'0 A.D.','Language':'sv_SE','Plural-Forms':'nplurals=2; plural=(n != 1);','PO-Revision-Date':'2026-12-17 00:00+0000','Last-Translator':'Swedish review team','Language-Team':'Swedish <sv@li.org>','MIME-Version':'1.0','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit'}
for x in review: po.append(polib.POEntry(msgctxt=x['resource_string_id'],msgid=x['source_forms'].get('other',''),msgstr=x['after_forms'].get('other','')))
po.save(str(root/'batch-3101-3150.sv.po'));(root/'batch-3101-targets.txt').write_text('\n'.join(targets)+'\n')
env={ln.split('=',1)[0]:ln.split('=',1)[1].strip().strip('"\'') for ln in (Path.home()/'.config/l10n/transifex.env').read_text().splitlines() if '=' in ln and not ln.startswith('#')};s=requests.Session();s.headers.update({'Authorization':'Bearer '+env['TRANSIFEX_TOKEN'],'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json'});base='https://rest.api.transifex.com/resource_translations/'
for x in changes:
 g=s.get(base+x['translation_id'],timeout=60);g.raise_for_status();live=g.json()['data']['attributes'].get('strings') or {}
 if live!=x['before_forms']: raise RuntimeError(f"Snapshot conflict row {x['row']}")
for x in changes:
 p=s.patch(base+x['translation_id'],json={'data':{'type':'resource_translations','id':x['translation_id'],'attributes':{'strings':x['after_forms'],'reviewed':True}}},timeout=60);p.raise_for_status()
 g=s.get(base+x['translation_id'],timeout=60);g.raise_for_status();a=g.json()['data']['attributes']
 if (a.get('strings') or {})!=x['after_forms'] or a.get('reviewed') is not True:raise RuntimeError(f"Readback mismatch row {x['row']}")
 rows[x['row']-1]['target']=a.get('strings') or {};rows[x['row']-1]['reviewed_flag']=True
(root/'current-rows.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
read=[]
for i,r in enumerate(rows[3100:3150],3101):
 g=s.get(base+r['translation_id'],timeout=60);g.raise_for_status();a=g.json()['data']['attributes'];got=a.get('strings') or {}
 if got!=r['target'] or a.get('reviewed') is not True:raise RuntimeError(f'Live verification failed row {i}')
 read.append({'row':i,'translation_id':r['translation_id'],'live_forms':got,'target_matches_snapshot':True,'reviewed':True})
(root/'batch-3101-3150-live-verification.json').write_text(json.dumps({'project':'0 A.D.','rows_checked':50,'live_translation_matches_snapshot':50,'reviewed_true':50,'rows':read},ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'rows_reviewed':50,'changes':len(changes),'live_verified':len(read),'reviewed_true':len(read)},ensure_ascii=False))
