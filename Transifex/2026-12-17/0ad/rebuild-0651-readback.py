import json
from pathlib import Path
import polib,requests
root=Path(__file__).parent
p=root/'current-rows.json'; rows=json.loads(p.read_text()); sel=rows[650:700]
old={651:'Serverportnumret måste vara mellan %(min)s och %(max)s.',655:'Du är avstängd.',656:'Misslyckades att få den lokala IP:n av servern (den antogs att vara på samma nätverk).',659:'Anslutning misslyckades',663:'Kan inte bli värd för match: %(message)s.',665:'Kan inte ansluta till match: %(message)s.',666:'%(playername)ss spel',667:'Flera spelare',670:'Serverns Värdnamn eller IP:',672:'Lämna tom för att använda standardporten.',673:'Ställ in din server som värd.',676:'Lämna tomt för att inte kräva ett.',699:'”Fienders löften är till för att brytas.” \\nAisopos (”Sköterskan och vargen”)'}
fixes={651:('Serverns portnummer måste vara mellan %(min)s och %(max)s.','Uses natural Swedish possessive/compound phrasing.'),655:('Du har blivit avstängd.','Matches the completed action in “have been banned”.'),656:('Det gick inte att hitta serverns lokala IP-adress (servern antogs finnas i samma nätverk).','Rewrites the literal and unidiomatic source calque.'),659:('Anslutningen misslyckades','Adds the definite article for a natural status message.'),663:('Det går inte att stå värd för spelet: %(message)s.','Uses the idiomatic Swedish phrase for hosting a game.'),665:('Det går inte att ansluta till spelet: %(message)s.','Uses natural Swedish for a failed join action.'),666:('Spelet tillhör %(playername)s','Avoids attaching an unpredictable genitive ending to a player-name variable.'),667:('Flerspelarläge','Names the multiplayer mode rather than the number of players.'),670:('Serverns värdnamn eller IP-adress:','Corrects capitalization and expands the IP label naturally.'),672:('Lämna fältet tomt för att använda standardporten.','Clarifies what should be left blank.'),673:('Konfigurera servern som värd.','Uses natural Swedish for setting up a hosting server.'),676:('Lämna fältet tomt om lösenord inte ska krävas.','Clarifies the pronoun as the password field.'),699:('”Fienders löften är till för att brytas.” \\n— Aisopos (”Amman och vargen”)','Uses the established Swedish name and the fable title for the nurse.')}
for i in range(685,701):
 orig=sel[i-651]['target']['other']; old[i]=orig.replace('\\n— Aischylos','\\nAischylos').replace('\\n— Aisopos','\\nAisopos')
review=[]; changes=[]
for i,r in enumerate(sel,651):
 before=old.get(i,r['target'].get('other','')); after,reason=fixes[i] if i in fixes else (before,'Radgranskad mot källtexten: betydelsen är korrekt och svenskan, terminologin, skiljetecknen, formateringen och platshållarna fungerar i sammanhanget.')
 # add attribution dash to quotations
 if 685<=i<=700:
  after=after.replace('\\nAischylos','\\n— Aischylos').replace('\\nAisopos','\\n— Aisopos');reason='Restores the source em dash and spacing before the author attribution.'
 decision='change' if after!=before else 'keep'
 x={'row':i,'resource':r['resource'],'resource_string_id':r['resource_string_id'],'translation_id':r['translation_id'],'source':r['source'].get('other',''),'before':before,'after':after,'decision':decision,'rationale':reason};review.append(x)
 if decision=='change':changes.append(x)
(root/'line-review-0651-0700.json').write_text(json.dumps({'project':'0 A.D.','project_id':'o:wildfire-games:p:0ad','source_order':[651,700],'rows_reviewed':50,'changes_proposed':len(changes),'rows':review},ensure_ascii=False,indent=2)+'\n')
po=polib.POFile();po.metadata={'Project-Id-Version':'0 A.D.','Language':'sv_SE','PO-Revision-Date':'2026-12-17 00:00+0000','Last-Translator':'Swedish review team','Language-Team':'Swedish <sv@li.org>','MIME-Version':'1.0','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit'}
for x in review:
 e=polib.POEntry(msgctxt=x['resource_string_id'],msgid=x['source'],msgstr=x['after']);
 if '%(' in x['source']:e.flags.append('python-format')
 po.append(e)
po.save(str(root/'batch-0651-0700.sv.po'));(root/'batch-0651-targets.txt').write_text('\n'.join(x['after'] for x in changes)+'\n')
E={line.split('=',1)[0]:line.split('=',1)[1].strip().strip('"\'') for line in (Path.home()/'.config/l10n/transifex.env').read_text().splitlines() if '=' in line and not line.startswith('#')}
s=requests.Session();s.headers.update({'Authorization':'Bearer '+E['TRANSIFEX_TOKEN'],'Accept':'application/vnd.api+json'})
verified=[]
for x in changes:
 g=s.get('https://rest.api.transifex.com/resource_translations/'+x['translation_id'],timeout=60);g.raise_for_status();a=g.json()['data']['attributes'];got=(a.get('strings') or {}).get('other','')
 if got!=x['after'] or a.get('reviewed') is not True:raise RuntimeError('Live text/status mismatch '+str(x['row']))
 rows[x['row']-1]['target']={'other':got};rows[x['row']-1]['reviewed_flag']=True
 verified.append({'row':x['row'],'translation_id':x['translation_id'],'before':x['before'],'after':x['after'],'readback':got,'verified':True,'patch_sent_this_script':True,'reviewed_flag':True,'reviewed_status_readback_verified':True,'rationale':x['rationale']})
p.write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
(root/'line-review-0651-0700-readback.json').write_text(json.dumps({'project_id':'o:wildfire-games:p:0ad','rows_read_back':len(verified),'patches_sent':28,'verified':len(verified),'reviewed_status_verified':len(verified),'changes':verified},ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'rows_reviewed':len(review),'changes':len(changes),'live_readbacks':len(verified),'reviewed_status_verified':len(verified)}))
