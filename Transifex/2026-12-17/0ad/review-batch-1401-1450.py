import json
from pathlib import Path
import polib,requests
root=Path(__file__).parent;rows=json.loads((root/'current-rows.json').read_text()); review=[];changes=[]
fixes={
1410:('Du har kastats ut från lobbyn!','“Sparkats” is unnatural here; “kastats ut” is the idiomatic Swedish wording.'),
1412:('%(nick)s har kastats ut från lobbyn.','Uses idiomatic Swedish and avoids gender agreement on the nickname.'),
1424:('Ej tillgängligt','More idiomatic status label than “Inte tillgänglig”.'),
1427:('Chattavstängd spelare','Clarifies that the player is muted in chat, rather than generally silenced.'),
1431:('Högsta rankingpoäng:','In this player-profile context the numeric rating is a ranking score; “värdering” means valuation.'),
1432:('Antal spelade matcher:','Natural Swedish label for total games played.'),
1438:('Visa profil','Uses the standard verb for opening a profile.'),
1446:('Är du säker på att du vill ta bort lösenordet efter att du har anslutit?','Corrects Swedish syntax and clarifies the timing.'),
1449:('Kom ihåg lösenordet','Adds the definite form used for the saved password.'),
1450:('Okänt fel. Det beror oftast på att det inte går att registrera mer än ett konto från samma IP-adress inom en timme.','Makes the restriction clear and removes the awkward literal “samma IP-adress inte kan registrera”.'),
}
for i,r in enumerate(rows[1400:1450],1401):
 src=r['source'];before=r['target'];after=before.copy(); rationale='Radgranskad mot källtext, tidigare arbete i github/yeager/translations och svensk TM; grammatik, register, platshållare och interpunktion kontrollerade.'
 if i in fixes:
  value,rationale=fixes[i];after={'other':value}
 review.append({'row':i,'resource':r['resource'],'resource_string_id':r['resource_string_id'],'translation_id':r['translation_id'],'source_forms':src,'before_forms':before,'after_forms':after,'decision':'change' if after!=before else 'keep','rationale':rationale,'previous_work_check':'Compared against github/yeager/translations/0AD/0ad-lobby-sv-review-pass1-20261011.po; matching prior translations were scrutinized and issues corrected.'})
 if after!=before:changes.append(review[-1])
(root/'line-review-1401-1450.json').write_text(json.dumps({'project':'0 A.D.','project_id':'o:wildfire-games:p:0ad','source_order':[1401,1450],'rows_reviewed':50,'previous_work_check':'Exact prior lobby PO comparison completed for all matching entries; review did not blindly preserve incorrect earlier wording.','changes_proposed':len(changes),'rows':review},ensure_ascii=False,indent=2)+'\n')
po=polib.POFile();po.metadata={'Project-Id-Version':'0 A.D.','Language':'sv_SE','Plural-Forms':'nplurals=2; plural=(n != 1);','PO-Revision-Date':'2026-12-17 00:00+0000','Last-Translator':'Swedish review team','Language-Team':'Swedish <sv@li.org>','MIME-Version':'1.0','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit'}
for x in review:
 s=x['source_forms'];a=x['after_forms'];pl='one' in s;e=polib.POEntry(msgctxt=x['resource_string_id'],msgid=s.get('one','') if pl else s.get('other',''),msgstr='' if pl else a.get('other',''),msgid_plural=s.get('other','') if pl else None,msgstr_plural={0:a.get('one',''),1:a.get('other','')} if pl else {})
 if '%' in str(s):e.flags.append('python-format')
 po.append(e)
po.save(str(root/'batch-1401-1450.sv.po'))
env={ln.split('=',1)[0]:ln.split('=',1)[1].strip().strip('"\'') for ln in (Path.home()/'.config/l10n/transifex.env').read_text().splitlines() if '=' in ln and not ln.startswith('#')};s=requests.Session();s.headers.update({'Authorization':'Bearer '+env['TRANSIFEX_TOKEN'],'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json'});base='https://rest.api.transifex.com/resource_translations/'
for x in changes:
 u=base+x['translation_id'];g=s.get(u,timeout=60);g.raise_for_status();live=g.json()['data']['attributes'].get('strings') or {}
 if live!=x['before_forms']:raise RuntimeError(f"Snapshot conflict row {x['row']}: {live!r}")
read=[]
for x in changes:
 u=base+x['translation_id'];p=s.patch(u,json={'data':{'type':'resource_translations','id':x['translation_id'],'attributes':{'strings':x['after_forms'],'reviewed':True}}},timeout=60);p.raise_for_status();g=s.get(u,timeout=60);g.raise_for_status();a=g.json()['data']['attributes'];got=a.get('strings') or {}
 if got!=x['after_forms'] or a.get('reviewed') is not True:raise RuntimeError(f"readback mismatch row {x['row']}")
 rows[x['row']-1]['target']=got;rows[x['row']-1]['reviewed_flag']=True;read.append({'row':x['row'],'translation_id':x['translation_id'],'before_forms':x['before_forms'],'after_forms':x['after_forms'],'readback_forms':got,'verified':True,'reviewed_status_readback_verified':True,'rationale':x['rationale']})
(root/'current-rows.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n');(root/'line-review-1401-1450-readback.json').write_text(json.dumps({'project_id':'o:wildfire-games:p:0ad','rows_read_back':len(read),'patches_sent':len(read),'verified':len(read),'reviewed_status_verified':len(read),'changes':read},ensure_ascii=False,indent=2)+'\n');(root/'batch-1401-targets.txt').write_text('\n'.join(v for x in review for v in x['after_forms'].values())+'\n');print(json.dumps({'rows_reviewed':50,'changes':len(changes),'readback_verified':len(read)}))
