import json
from pathlib import Path
import requests
from polib import POFile, POEntry
root=Path(__file__).parent; rows=json.loads((root/'current-rows.json').read_text()); pre=json.loads((root/'preflight-6301-6350.json').read_text()); start,end=6301,6350
replacement={6308:'En omkullfallen dorisk pelare från en byggnad. Det finns inte mycket annat att göra än att återanvända materialet.',6315:'Isis kultbild',6319:'Kapitolinska varginnan',6322:'Denna byggnad är ett mästerverk inom teknik och arkitektur. Det krävdes otaliga år av hårt arbete och enorma rikedomar för att uppföra ett sådant byggnadsverk. Om pyramiden får stå orörd blir den en symbol, ett monument över en forntida civilisation som visar upp dess största bedrifter. Men den innehåller väldigt mycket sten som bara ligger där. Visst borde du kunna använda den till något bättre?',6327:'Keltisk bautasten',6328:'En keltisk sten med mystiska ristningar. Vad kan det vara? En gränsmarkering? Ett monument? Ett hemligt meddelande? Eller bara en stenklump som du kan använda?',6338:'Kushitisk fågelstaty',6340:'Apedemaks lejonstaty',6342:'Amon-Ras baggestaty',6343:'I forntida Kush var baggen en symbol för den högsta guden Amon. Statyns material kan lätt återanvändas i andra byggnadsverk.',6346:'Bondgårdsruin',6348:'Husruin',6349:'Byggnadsruin',6350:'Ruinerna är så illa åtgångna att det är omöjligt att avgöra vad byggnaderna en gång var. Viktigare är frågan vad stenen kan bli.'}
notes={6308:'Fallen betyder omkullfallen, inte förfallen; stramar upp och behåller materialåterbruket.',6315:'Cult image är en kultbild, inte en avbildning i största allmänhet.',6319:'Capitoline Wolf är den kapitolinska varginnan i den romerska grundarlegenden.',6322:'Gör den engelskpåverkade meningen idiomatisk och behåller den lekfulla uppmaningen.',6327:'Standing stone är en rest sten/bautasten, inte en sten som bara står upp.',6328:'Ristningar passar bättre än inskrifter för ospecificerade markings.',6338:'Rättar felaktig sammanskrivning och använder kushitisk som adjektiv.',6340:'Källnamnet Apademak är inkonsekvent med beskrivningens Apedemak; följer gudens korrekta namn.',6342:'Svensk namnform Amon och genitiv.',6343:'Amun återges med svensk namnform Amon; rättar syftning.',6346:'Ruined Farmstead syftar på ruinen av en bondgård.',6348:'Sammansatt ruinterm.',6349:'Sammansatt ruinterm.',6350:'Gör den förstörda ruinfrasen och den avslutande kontrasten idiomatisk.'}
review=[]
for j,i in enumerate(range(start,end+1)):
 r=rows[i-1]; before=dict(pre[j]['live']); after=dict(before)
 if i in replacement: after['other']=replacement[i]
 review.append({'row':i,'source':r['source'],'target_before':before,'target_after':after,'decision':'change' if before!=after else 'keep','rationale':notes.get(i,'Befintlig liveöversättning radgranskad och godkänd.')})
env={x.split('=',1)[0]:x.split('=',1)[1].strip().strip('"\'') for x in Path.home().joinpath('.config/l10n/transifex.env').read_text().splitlines() if '=' in x and not x.startswith('#')}; s=requests.Session(); s.headers.update({'Authorization':'Bearer '+env['TRANSIFEX_TOKEN'],'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json'}); base='https://rest.api.transifex.com/resource_translations/'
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
(root/'current-rows.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n'); (root/'line-review-6301-6350.json').write_text(json.dumps({'project':'0 A.D.','project_id':'o:wildfire-games:p:0ad','source_order':[start,end],'rows_reviewed':50,'previous_work_check':'Compared against archived reviewed PO and 0 A.D. root TM read-only; found inherited corrections needed for the Capitoline Wolf, standing stones, Apedemak, Amon and ruins.','changes_proposed':sum(x['target_after']!=x['target_before'] for x in review),'rows':review},ensure_ascii=False,indent=2)+'\n')
po=POFile(); po.metadata={'Project-Id-Version':'0 A.D.','PO-Revision-Date':'2026-12-18 00:00+0000','Last-Translator':'Swedish review team','Language-Team':'Swedish <sv@li.org>','Language':'sv_SE','MIME-Version':'1.0','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit','Plural-Forms':'nplurals=2; plural=(n != 1);'}
for x in review:
 r=rows[x['row']-1]; po.append(POEntry(msgctxt=r['translation_id'].split(':l:')[0],msgid=r['source'].get('other',''),msgstr=x['target_after'].get('other','')))
po.save(str(root/'batch-6301-6350.sv.po')); (root/'batch-6301-6350-targets.txt').write_text('\n'.join(x['target_after'].get('other','') for x in review)+'\n')
(root/'batch-6301-6350-live-verification.json').write_text(json.dumps({'project':'0 A.D.','rows_checked':50,'live_translation_matches_snapshot':50,'reviewed_true':50,'patched_rows':[x['row'] for x in review if x['target_after']!=x['target_before']],'rows':read},ensure_ascii=False,indent=2)+'\n')
p=json.loads((root/'review-progress.json').read_text()); p['rows_reviewed_line_by_line']=end; p['rows_remaining']=p['total_rows']-end
if [start,end] not in p['completed_ranges']: p['completed_ranges'].append([start,end])
n=sum(x['target_after']!=x['target_before'] for x in review); p['unique_corrections_submitted_and_readback_verified']+=n; p['api_patch_requests_including_punctuation_restore']+=n; p['reviewed_status_verified_for_changed_translations']+=n; (root/'review-progress.json').write_text(json.dumps(p,ensure_ascii=False,indent=2)+'\n'); print(json.dumps({'reviewed':50,'patched':[x['row'] for x in review if x['target_after']!=x['target_before']],'corrections':n},ensure_ascii=False))
