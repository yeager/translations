import json
from pathlib import Path
import polib, requests
root=Path(__file__).parent
rows=json.loads((root/'current-rows.json').read_text())
fixes={3201:('Antal rullningar som krävs för att öka eller minska träningsgruppens storlek med en enhet.','Rättar ordföljd och gör det tydligt vilken gruppstorlek ändras.'),3202:('Fäst vid kanter','Naturligt svenskt uttryck för kantjustering.'),3203:('Med det här alternativet placeras nya byggnader i linje med närliggande byggnader.','Rättar den grammatiskt felaktiga konstruktionen och tydliggör effekten.'),3204:('Snabbtangent för att aktivera kantjustering','Följer den svenska termen i etiketten.'),3205:('Nya byggnader placeras i linje med närliggande byggnader medan snabbtangenten hålls ned.','Naturlig instruktion och korrekt tangentbeteende.'),3206:('Snabbtangent för att inaktivera kantjustering','Följer den svenska termen i etiketten.'),3207:('Nya byggnader placeras i linje med närliggande byggnader om snabbtangenten inte hålls ned.','Naturlig svensk formulering.'),3208:('Tillhörighet till kontrollgrupper','Svensk och idiomatisk rubrik.'),3209:('Avgör om enheter kan ingå i flera kontrollgrupper.','Översätter “be part of” naturligt.'),3210:('En grupp','Tydliggör valet i kontrast till att ingå i flera grupper.'),3211:('När en enhet eller byggnad läggs till i en kontrollgrupp tas den bort från alla andra kontrollgrupper. Använd det här alternativet om kontrollgrupperna ska motsvara separata arméer.','Rättar syftning, kongruens och den oidiomatiska användningen av “hanterar”.'),3212:('Flera grupper','Tydliggör vad valet avser.'),3213:('Enheter och byggnader kan ingå i flera kontrollgrupper. Det är användbart om du vill ha grupper för enskilda arméer och samtidigt en kontrollgrupp för hela armén.','Rättar svensk idiomatik och gör syftet tydligt.'),3214:('Inställningar för formationer','Naturlig funktionsrubrik.'),3215:('Avgör om formationer används för alla order eller bara för ”Gå” och ”Patrullera”.','Översätter verbet som ordernamn och skriver det idiomatiskt.'),3216:('Endast ”Gå” och ”Patrullera”','Markerar att detta är namn på spelorder.'),3217:('Andra order löser upp befintliga formationer.','Rättar antalet och tar bort onödig framtidsform.'),3218:('Ingen åsidosättning','Etablerad teknisk term; behålls.'),3219:('Enheter som ingår i formationer behåller sina formationer.','Naturlig svensk formulering.'),3221:('Avgör om formationer markeras som en enhet.','Översätter “as a whole” idiomatiskt.'),3223:('Aktivera dimma.','Korrekt; behålls.'),3224:('Efterbehandling','Korrekt svensk term; behålls.'),3225:('Använd filter för efterbehandling av bildrutan (HDR, bloom, skärpedjup med mera).','Översätter screen-space och DOF begripligt.'),3234:('Skalning av gränssnittet','Naturligare inställningsrubrik.'),3240:('Vänner','Använder vanlig svensk term.'),3241:('Inaktiverat','Kongruerar med underförstått alternativ/funktion.'),3244:('Återställer till de senast sparade inställningarna.','Gör verbet och tidsreferensen tydliga.'),3245:('Osparade ändringar påverkar bara den här sessionen.','Naturligare demonstrativt pronomen.'),3247:('Lär dig spela, starta handledningen, upptäck teknikträden och läs om civilisationernas historia.','Rättar parallelliteten i uppräkningen och använder en naturligare term.'),3249:('%(hotkey)s: Öppna spelhandboken för 0 A.D.','Återställer avslutande punkt enligt källtexten.')}
old=polib.pofile('/home/yeager/.codex/worktrees/0ad-review/translations/0AD/0ad-gui-other-sv-review-pass1-20261011.po')
review=[];changes=[];targets=[]
for i,r in enumerate(rows[3200:3250],3201):
 src=r['source'];before=r['target'];after=dict(before);note='Radgranskad mot källtext, tidigare svensk 0 A.D.-översättning och TM.'
 if i in fixes: after['other'],note=fixes[i]
 ctx=r.get('context') or '';m=[e for e in old if e.msgid==src.get('other','') and (e.msgctxt or '')==ctx]
 if not m:m=[e for e in old if e.msgid==src.get('other','')]
 prev={'other':m[0].msgstr} if m and m[0].msgstr else before
 x={'row':i,'resource':r['resource'],'resource_string_id':r['resource_string_id'],'translation_id':r['translation_id'],'source_forms':src,'before_forms':before,'previous_review_forms':prev,'after_forms':after,'decision':'change' if after!=before else 'keep','rationale':note,'previous_work_check':'Compared against archived github/yeager/translations reviewed PO and current root TM.'}
 review.append(x);targets.extend(after.values())
 if after!=before:changes.append(x)
(root/'line-review-3201-3250.json').write_text(json.dumps({'project':'0 A.D.','project_id':'o:wildfire-games:p:0ad','source_order':[3201,3250],'rows_reviewed':50,'previous_work_check':'Compared against archived reviewed PO and root TM.','changes_proposed':len(changes),'rows':review},ensure_ascii=False,indent=2)+'\n')
po=polib.POFile();po.metadata={'Project-Id-Version':'0 A.D.','Language':'sv_SE','Plural-Forms':'nplurals=2; plural=(n != 1);','PO-Revision-Date':'2026-12-17 00:00+0000','Last-Translator':'Swedish review team','Language-Team':'Swedish <sv@li.org>','MIME-Version':'1.0','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit'}
for x in review: po.append(polib.POEntry(msgctxt=x['resource_string_id'],msgid=x['source_forms'].get('other',''),msgstr=x['after_forms'].get('other','')))
po.save(str(root/'batch-3201-3250.sv.po'));(root/'batch-3201-targets.txt').write_text('\n'.join(targets)+'\n')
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
for i,r in enumerate(rows[3200:3250],3201):
 g=s.get(base+r['translation_id'],timeout=60);g.raise_for_status();a=g.json()['data']['attributes'];got=a.get('strings') or {}
 if got!=r['target'] or a.get('reviewed') is not True:raise RuntimeError(f'Live verification failed row {i}')
 read.append({'row':i,'translation_id':r['translation_id'],'live_forms':got,'target_matches_snapshot':True,'reviewed':True})
(root/'batch-3201-3250-live-verification.json').write_text(json.dumps({'project':'0 A.D.','rows_checked':50,'live_translation_matches_snapshot':50,'reviewed_true':50,'rows':read},ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'rows_reviewed':50,'changes':len(changes),'live_verified':len(read),'reviewed_true':len(read)},ensure_ascii=False))
