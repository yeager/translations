import json, os, subprocess, time
from pathlib import Path
import requests
from polib import POFile, POEntry
root=Path(__file__).parent
rows=json.loads((root/'current-rows.json').read_text())
start,end=4351,4400
replacements={
4367:'På Serengetis slätter i Afrika strövar djurhjordar kors och tvärs. Det finns gott om mineraler och trä.',
4377:'Flytta runt skeppen. Anfall andra skepp.',
4384:'Kartan är avsedd att hjälpa konstnärer och modutvecklare att hitta ett lämpligt underlag för en viss byggnad. Den är inte avsedd att gå att spela.',
4388:'”Att tåga österut har alltid varit den grekiska drömmen.”\n\n”Akta dig för sådan stolthet. Östern har en förmåga att sluka människor och deras drömmar.”\n\nKommer Alexander att ta sig igenom Persiska porten och fullborda sitt öde, eller kommer Ariobarzanes att försvara det karga, uråldriga Persis mot en utländsk inkräktare?',
4394:'Romarna tränger in i Makedonien för tredje och sista gången. Kan de en gång så stolta makedonierna stå emot den romerska krigsmaskinen?',
}
notes={4367:'Återställer platsnamnet Serengeti och gör formuleringen idiomatisk.',4377:'Återställer källans två direkta imperativ; den befintliga översättningen använde infinitiv.',4384:'Ersätter den stela sammansättningen ”modifikationstillverkare” med den etablerade termen modutvecklare.',4388:'Rättar idiomatik och bevarar betydelsen i citaten, Persis och den utländska inkräktaren.',4394:'Översätter bildspråket juggernaut som den romerska krigsmaskinen, inte som övermakt.'}
review=[]
for i in range(start,end+1):
 r=rows[i-1]; before=dict(r.get('target') or {}); after=dict(before)
 if i in replacements: after['other']=replacements[i]
 review.append({'row':i,'source':r['source'],'target_before':before,'target_after':after,'decision':'change' if after!=before else 'keep','rationale':notes.get(i,'Befintlig liveöversättning radgranskad och godkänd.')})
env={ln.split('=',1)[0]:ln.split('=',1)[1].strip().strip('"\'') for ln in (Path.home()/'.config/l10n/transifex.env').read_text().splitlines() if '=' in ln and not ln.startswith('#')}
s=requests.Session(); s.headers.update({'Authorization':'Bearer '+env['TRANSIFEX_TOKEN'],'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json'}); base='https://rest.api.transifex.com/resource_translations/'
# Confirm current API value before each proposed change to avoid overwriting concurrent work.
for x in review:
 tid=rows[x['row']-1]['translation_id']; q=s.get(base+tid,timeout=60); q.raise_for_status(); a=q.json()['data']['attributes']; live=a.get('strings') or {}
 if live != x['target_before']: raise RuntimeError(f"Live changed during line review at row {x['row']}; stopping to prevent overwrite")
for x in review:
 if x['target_after'] != x['target_before']:
  tid=rows[x['row']-1]['translation_id']; q=s.patch(base+tid,json={'data':{'type':'resource_translations','id':tid,'attributes':{'strings':x['target_after'],'reviewed':True}}},timeout=60); q.raise_for_status()
read=[]
for x in review:
 tid=rows[x['row']-1]['translation_id']; q=s.get(base+tid,timeout=60); q.raise_for_status(); a=q.json()['data']['attributes']; got=a.get('strings') or {}
 if got != x['target_after'] or a.get('reviewed') is not True: raise RuntimeError(f"Readback mismatch row {x['row']}")
 rows[x['row']-1]['target']=got; rows[x['row']-1]['reviewed_flag']=True; read.append({'row':x['row'],'translation_id':tid,'live_forms':got,'target_matches_snapshot':True,'reviewed':True})
(root/'current-rows.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
(root/'line-review-4351-4400.json').write_text(json.dumps({'project':'0 A.D.','project_id':'o:wildfire-games:p:0ad','source_order':[start,end],'rows_reviewed':50,'previous_work_check':'Compared against archived github/yeager/translations reviewed PO and 0 A.D. root TM read-only; no overlap.','changes_proposed':len(replacements),'rows':review},ensure_ascii=False,indent=2)+'\n')
po=POFile(); po.metadata={'Project-Id-Version':'0 A.D.','PO-Revision-Date':'2026-12-18 00:00+0000','Last-Translator':'Swedish review team','Language-Team':'Swedish <sv@li.org>','Language':'sv_SE','MIME-Version':'1.0','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit','Plural-Forms':'nplurals=2; plural=(n != 1);'}
for x in review:
 r=rows[x['row']-1]; po.append(POEntry(msgctxt=r['translation_id'].split(':l:')[0],msgid=r['source'].get('other',''),msgstr=x['target_after'].get('other','')))
po.save(str(root/'batch-4351-4400.sv.po'))
(root/'batch-4351-4400-targets.txt').write_text('\n'.join(x['target_after'].get('other','') for x in review)+'\n')
(root/'batch-4351-4400-live-verification.json').write_text(json.dumps({'project':'0 A.D.','rows_checked':50,'live_translation_matches_snapshot':50,'reviewed_true':50,'patched_rows':list(replacements),'rows':read},ensure_ascii=False,indent=2)+'\n')
p=json.loads((root/'review-progress.json').read_text()); p['rows_reviewed_line_by_line']=4400; p['rows_remaining']=3086
if [start,end] not in p['completed_ranges']: p['completed_ranges'].append([start,end])
p['unique_corrections_submitted_and_readback_verified']+=len(replacements); p['api_patch_requests_including_punctuation_restore']+=len(replacements); p['reviewed_status_verified_for_changed_translations']+=len(replacements)
(root/'review-progress.json').write_text(json.dumps(p,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'rows_reviewed':50,'patched':list(replacements),'verified':len(read)},ensure_ascii=False))
