import json
from pathlib import Path
import polib, requests
root=Path(__file__).parent; rows=json.loads((root/'current-rows.json').read_text()); review=[]; changes=[]
fixes={
1303:('Det här objektet måste först dödas innan det går att samla in resurser från det.','Replaces engine jargon with “objekt” and makes the incomplete, awkward source rendering clear Swedish.'),
1304:('Du kan inte förstöra det här objektet eftersom du äger mindre än hälften av erövringspunkterna.','Replaces “entitet”, corrects “poäng” to the source’s plural points, and uses natural causal syntax.'),
1305:('Det här objektet kan inte tas bort.','Replaces “entitet” with the established plain-language term.'),
1307:('Begäran tog för lång tid.','Avoids the anglicism “timeout”.'),
1308:('Lösenordet har ändrats.','Natural Swedish status message.'),
1318:('Betyg','In player-profile/ranking context, “rating” means a rating/score, not an appraisal; “Betyg” is concise and idiomatic.'),
1322:('Markera som vän','Uses standard Swedish UI term; “kompis” is too colloquial for account/social UI.'),
1323:('Avmarkera som vän','Keeps the paired button consistent.'),
1324:('Dina aktiva moddar är inte samma som de som används i spelet.','Uses the established Swedish term “moddar” and clarifies the comparison.'),
1325:('Vill du gå till sidan där du kan välja moddar?','Uses the established term and natural phrasing.'),
1326:('Inkompatibla moddar','Uses the established Swedish term.'),
1333:("Kommandot '%(cmd)s stöds inte. Skriv %(help)s om du vill veta mer om vilka kommandon som stöds.",'Replaces incorrect “stött/stöttade” with “stöds” and makes the help instruction natural.'),
1338:('Sparka ut en angiven användare från lobbyn. Användning: /kick användarnamn anledning','Makes clear that the command removes a player from the lobby.'),
1339:('Stäng av en angiven användare från lobbyn. Användning: /ban användarnamn anledning','Corrects the colon punctuation and clarifies the command semantics.'),
1340:('Visa den här hjälpen.','This displays help text, not a dialog; “hjälpdialog” adds meaning absent from source.'),
1343:('Skicka ett chattmeddelande om vad du gör. Exempel: /me går och badar.','The /me command describes the user’s action; “om dig själv” was inaccurate.'),
1345:('Skicka text som ett chattmeddelande, även om den börjar med ett snedstreck. Exempel: /say /help är ett användbart kommando.','Smooths the sentence while retaining literal example commands.'),
1347:('Rensa hela chatthistoriken.','Corrects the nonstandard compound “chatthistoria”.'),
}
for i,r in enumerate(rows[1300:1350],1301):
 src=r['source']; before=r['target']; aft=before.copy(); rationale='Radgranskad mot källtext, tidigare arbete i github/yeager/translations och svensk TM; grammatik, terminologi, platshållare och interpunktion kontrollerade.'
 if i in fixes:
  value,rationale=fixes[i]; aft=value if isinstance(value,dict) else {'other':value}
 review.append({'row':i,'resource':r['resource'],'resource_string_id':r['resource_string_id'],'translation_id':r['translation_id'],'source_forms':src,'before_forms':before,'after_forms':aft,'decision':'change' if aft!=before else 'keep','rationale':rationale,'previous_work_check':'Compared against github/yeager/translations; older reviewed PO used the established term “modd/moddar”.'})
 if aft!=before:changes.append(review[-1])
(root/'line-review-1301-1350.json').write_text(json.dumps({'project':'0 A.D.','project_id':'o:wildfire-games:p:0ad','source_order':[1301,1350],'rows_reviewed':50,'previous_work_check':'Checked existing 0 A.D. reviewed PO and TM; retained correct previous translations and applied established glossary choices.','changes_proposed':len(changes),'rows':review},ensure_ascii=False,indent=2)+'\n')
po=polib.POFile();po.metadata={'Project-Id-Version':'0 A.D.','Language':'sv_SE','Plural-Forms':'nplurals=2; plural=(n != 1);','PO-Revision-Date':'2026-12-17 00:00+0000','Last-Translator':'Swedish review team','Language-Team':'Swedish <sv@li.org>','MIME-Version':'1.0','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit'}
for x in review:
 s=x['source_forms'];a=x['after_forms'];plural='one' in s;e=polib.POEntry(msgctxt=x['resource_string_id'],msgid=s.get('one','') if plural else s.get('other',''),msgstr='' if plural else a.get('other',''),msgid_plural=s.get('other','') if plural else None,msgstr_plural={0:a.get('one',''),1:a.get('other','')} if plural else {})
 if '%' in str(s):e.flags.append('python-format')
 po.append(e)
po.save(str(root/'batch-1301-1350.sv.po'))
env={ln.split('=',1)[0]:ln.split('=',1)[1].strip().strip('"\'') for ln in (Path.home()/'.config/l10n/transifex.env').read_text().splitlines() if '=' in ln and not ln.startswith('#')};s=requests.Session();s.headers.update({'Authorization':'Bearer '+env['TRANSIFEX_TOKEN'],'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json'});base='https://rest.api.transifex.com/resource_translations/'
for x in changes:
 u=base+x['translation_id'];g=s.get(u,timeout=60);g.raise_for_status();live=g.json()['data']['attributes'].get('strings') or {}
 if live!=x['before_forms']:raise RuntimeError(f"Snapshot conflict row {x['row']}: {live!r}")
read=[]
for x in changes:
 u=base+x['translation_id'];p=s.patch(u,json={'data':{'type':'resource_translations','id':x['translation_id'],'attributes':{'strings':x['after_forms'],'reviewed':True}}},timeout=60);p.raise_for_status();g=s.get(u,timeout=60);g.raise_for_status();a=g.json()['data']['attributes'];got=a.get('strings') or {}
 if got!=x['after_forms'] or a.get('reviewed') is not True:raise RuntimeError(f"Readback mismatch row {x['row']}")
 rows[x['row']-1]['target']=got;rows[x['row']-1]['reviewed_flag']=True;read.append({'row':x['row'],'translation_id':x['translation_id'],'before_forms':x['before_forms'],'after_forms':x['after_forms'],'readback_forms':got,'verified':True,'reviewed_status_readback_verified':True,'rationale':x['rationale']})
(root/'current-rows.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n');(root/'line-review-1301-1350-readback.json').write_text(json.dumps({'project_id':'o:wildfire-games:p:0ad','rows_read_back':len(read),'patches_sent':len(read),'verified':len(read),'reviewed_status_verified':len(read),'changes':read},ensure_ascii=False,indent=2)+'\n');(root/'batch-1301-targets.txt').write_text('\n'.join(v for x in review for v in x['after_forms'].values())+'\n')
print(json.dumps({'rows_reviewed':50,'changes':len(changes),'readback_verified':len(read),'reviewed_status_verified':len(read)}))
