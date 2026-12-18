import json
from pathlib import Path
import requests
from polib import POFile, POEntry
root=Path(__file__).parent; rows=json.loads((root/'current-rows.json').read_text()); start,end=4451,4500
replacement={
4458:'%(player)s har besegrats (förlorat alla enheter)',
4476:'Varje spelare börjar matchen på en stor, plan platå, en så kallad akropol.\n\nI öster ligger en stor bukt med goda fiskemöjligheter. I väster finns ett kargt inland med en obesatt akropol som dominerar dalen nedanför.',
4486:'I östra Baktrien ligger en bördig dal som Oxusfloden har skurit ut.\n\nSöder om floden finns bördig åkermark samt gott om trä och föda. Norr om floden ligger en bergskedja med breda bergspass och naturliga försvarslägen.\n\nBergen rymmer både rikedomar och faror. Den spelare som bäst kan utnyttja bergsområdet får ett stort övertag över sin motståndare.',
4489:'En vild, skogklädd ö full av guld och mystik. Berg, hav och täta skogar gör detta till en dynamisk och fartfylld karta för tre spelare. Här finns gott om möjligheter till skärmytslingar, gerillakrigföring, hårda försvarsstrider och offensiva manövrer.',
4495:'Regionen Kappadokien i centrala Anatolien.\n\nAlla spelare börjar vid kartans västra ände. Framför dem breder en vidsträckt, obesatt vildmark ut sig, redo att erövras och plundras.\n\nDet finns gott om sten och metall, särskilt sten, men ont om trä.',
4499:'Norra Italien nära Alperna kallades Cisalpina Gallien av romarna. Det är ett bördigt område som galler, etrusker och romare alla gör anspråk på.\n\nVARNING: Kartan innehåller många snöpartiklar som kan påverka grafikprestandan på enklare datorer.'}
notes={4458:'Gör passivformen konsekvent och idiomatisk: ”har besegrats”.',4476:'Rättar ”obebodd” till ”obesatt” för unclaimed och gör terrängbeskrivningen tydligare.',4486:'Översätter forage som föda i spelresurssammanhang, inte foder.',4489:'Tar bort upprepningen skog/skogklädd utan att förlora betydelse.',4495:'Översätter unclaimed som obesatt, inte obebodd.',4499:'Gör varningen mer idiomatisk för datorer med låg prestanda.'}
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
(root/'line-review-4451-4500.json').write_text(json.dumps({'project':'0 A.D.','project_id':'o:wildfire-games:p:0ad','source_order':[start,end],'rows_reviewed':50,'previous_work_check':'Compared against archived reviewed PO and 0 A.D. root TM read-only; no overlap.','changes_proposed':len(replacement),'rows':review},ensure_ascii=False,indent=2)+'\n')
po=POFile(); po.metadata={'Project-Id-Version':'0 A.D.','PO-Revision-Date':'2026-12-18 00:00+0000','Last-Translator':'Swedish review team','Language-Team':'Swedish <sv@li.org>','Language':'sv_SE','MIME-Version':'1.0','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit','Plural-Forms':'nplurals=2; plural=(n != 1);'}
for x in review:
 r=rows[x['row']-1]; po.append(POEntry(msgctxt=r['translation_id'].split(':l:')[0],msgid=r['source'].get('other',''),msgstr=x['target_after'].get('other','')))
po.save(str(root/'batch-4451-4500.sv.po')); (root/'batch-4451-4500-targets.txt').write_text('\n'.join(x['target_after'].get('other','') for x in review)+'\n')
(root/'batch-4451-4500-live-verification.json').write_text(json.dumps({'project':'0 A.D.','rows_checked':50,'live_translation_matches_snapshot':50,'reviewed_true':50,'patched_rows':list(replacement),'rows':read},ensure_ascii=False,indent=2)+'\n')
p=json.loads((root/'review-progress.json').read_text()); p['rows_reviewed_line_by_line']=4500; p['rows_remaining']=2986
if [start,end] not in p['completed_ranges']:p['completed_ranges'].append([start,end])
p['unique_corrections_submitted_and_readback_verified']+=len(replacement); p['api_patch_requests_including_punctuation_restore']+=len(replacement); p['reviewed_status_verified_for_changed_translations']+=len(replacement)
(root/'review-progress.json').write_text(json.dumps(p,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'rows_reviewed':50,'patched':list(replacement),'verified':len(read)},ensure_ascii=False))
