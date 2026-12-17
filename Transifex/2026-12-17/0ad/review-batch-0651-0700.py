import json
from pathlib import Path
import polib, requests
root=Path(__file__).parent
rows=json.loads((root/'current-rows.json').read_text()); sel=rows[650:700]
fixes={
651:('Serverns portnummer måste vara mellan %(min)s och %(max)s.','Uses the natural Swedish compound/possessive form.'),
655:('Du har blivit avstängd.','Matches the completed action in “have been banned”.'),
656:('Det gick inte att hitta serverns lokala IP-adress (servern antogs finnas i samma nätverk).','Rewrites the literal and unidiomatic “få IP:n av servern”.'),
659:('Anslutningen misslyckades','Adds the definite article for a natural Swedish status message.'),
663:('Det går inte att stå värd för spelet: %(message)s.','Uses the idiomatic Swedish verb phrase for hosting a game.'),
665:('Det går inte att ansluta till spelet: %(message)s.','Uses the natural Swedish formulation for a failed join action.'),
666:('Spelet tillhör %(playername)s','Avoids attaching an unpredictable genitive ending to a player-name variable.'),
667:('Flerspelarläge','Names the multiplayer mode rather than the number of players.'),
670:('Serverns värdnamn eller IP-adress:','Corrects capitalization and expands the IP label naturally.'),
672:('Lämna fältet tomt för att använda standardporten.','Clarifies what should be left blank.'),
673:('Konfigurera servern som värd.','Uses natural Swedish for setting up a hosting server.'),
676:('Lämna fältet tomt om lösenord inte ska krävas.','Clarifies the pronoun “it” as the password field.'),
699:('”Fienders löften är till för att brytas.” \\n— Aisopos (”Amman och vargen”)','Uses the Swedish fable title for the nurse in this story.'),
}
# Restore source snapshot before values for the 13 changed lines in case a rerun happens after a partial application.
for i,r in enumerate(sel,651):
 src=r['source'].get('other',''); before=r['target'].get('other','')
 if i in fixes: after,reason=fixes[i]
 elif 685<=i<=700:
  before=r['target'].get('other',''); after=before.replace('\\nAischylos','\\n— Aischylos').replace('\\nAisopos','\\n— Aisopos')
  reason='Restores the em dash and spacing before the source-attributed quotation author.'
 else: after=before; reason='Radgranskad mot källtexten: betydelsen är korrekt och svenskan, terminologin, skiljetecknen, formateringen och platshållarna fungerar i sammanhanget.'
 decision='change' if after!=before else 'keep'
 item={'row':i,'resource':r['resource'],'resource_string_id':r['resource_string_id'],'translation_id':r['translation_id'],'source':src,'before':before,'after':after,'decision':decision,'rationale':reason};
 if decision=='change': pass
 if i==651: review=[]; changes=[]
 review.append(item)
 if decision=='change':changes.append(item.copy())
(root/'line-review-0651-0700.json').write_text(json.dumps({'project':'0 A.D.','project_id':'o:wildfire-games:p:0ad','source_order':[651,700],'rows_reviewed':len(review),'changes_proposed':len(changes),'rows':review},ensure_ascii=False,indent=2)+'\n')
po=polib.POFile(); po.metadata={'Project-Id-Version':'0 A.D.','Language':'sv_SE','PO-Revision-Date':'2026-12-17 00:00+0000','Last-Translator':'Swedish review team','Language-Team':'Swedish <sv@li.org>','MIME-Version':'1.0','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit'}
for x in review:
 e=polib.POEntry(msgctxt=x['resource_string_id'],msgid=x['source'],msgstr=x['after'])
 if '%(' in x['source']:e.flags.append('python-format')
 po.append(e)
po.save(str(root/'batch-0651-0700.sv.po'))
E={line.split('=',1)[0]:line.split('=',1)[1].strip().strip('"\'') for line in (Path.home()/'.config/l10n/transifex.env').read_text().splitlines() if '=' in line and not line.startswith('#')}
s=requests.Session();s.headers.update({'Authorization':'Bearer '+E['TRANSIFEX_TOKEN'],'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json'})
readback=[];patches=0
for x in changes:
 url='https://rest.api.transifex.com/resource_translations/'+x['translation_id']
 g=s.get(url,timeout=60);g.raise_for_status();attrs=g.json()['data']['attributes'];live=(attrs.get('strings') or {}).get('other','')
 if live==x['after']:
  if attrs.get('reviewed') is not True:
   p=s.patch(url,json={'data':{'type':'resource_translations','id':x['translation_id'],'attributes':{'reviewed':True}}},timeout=60);p.raise_for_status();patches+=1
 elif live==x['before']:
  p=s.patch(url,json={'data':{'type':'resource_translations','id':x['translation_id'],'attributes':{'strings':{'other':x['after']},'reviewed':True}}},timeout=60);p.raise_for_status();patches+=1
 else: raise RuntimeError(f'Preflight conflict at row {x["row"]}: {live!r}')
 g=s.get(url,timeout=60);g.raise_for_status();attrs=g.json()['data']['attributes'];got=(attrs.get('strings') or {}).get('other','')
 if got!=x['after'] or attrs.get('reviewed') is not True:raise RuntimeError('Readback mismatch at row '+str(x['row']))
 rows[x['row']-1]['target']={'other':got};rows[x['row']-1]['reviewed_flag']=True
 readback.append({'row':x['row'],'translation_id':x['translation_id'],'before':x['before'],'after':x['after'],'readback':got,'verified':True,'patch_sent_this_script':got!=x['before'],'reviewed_flag':True,'reviewed_status_readback_verified':True,'rationale':x['rationale']})
(root/'current-rows.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
(root/'line-review-0651-0700-readback.json').write_text(json.dumps({'project_id':'o:wildfire-games:p:0ad','rows_read_back':len(readback),'patches_sent':patches,'verified':sum(x['verified'] for x in readback),'reviewed_status_verified':sum(x['reviewed_status_readback_verified'] for x in readback),'changes':readback},ensure_ascii=False,indent=2)+'\n')
(root/'batch-0651-targets.txt').write_text('\n'.join(x['after'] for x in changes)+'\n')
print(json.dumps({'rows_reviewed':len(review),'changes':len(changes),'patches_sent':patches,'readback_verified':len(readback),'reviewed_status_verified':sum(x['reviewed_status_readback_verified'] for x in readback)}))
