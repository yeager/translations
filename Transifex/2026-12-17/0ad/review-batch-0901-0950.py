import json,re
from pathlib import Path
import polib,requests
root=Path(__file__).parent;rows=json.loads((root/'current-rows.json').read_text());sel=rows[900:950]
fixes={
901:('”\\[Brutus] såg kvinnorna kämpa och dö tillsammans med männen med sådant mod att de inte gav ifrån sig ett enda skrik, ens mitt i blodbadet.” \\n— Brutus i Lusitanien under striderna mot Viriatus (Appianos från Alexandria, ”De spanska krigen”, 15)','Improves the sentence and uses established Swedish historical name forms.'),
902:('”Det jag önskar mina egna barn önskar jag alla människor.” \\n— Ashoka den store (”Kalingas klippinskrifter”)','Makes the sentence more concise and translates the inscription title.'),
903:('”Om ni romare väljer att härska över världen, måste då världen underkasta sig slaveri?” \\n— Caratacus, när han vädjade till kejsar Claudius om nåd i Rom (Tacitus, ”Annalerna”, 12.37)','Corrects the awkward question and localizes the work title.'),
904:('”Och var ska jag få tag på så många soldater?” \\n— Septimius Severus, frustrerad över svårigheten att hålla ordning på sina egna män och över gränskrigets hårda verklighet bland de nordliga stammarna i Britannien (Cassius Dio, ”Romersk historia”, band IX, bok LXXVI, avsnitt 11)','Repairs the awkward “frustrerad över ... den hårda verkligheten” attribution.'),
905:('Det här fusket kräver en numerisk parameter.','Uses a natural Swedish phrase for a game cheat parameter.'),
907:('Tryck %(hotkey)s för att växla den här menyn.','Fixes the missing boundary after the hotkey placeholder.'),
909:('Chatt','Uses the Swedish noun for the chat interface.'),
912:('%(hotkey)s: Öppna resultatskärmen.','Uses the established screen name rather than the abstract “sammandrag”.'),
913:('Spelrum','Uses a Swedish label for the multiplayer lobby.'),
914:('%(hotkey)s: Öppna flerspelarlobbyn utan att lämna spelet.','Removes the awkward “sidan för ... lobbyn” phrasing.'),
918:('%(hotkey)s: Ändra snabbtangenter.','Uses the same Swedish term as the menu label.'),
925:('Anslutningen till servern har autentiserats.','Uses a natural Swedish passive construction.'),
927:('Anslutningen till servern har gått förlorad.','Uses idiomatic Swedish for a lost connection.'),
929:('Synkroniserar spelet med de andra spelarna…','Replaces the awkward “spelupplägg” in this status message.'),
933:('Spelet är pausat av %(players)s','Makes the status grammatical and explicit.'),
934:('Spelet är pausat','Adds the verb needed for a natural Swedish status.'),
935:('Klicka för att fortsätta spelet','Uses idiomatic Swedish for a resume action.'),
}
review=[];changes=[]
for i,r in enumerate(sel,901):
 src=r['source'].get('other','');before=r['target'].get('other','')
 if i in fixes:after,reason=fixes[i]
 else:after=before;reason='Radgranskad rad för rad mot källtexten: betydelse, svenska, termer, skiljetecken och formatering fungerar.'
 # Fix known glossary choices within this interval.
 after=after.replace('Thucydides','Thukydides').replace('”Annales”','”Annalerna”')
 if '\\n— ' in src and '\\n— ' not in after:
  after=re.sub(r'\\\\n(?=[^\\\\])',r'\\\\n— ',after,count=1)
  if after!=before:reason+=' Restores the source em dash before the attribution.'
 dec='change' if after!=before else 'keep';x={'row':i,'resource':r['resource'],'resource_string_id':r['resource_string_id'],'translation_id':r['translation_id'],'source':src,'before':before,'after':after,'decision':dec,'rationale':reason};review.append(x)
 if dec=='change':changes.append(x.copy())
(root/'line-review-0901-0950.json').write_text(json.dumps({'project':'0 A.D.','project_id':'o:wildfire-games:p:0ad','source_order':[901,950],'rows_reviewed':50,'changes_proposed':len(changes),'rows':review},ensure_ascii=False,indent=2)+'\n')
po=polib.POFile();po.metadata={'Project-Id-Version':'0 A.D.','Language':'sv_SE','PO-Revision-Date':'2026-12-17 00:00+0000','Last-Translator':'Swedish review team','Language-Team':'Swedish <sv@li.org>','MIME-Version':'1.0','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit'}
for x in review:
 e=polib.POEntry(msgctxt=x['resource_string_id'],msgid=x['source'],msgstr=x['after']);
 if '%(' in x['source']:e.flags.append('python-format')
 po.append(e)
po.save(str(root/'batch-0901-0950.sv.po'))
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
(root/'current-rows.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n');(root/'line-review-0901-0950-readback.json').write_text(json.dumps({'project_id':'o:wildfire-games:p:0ad','rows_read_back':len(rb),'patches_sent':patches,'verified':len(rb),'reviewed_status_verified':len(rb),'changes':rb},ensure_ascii=False,indent=2)+'\n');(root/'batch-0901-targets.txt').write_text('\n'.join(x['after'] for x in changes)+'\n');print(json.dumps({'rows_reviewed':50,'changes':len(changes),'patches_sent':patches,'readback_verified':len(rb),'reviewed_status_verified':len(rb)}))
