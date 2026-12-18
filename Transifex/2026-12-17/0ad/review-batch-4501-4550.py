import json
from pathlib import Path
import requests
from polib import POFile, POEntry
root=Path(__file__).parent; rows=json.loads((root/'current-rows.json').read_text()); start,end=4501,4550
replacement={
4506:'Den forntida Moerissjön nära Nilen i Libyska öknen har varit bebodd och brukad av egyptierna sedan förhistorisk tid.\n\nI de omgivande trakterna finns forntida och nyare monument och tempel, och sjön är full av tilapia att fiska.',
4509:'En karta av typen ”småöar” i Egeiska havet.',
4515:'Ett dimmigt alplandskap blir ett slagfält där varje lag har en allierad i ett utsatt läge mellan två fiender. Två skogsklädda klippor blickar ut över sjön i mitten, som går att nå från kartans sidor.',
4518:'Kämpa om det som återstår av det forntida Egypten!\n\nSpelarna börjar med fullt utbyggda städer och små arméer, alla med sina egna fördelar och nackdelar. Se upp: här finns sju mäktiga fort och kringströvande banditer!\n\nDet är det sista århundradet före år 0 e.Kr. Egypten är splittrat mellan hellenistiska influenser (Alexandria, som representeras av seleukiderna) och traditionella influenser (Memphis, som representeras av ptolemaierna). Thebe i södra delen av Nildalen har redan erövrats av kushiterna. Romarna förbereder en invasion i Al-Dschabal al-Achdar i nordväst, där Medelhavsstaden Kyrene ligger. Fiender från öknen at-Tih i öster och från Sinaiberget (som representeras av akemeniderna) rycker fram mot oasen Siwa. Även Charga (som representeras av Karthago) försöker lägga beslag på sin del av kakan i den sydvästra öknen.\nPlatser:\n- Alexandria: bibliotek, hamn\n- Memphis: nekropol, pyramider, Apishelgedomen\n- Thebe: tempeldistrikt, Konungarnas dal\n- Kyrene: medelhavsnära busklandskap, olivlundar\n- Fayyum: krokodilhelgedom, Nilens fördämning\n- Östra öknen: Sinaiberget, djup wadi, korallrev i Röda havet\n- Västra öknen: oaserna Charga och Siwa, Qattarasänkan',
4540:'Tre fraktioner börjar tryggt uppe på stora, klippiga platåer. Den fjärde skiljs från fienderna av en flodarm.\n\nUtforska området för att hitta obevakade skatter och säkra nya resurser.',
4543:'Hindukushbergen skiljer Indien från Baktrien (dagens Afghanistan) och utgör en gräns mellan seleukidernas och mauryernas riken. Området kom senare att styras av de grekisk-baktriska och indo-grekiska kungadömena under den senare hellenistiska perioden.\n\nHär finns ont om trä men gott om sten och metall. En handelsväg går genom mitten av kartan. Handelsdepåerna längs vägen kan erövras och användas för att få resurser genom handel.',
4545:'Hydaspes, även kallad Jhelum, är en flod i Punjab i Indien. Här utkämpades det stora slaget mellan Alexander den stores makedonska styrkor och den indiske kungen Poros styrkor från Paurava.'}
notes={4506:'Gör fiskeformuleringen idiomatisk och tar bort onaturliga satsfragment.',4509:'Översätter small island-style idiomatiskt utan direktöversatt ”småö-stil”.',4515:'Återger att en allierad per lag är inklämd i ett utsatt läge; nuvarande översättning sade felaktigt lagkamrat.',4518:'Korrigerar historiska relationer och gör flera plats- och saktermer tydliga; översätter Nile dam som fördämning.',4540:'Tar bort källans uppenbara dubbla slutpunkt och korrigerar därför medvetet skiljetecknet.',4543:'Använder mauryerna som folk/rike, återställer senare-period-betydelsen och jämnar ut syntaxen.',4545:'Översätter great battle som stort slag, inte berömt slag.'}
review=[]
for i in range(start,end+1):
 r=rows[i-1]; before=dict(r.get('target') or {}); after=dict(before)
 if i in replacement: after['other']=replacement[i]
 review.append({'row':i,'source':r['source'],'target_before':before,'target_after':after,'decision':'change' if before!=after else 'keep','rationale':notes.get(i,'Befintlig liveöversättning radgranskad och godkänd.')})
env={x.split('=',1)[0]:x.split('=',1)[1].strip().strip('"\'') for x in Path.home().joinpath('.config/l10n/transifex.env').read_text().splitlines() if '=' in x and not x.startswith('#')}; s=requests.Session(); s.headers.update({'Authorization':'Bearer '+env['TRANSIFEX_TOKEN'],'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json'}); base='https://rest.api.transifex.com/resource_translations/'
for x in review:
 tid=rows[x['row']-1]['translation_id']; q=s.get(base+tid,timeout=60); q.raise_for_status(); a=q.json()['data']['attributes']
 if (a.get('strings') or {})!=x['target_before']: raise RuntimeError(f"Live changed during review at row {x['row']}")
for x in review:
 if x['target_after']!=x['target_before']:
  tid=rows[x['row']-1]['translation_id']; q=s.patch(base+tid,json={'data':{'type':'resource_translations','id':tid,'attributes':{'strings':x['target_after'],'reviewed':True}}},timeout=60); q.raise_for_status()
read=[]
for x in review:
 tid=rows[x['row']-1]['translation_id']; q=s.get(base+tid,timeout=60); q.raise_for_status(); a=q.json()['data']['attributes']; got=a.get('strings') or {}
 if got!=x['target_after'] or a.get('reviewed') is not True: raise RuntimeError(f"Readback mismatch row {x['row']}")
 rows[x['row']-1]['target']=got; rows[x['row']-1]['reviewed_flag']=True; read.append({'row':x['row'],'translation_id':tid,'live_forms':got,'target_matches_snapshot':True,'reviewed':True})
(root/'current-rows.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
(root/'line-review-4501-4550.json').write_text(json.dumps({'project':'0 A.D.','project_id':'o:wildfire-games:p:0ad','source_order':[start,end],'rows_reviewed':50,'previous_work_check':'Compared against archived reviewed PO and 0 A.D. root TM read-only; no overlap.','changes_proposed':len(replacement),'rows':review},ensure_ascii=False,indent=2)+'\n')
po=POFile(); po.metadata={'Project-Id-Version':'0 A.D.','PO-Revision-Date':'2026-12-18 00:00+0000','Last-Translator':'Swedish review team','Language-Team':'Swedish <sv@li.org>','Language':'sv_SE','MIME-Version':'1.0','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit','Plural-Forms':'nplurals=2; plural=(n != 1);'}
for x in review:
 r=rows[x['row']-1]; po.append(POEntry(msgctxt=r['translation_id'].split(':l:')[0],msgid=r['source'].get('other',''),msgstr=x['target_after'].get('other','')))
po.save(str(root/'batch-4501-4550.sv.po')); (root/'batch-4501-4550-targets.txt').write_text('\n'.join(x['target_after'].get('other','') for x in review)+'\n')
(root/'batch-4501-4550-live-verification.json').write_text(json.dumps({'project':'0 A.D.','rows_checked':50,'live_translation_matches_snapshot':50,'reviewed_true':50,'patched_rows':list(replacement),'rows':read},ensure_ascii=False,indent=2)+'\n')
p=json.loads((root/'review-progress.json').read_text()); p['rows_reviewed_line_by_line']=4550; p['rows_remaining']=2936
if [start,end] not in p['completed_ranges']:p['completed_ranges'].append([start,end])
p['unique_corrections_submitted_and_readback_verified']+=len(replacement); p['api_patch_requests_including_punctuation_restore']+=len(replacement); p['reviewed_status_verified_for_changed_translations']+=len(replacement)
(root/'review-progress.json').write_text(json.dumps(p,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'rows_reviewed':50,'patched':list(replacement),'verified':len(read)},ensure_ascii=False))
