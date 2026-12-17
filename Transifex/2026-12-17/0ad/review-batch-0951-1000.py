import json
from pathlib import Path
import polib,requests
root=Path(__file__).parent;rows=json.loads((root/'current-rows.json').read_text());sel=rows[950:1000]
fixes={
952:('Chatt för allierade','Uses the clear, idiomatic category label.'),
953:('Chatt för fiender','Uses the same category-label structure as allied chat.'),
954:('Chatt för observatörer','Uses the same category-label structure and avoids a long compound.'),
955:('Privatchatt','Uses the standard Swedish compound.'),
958:('Skriv meddelandet du vill skicka.','Replaces the unidiomatic “meddelande att skicka”.'),
959:('Tryck %(hotkey)s för att öppna den allmänna chatten.','Uses a natural Swedish label for public chat.'),
961:('Tryck %(hotkey)s för att öppna chatten för allierade.','Fixes the incorrect adjective/article agreement.'),
962:('Tryck %(hotkey)s för att öppna den tidigare valda privata chatten.','Matches “previously selected” without implying recency.'),
963:('%(player)s håller på att återansluta till spelet.','Uses the present-progressive sense of “is starting to rejoin”.'),
964:('%(player)s håller på att ansluta till spelet.','Uses the present-progressive sense of “is starting to join”.'),
981:('Du och %(player)s är nu neutrala mot varandra.','Corrects the ungrammatical “neutral relation med”.'),
982:('%(player)s är nu din allierade.','Uses a natural Swedish relationship status.'),
984:('Du och %(player)s är nu neutrala mot varandra.','Corrects the ungrammatical “neutral relation med”.'),
988:('%(player)s går vidare till fasen %(phaseName)s.','Clarifies progression to a named game phase.'),
989:('Fasen %(phaseName)s för %(player)s har avbrutits.','Adds a Swedish head noun and clarifies the phase label.'),
990:('%(player)s har nått fasen %(phaseName)s.','Uses idiomatic Swedish for reaching a phase.'),
995:('%(icon)s%(player)s har skickat en signal.','Corrects “fackla”: in the game this is a map signal, not a torch.'),
996:('Klicka för att visa var signalen skickades.','Describes the map marker’s purpose without calling it a torch.'),
}
review=[];changes=[]
for i,r in enumerate(sel,951):
 src=r['source'].get('other','');before=r['target'].get('other','')
 if i in fixes:after,reason=fixes[i]
 else:after=before;reason='Radgranskad rad för rad mot källtexten: betydelse, svenska, termer, skiljetecken och formatering fungerar.'
 dec='change' if after!=before else 'keep';x={'row':i,'resource':r['resource'],'resource_string_id':r['resource_string_id'],'translation_id':r['translation_id'],'source':src,'before':before,'after':after,'decision':dec,'rationale':reason};review.append(x)
 if dec=='change':changes.append(x.copy())
(root/'line-review-0951-1000.json').write_text(json.dumps({'project':'0 A.D.','project_id':'o:wildfire-games:p:0ad','source_order':[951,1000],'rows_reviewed':50,'changes_proposed':len(changes),'rows':review},ensure_ascii=False,indent=2)+'\n')
po=polib.POFile();po.metadata={'Project-Id-Version':'0 A.D.','Language':'sv_SE','PO-Revision-Date':'2026-12-17 00:00+0000','Last-Translator':'Swedish review team','Language-Team':'Swedish <sv@li.org>','MIME-Version':'1.0','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit'}
for x in review:
 e=polib.POEntry(msgctxt=x['resource_string_id'],msgid=x['source'],msgstr=x['after']);
 if '%(' in x['source']:e.flags.append('python-format')
 po.append(e)
po.save(str(root/'batch-0951-1000.sv.po'))
E={line.split('=',1)[0]:line.split('=',1)[1].strip().strip('"\'') for line in (Path.home()/'.config/l10n/transifex.env').read_text().splitlines() if '=' in line and not line.startswith('#')};s=requests.Session();s.headers.update({'Authorization':'Bearer '+E['TRANSIFEX_TOKEN'],'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json'});rb=[];patches=0
for x in changes:
 url='https://rest.api.transifex.com/resource_translations/'+x['translation_id'];g=s.get(url,timeout=60);g.raise_for_status();a=g.json()['data']['attributes'];live=(a.get('strings') or {}).get('other','')
 if live==x['after']:
  if a.get('reviewed') is not True:p=s.patch(url,json={'data':{'type':'resource_translations','id':x['translation_id'],'attributes':{'reviewed':True}}},timeout=60);p.raise_for_status();patches+=1
 elif live==x['before']:
  p=s.patch(url,json={'data':{'type':'resource_translations','id':x['translation_id'],'attributes':{'strings':{'other':x['after']},'reviewed':True}}},timeout=60);p.raise_for_status();patches+=1
 else:raise RuntimeError('Conflict row '+str(x['row']))
 g=s.get(url,timeout=60);g.raise_for_status();a=g.json()['data']['attributes'];got=(a.get('strings') or {}).get('other','')
 if got!=x['after'] or a.get('reviewed') is not True:raise RuntimeError('Readback mismatch row '+str(x['row']))
 rows[x['row']-1]['target']={'other':got};rows[x['row']-1]['reviewed_flag']=True;rb.append({'row':x['row'],'translation_id':x['translation_id'],'before':x['before'],'after':x['after'],'readback':got,'verified':True,'patch_sent_this_script':got!=x['before'],'reviewed_flag':True,'reviewed_status_readback_verified':True,'rationale':x['rationale']})
(root/'current-rows.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n');(root/'line-review-0951-1000-readback.json').write_text(json.dumps({'project_id':'o:wildfire-games:p:0ad','rows_read_back':len(rb),'patches_sent':patches,'verified':len(rb),'reviewed_status_verified':len(rb),'changes':rb},ensure_ascii=False,indent=2)+'\n');(root/'batch-0951-targets.txt').write_text('\n'.join(x['after'] for x in changes)+'\n');print(json.dumps({'rows_reviewed':50,'changes':len(changes),'patches_sent':patches,'readback_verified':len(rb),'reviewed_status_verified':len(rb)}))
