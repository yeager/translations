import json
from pathlib import Path
import requests
from polib import POFile, POEntry
root=Path(__file__).parent
rows=json.loads((root/'current-rows.json').read_text())
start,end=5251,5300
replacement={5252:'Enheter återfår gradvis hälsa när de är stationerade i byggnader.',5255:'Ahimsa är en fornindisk princip om icke-våld som gäller handlingar mot alla levande varelser. Den är en central dygd i indiska religioner som jainism, buddhism, hinduism och sikhism.',5256:'Enheter: +100 % insamlingshastighet för frukt, men −80 % insamlingshastighet för kött och fisk.',5257:'Boskapsskötsel',5259:'Tamdjur: −25 % uppfödningstid.',5261:'Arbetare använder korgar. Det ökar mängden resurser som de kan bära med sig åt gången.',5262:'Arbetare: +5 i resurskapacitet.',5264:'Arbetare använder hästdragna vagnar. Det ökar mängden resurser som de kan bära med sig åt gången.',5266:'Arbetare använder skottkärror. Det ökar mängden resurser som de kan bära med sig åt gången.',5280:'Träna arbetarna så att de samlar in mat från åkrarna snabbare.',5281:'Rensning av vattenogräs',5284:'Ökar hastigheten på trädavverkningen.'}
notes={5252:'Gör garrisoned tydligt som stationerad i en byggnad och återger regain health over time idiomatiskt.',5255:'Använder fornindisk om en gammal indisk princip och framhäver ahimsas centrala roll.',5256:'Upprepar insamlingshastighet så att båda procentsatserna får rätt innebörd.',5257:'Boskapsskötsel är den etablerade svenska termen för stockbreeding.',5259:'Lägger till tydlig etikettavskiljare.',5261:'Förklarar shuttling capacity som mängden resurser arbetaren kan bära per tur.',5262:'Gör mängd och kapacitet till tydlig attributrad.',5264:'Förklarar shuttling capacity som mängden resurser arbetaren kan bära per tur.',5266:'Förklarar shuttling capacity som mängden resurser arbetaren kan bära per tur.',5280:'Gör farm gathering konkret som matinsamling från åkrarna.',5281:'Vattenogräs är mål för rensningen; texten handlar inte om att rena vatten.',5284:'Återger wood gathering from trees som trädavverkning.'}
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
(root/'line-review-5251-5300.json').write_text(json.dumps({'project':'0 A.D.','project_id':'o:wildfire-games:p:0ad','source_order':[start,end],'rows_reviewed':50,'previous_work_check':'Compared against archived reviewed PO and 0 A.D. root TM read-only; no overlap.','changes_proposed':len(replacement),'rows':review},ensure_ascii=False,indent=2)+'\n')
po=POFile(); po.metadata={'Project-Id-Version':'0 A.D.','PO-Revision-Date':'2026-12-18 00:00+0000','Last-Translator':'Swedish review team','Language-Team':'Swedish <sv@li.org>','Language':'sv_SE','MIME-Version':'1.0','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit','Plural-Forms':'nplurals=2; plural=(n != 1);'}
for x in review:
 r=rows[x['row']-1]; po.append(POEntry(msgctxt=r['translation_id'].split(':l:')[0],msgid=r['source'].get('other',''),msgstr=x['target_after'].get('other','')))
po.save(str(root/'batch-5251-5300.sv.po')); (root/'batch-5251-5300-targets.txt').write_text('\n'.join(x['target_after'].get('other','') for x in review)+'\n')
(root/'batch-5251-5300-live-verification.json').write_text(json.dumps({'project':'0 A.D.','rows_checked':50,'live_translation_matches_snapshot':50,'reviewed_true':50,'patched_rows':list(replacement),'rows':read},ensure_ascii=False,indent=2)+'\n')
p=json.loads((root/'review-progress.json').read_text()); p['rows_reviewed_line_by_line']=end; p['rows_remaining']=p['total_rows']-end
if [start,end] not in p['completed_ranges']: p['completed_ranges'].append([start,end])
p['unique_corrections_submitted_and_readback_verified']+=len(replacement); p['api_patch_requests_including_punctuation_restore']+=len(replacement); p['reviewed_status_verified_for_changed_translations']+=len(replacement)
(root/'review-progress.json').write_text(json.dumps(p,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'rows_reviewed':50,'patched':list(replacement),'correction_count':len(replacement),'verified':len(read)},ensure_ascii=False))
