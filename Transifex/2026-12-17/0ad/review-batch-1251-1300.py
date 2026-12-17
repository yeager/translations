import json
from pathlib import Path
import polib, requests
root=Path(__file__).parent
rows=json.loads((root/'current-rows.json').read_text()); review=[]; changes=[]
fixes={
1257:('Förväntad vinst: %(gain)s','Replaces unnatural “Du förväntas få” with the standard concise label for expected gain.'),
1258:({'one':'Det här objektet kan inte styras.','other':'De här objekten kan inte styras.'},'Replaces the engine jargon “entitet” and the false-friend-like “kontrolleras” with natural gameplay wording; checks both plural forms.'),
1260:('Beordra alla enheter att lämna de valda objekten.','Uses the same clear Swedish term for entities as the adjacent control message.'),
1264:('Förstör de valda objekten.','Uses the same clear Swedish term for entities as the adjacent control message.'),
1269:('Skicka de valda enheterna till den angivna platsen i attackläge när de har lämnat av resurserna.','Clarifies the attack-move command and preserves the resource-drop condition.'),
1271:('Beordra de valda enheterna att ta skydd i en byggnad eller en annan enhet.','Translates the gameplay action “garrison” as taking shelter, avoiding ambiguous “stationera/bemanna”.'),
1273:('Beordra de valda enheterna att bemanna en kanonplats.','Clarifies that units crew a turret position; avoids clumsy “kanontornspunkt”.'),
1277:('Beordra de valda enheterna att reparera en byggnad, ett skepp eller ett belägringsvapen.','Adds the missing article and restores the parallel list structure.'),
1281:('Beordra de valda enheterna att återgå till arbetet.','Uses the idiomatic Swedish expression and matches the button label.'),
1289:('Beordra enheten att upprepade gånger ta sig till en punkt och tillbaka samt anfalla alla fiender längs vägen.','Uses the established Swedish verb for attacking and smoother movement phrasing.'),
1298:('Du får använda den här avlämningsplatsen.','Replaces stilted “Du tillåts använda” with idiomatic Swedish.'),
}
for i,r in enumerate(rows[1250:1300],1251):
 src=r['source']; before=r['target']; aft=before.copy(); rationale='Radgranskad mot källtext, tidigare arbete i github/yeager/translations och svensk TM; grammatik, termval, platshållare och interpunktion kontrollerade.'
 if i in fixes:
  value,rationale=fixes[i]; aft=value if isinstance(value,dict) else {'other':value}
 review.append({'row':i,'resource':r['resource'],'resource_string_id':r['resource_string_id'],'translation_id':r['translation_id'],'source_forms':src,'before_forms':before,'after_forms':aft,'decision':'change' if aft!=before else 'keep','rationale':rationale,'previous_work_check':'Compared against github/yeager/translations/0AD/0ad-ingame-sv-reviewed-20261011.po and existing root TMX.'})
 if aft!=before:changes.append(review[-1])
(root/'line-review-1251-1300.json').write_text(json.dumps({'project':'0 A.D.','project_id':'o:wildfire-games:p:0ad','source_order':[1251,1300],'rows_reviewed':50,'previous_work_check':'Checked the existing 0 A.D. reviewed PO in github/yeager/translations; this range is covered by prior review, so changes are limited to verifiable language issues.','changes_proposed':len(changes),'rows':review},ensure_ascii=False,indent=2)+'\n')
po=polib.POFile();po.metadata={'Project-Id-Version':'0 A.D.','Language':'sv_SE','Plural-Forms':'nplurals=2; plural=(n != 1);','PO-Revision-Date':'2026-12-17 00:00+0000','Last-Translator':'Swedish review team','Language-Team':'Swedish <sv@li.org>','MIME-Version':'1.0','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit'}
for x in review:
 s=x['source_forms'];a=x['after_forms'];plural='one' in s;e=polib.POEntry(msgctxt=x['resource_string_id'],msgid=s.get('one','') if plural else s.get('other',''),msgstr='' if plural else a.get('other',''),msgid_plural=s.get('other','') if plural else None,msgstr_plural={0:a.get('one',''),1:a.get('other','')} if plural else {})
 if '%' in str(s): e.flags.append('python-format')
 po.append(e)
po.save(str(root/'batch-1251-1300.sv.po'))
env={ln.split('=',1)[0]:ln.split('=',1)[1].strip().strip('"\'') for ln in (Path.home()/'.config/l10n/transifex.env').read_text().splitlines() if '=' in ln and not ln.startswith('#')}; s=requests.Session();s.headers.update({'Authorization':'Bearer '+env['TRANSIFEX_TOKEN'],'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json'});base='https://rest.api.transifex.com/resource_translations/'
for x in changes:
 u=base+x['translation_id'];g=s.get(u,timeout=60);g.raise_for_status();live=g.json()['data']['attributes'].get('strings') or {}
 if live!=x['before_forms']:raise RuntimeError(f"Snapshot conflict row {x['row']}: {live!r}")
read=[]
for x in changes:
 u=base+x['translation_id'];p=s.patch(u,json={'data':{'type':'resource_translations','id':x['translation_id'],'attributes':{'strings':x['after_forms'],'reviewed':True}}},timeout=60);p.raise_for_status();g=s.get(u,timeout=60);g.raise_for_status();a=g.json()['data']['attributes'];got=a.get('strings') or {}
 if got!=x['after_forms'] or a.get('reviewed') is not True:raise RuntimeError(f"Readback mismatch row {x['row']}")
 rows[x['row']-1]['target']=got;rows[x['row']-1]['reviewed_flag']=True;read.append({'row':x['row'],'translation_id':x['translation_id'],'before_forms':x['before_forms'],'after_forms':x['after_forms'],'readback_forms':got,'verified':True,'reviewed_status_readback_verified':True,'rationale':x['rationale']})
(root/'current-rows.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n');(root/'line-review-1251-1300-readback.json').write_text(json.dumps({'project_id':'o:wildfire-games:p:0ad','rows_read_back':len(read),'patches_sent':len(read),'verified':len(read),'reviewed_status_verified':len(read),'changes':read},ensure_ascii=False,indent=2)+'\n');(root/'batch-1251-targets.txt').write_text('\n'.join(v for x in review for v in x['after_forms'].values())+'\n')
print(json.dumps({'rows_reviewed':50,'changes':len(changes),'readback_verified':len(read),'reviewed_status_verified':len(read)}))
