import json
from pathlib import Path
import polib,requests
root=Path(__file__).parent; rows=json.loads((root/'current-rows.json').read_text()); review=[]; changes=[]
fixes={
1357:('%(oldnick)s har nu bytt namn till %(newnick)s.','Avoids gendered “känd” for an unknown player name and expresses the lobby rename naturally.'),
1359:('Du har stängts av från chatten.','Clarifies that “muted” means chat-muted, not silenced generally.'),
1360:('%(nick)s har stängts av från chatten.','Clarifies the chat-specific action and avoids gendered “tystad”.'),
1363:('Du kan skriva i chatten igen.','Expresses the effect of being unmuted clearly in Swedish.'),
1364:('%(nick)s kan skriva i chatten igen.','Expresses the effect of being unmuted clearly and avoids gender agreement on a nickname.'),
1361:('Du är nu moderator.','Removes an unnecessary article in a role notification.'),
1362:('%(nick)s är nu moderator.','Removes an unnecessary article in a role notification.'),
1376:('AVSTÄNGD','Keeps the existing, established status term.'),
1377:('UTKASTAD','“Sparkad” is overly colloquial for a system status; “utkastad” is neutral.'),
1384:('Skapa nytt spel som värd','Rephrases an awkwardly literal button label as a clear action.'),
1385:('Värd för sparat spel','Improves the menu label while preserving its noun-phrase function.'),
1393:('Moddar:','Uses the established Swedish spelling from earlier reviewed 0 A.D. strings.'),
1395:('Spelet startade kl. %(time)s','Uses natural Swedish time syntax and the idiomatic verb “startade”.'),
}
for i,r in enumerate(rows[1350:1400],1351):
 src=r['source'];before=r['target'];after=before.copy(); rationale='Radgranskad mot källtext, tidigare granskning i github/yeager/translations och svensk TM; grammatik, register, platshållare och interpunktion kontrollerade.'
 if i in fixes:
  value,rationale=fixes[i];after={'other':value}
 review.append({'row':i,'resource':r['resource'],'resource_string_id':r['resource_string_id'],'translation_id':r['translation_id'],'source_forms':src,'before_forms':before,'after_forms':after,'decision':'change' if after!=before else 'keep','rationale':rationale,'previous_work_check':'Compared against github/yeager/translations 0 A.D. reviewed PO and root TMX.'})
 if after!=before:changes.append(review[-1])
(root/'line-review-1351-1400.json').write_text(json.dumps({'project':'0 A.D.','project_id':'o:wildfire-games:p:0ad','source_order':[1351,1400],'rows_reviewed':50,'previous_work_check':'Existing reviewed 0 A.D. PO checked; exact shared entries retained, new lobby strings reviewed in context.','changes_proposed':len(changes),'rows':review},ensure_ascii=False,indent=2)+'\n')
po=polib.POFile();po.metadata={'Project-Id-Version':'0 A.D.','Language':'sv_SE','Plural-Forms':'nplurals=2; plural=(n != 1);','PO-Revision-Date':'2026-12-17 00:00+0000','Last-Translator':'Swedish review team','Language-Team':'Swedish <sv@li.org>','MIME-Version':'1.0','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit'}
for x in review:
 s=x['source_forms'];a=x['after_forms'];plural='one' in s;e=polib.POEntry(msgctxt=x['resource_string_id'],msgid=s.get('one','') if plural else s.get('other',''),msgstr='' if plural else a.get('other',''),msgid_plural=s.get('other','') if plural else None,msgstr_plural={0:a.get('one',''),1:a.get('other','')} if plural else {})
 if '%' in str(s):e.flags.append('python-format')
 po.append(e)
po.save(str(root/'batch-1351-1400.sv.po'))
env={ln.split('=',1)[0]:ln.split('=',1)[1].strip().strip('"\'') for ln in (Path.home()/'.config/l10n/transifex.env').read_text().splitlines() if '=' in ln and not ln.startswith('#')};s=requests.Session();s.headers.update({'Authorization':'Bearer '+env['TRANSIFEX_TOKEN'],'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json'});base='https://rest.api.transifex.com/resource_translations/'
for x in changes:
 u=base+x['translation_id'];g=s.get(u,timeout=60);g.raise_for_status();live=g.json()['data']['attributes'].get('strings') or {}
 if live!=x['before_forms']:raise RuntimeError(f"Snapshot conflict row {x['row']}: {live!r}")
read=[]
for x in changes:
 u=base+x['translation_id'];p=s.patch(u,json={'data':{'type':'resource_translations','id':x['translation_id'],'attributes':{'strings':x['after_forms'],'reviewed':True}}},timeout=60);p.raise_for_status();g=s.get(u,timeout=60);g.raise_for_status();a=g.json()['data']['attributes'];got=a.get('strings') or {}
 if got!=x['after_forms'] or a.get('reviewed') is not True:raise RuntimeError(f"readback mismatch row {x['row']}")
 rows[x['row']-1]['target']=got;rows[x['row']-1]['reviewed_flag']=True;read.append({'row':x['row'],'translation_id':x['translation_id'],'before_forms':x['before_forms'],'after_forms':x['after_forms'],'readback_forms':got,'verified':True,'reviewed_status_readback_verified':True,'rationale':x['rationale']})
(root/'current-rows.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n');(root/'line-review-1351-1400-readback.json').write_text(json.dumps({'project_id':'o:wildfire-games:p:0ad','rows_read_back':len(read),'patches_sent':len(read),'verified':len(read),'reviewed_status_verified':len(read),'changes':read},ensure_ascii=False,indent=2)+'\n');(root/'batch-1351-targets.txt').write_text('\n'.join(v for x in review for v in x['after_forms'].values())+'\n')
print(json.dumps({'rows_reviewed':50,'changes':len(changes),'readback_verified':len(read),'reviewed_status_verified':len(read)}))
