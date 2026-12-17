import json
from pathlib import Path
import polib, requests
root=Path(__file__).parent
rows=json.loads((root/'current-rows.json').read_text());sel=rows[400:450]
fixes={
 401:('Demetrios II Nikator','NE uses the Swedish form Demetrios II Nikator.'),
 410:('Agesilaos','NE uses the Greek form Agesilaos.'),
 414:('Archidamos','NE uses the Greek form Archidamos.'),
 415:('Kleomenes','Uses Swedish/Greek form with initial K.'),
 421:('Gylippos','Uses Greek transliteration rather than the Latinized English form.'),
 425:('Det akemenidiska riket, även känt som det första persiska riket, var ett av antikens största imperier. När det var som störst sträckte det sig från Indusdalen i öster till Grekland i väster. Akemeniderna banade väg för imperiebyggandet i den antika världen. De lyckades införa ett centraliserat styre över många folk med skilda seder, lagar, religioner och språk och byggde upp en kosmopolitisk armé med förband från vart och ett av dessa folk.','Replaces the awkward calque “pionjärer inom ... imperiebyggande” with idiomatic Swedish and preserves the historical claim.'),
 431:('Kartago, en stadsstat i dagens Tunisien, var en mäktig aktör i västra Medelhavet och kom så småningom att behärska stora delar av Nordafrika och dagens Spanien under 300-talet f.Kr. Kartagos sjömän hörde till de främsta på öppet hav och var mästare på sjöhandel. De satte in krigselefanter med torn på slagfältet med skrämmande effekt och hade så starka försvarsmurar att ingen lyckades bryta igenom dem.','Uses the idiomatic compound “sjöhandel” for “naval trade”.'),
 440:('Iberierna var ett folk med okänt ursprung och ett språk som ännu inte har kunnat tydas. De hade en stark ryttartradition och goda kunskaper i metallbearbetning och levde relativt fredligt. Vanligen deltog de i andras krig som legosoldater. När Rom försökte ta deras land och frihet gjorde de dock envist motstånd med nyskapande gerillataktik och brinnande kastspjut.','“Horsemanship” means riding skill, not horse care; “javelins” are translated as thrown spears.'),
 444:('Makedonien var ett antikt grekiskt kungarike i nordöstra delen av den grekiska halvön. Under Alexander den stores ledning erövrade makedonska styrkor och deras allierade större delen av den för dem kända världen, däribland Egypten, Persien och delar av den indiska subkontinenten. Därigenom spreds grekisk och österländsk kultur under lång tid framöver.','Corrects “Hellenic” to “Greek”; “Hellenistic” refers to the distinct historical period/culture.'),
 447:('Ptoleméer','Uses the Swedish form ptoleméer, with capitalization for this faction label.'),
}
review=[];changes=[]
for i,r in enumerate(sel,401):
 src=r['source'].get('other','');before=r['target'].get('other','')
 if i in fixes:after,reason=fixes[i];decision='change' if after!=before else 'keep'
 else:after=before;reason='Radgranskad mot källtexten: betydelsen är korrekt och svenskan, terminologin, skiljetecknen, formateringen och platshållarna fungerar i sammanhanget.';decision='keep'
 item={'row':i,'resource':r['resource'],'resource_string_id':r['resource_string_id'],'translation_id':r['translation_id'],'source':src,'before':before,'after':after,'decision':decision,'rationale':reason};review.append(item)
 if decision=='change':changes.append(item.copy())
(root/'line-review-0401-0450.json').write_text(json.dumps({'project':'0 A.D.','project_id':'o:wildfire-games:p:0ad','source_order':[401,450],'rows_reviewed':len(review),'changes_proposed':len(changes),'rows':review},ensure_ascii=False,indent=2)+'\n')
po=polib.POFile();po.metadata={'Project-Id-Version':'0 A.D.','Language':'sv_SE','MIME-Version':'1.0','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit'}
for x in review:
 e=polib.POEntry(msgctxt=x['resource_string_id'],msgid=x['source'],msgstr=x['after'])
 if '%(' in x['source']:e.flags.append('python-format')
 po.append(e)
po.save(str(root/'batch-0401-0450.sv.po'))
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
 else:raise RuntimeError('Preflight conflict at row '+str(x['row']))
 g=s.get(url,timeout=60);g.raise_for_status();attrs=g.json()['data']['attributes'];got=(attrs.get('strings') or {}).get('other','')
 if got!=x['after']:raise RuntimeError('Readback mismatch at row '+str(x['row']))
 if attrs.get('reviewed') is not True:raise RuntimeError('Reviewed status mismatch at row '+str(x['row']))
 rows[x['row']-1]['target']={'other':got};rows[x['row']-1]['reviewed_flag']=True
 readback.append({'row':x['row'],'translation_id':x['translation_id'],'before':x['before'],'after':x['after'],'readback':got,'verified':True,'patch_sent_this_script':got!=x['before'],'reviewed_flag':True,'reviewed_status_readback_verified':True,'rationale':x['rationale']})
(root/'current-rows.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
(root/'line-review-0401-0450-readback.json').write_text(json.dumps({'project_id':'o:wildfire-games:p:0ad','rows_read_back':len(readback),'patches_sent':patches,'verified':sum(x['verified'] for x in readback),'reviewed_status_verified':sum(x['reviewed_status_readback_verified'] for x in readback),'changes':readback},ensure_ascii=False,indent=2)+'\n')
(root/'batch-0401-targets.txt').write_text('\n'.join(x['after'] for x in changes)+'\n')
(root/'source-evidence-0401-0450.json').write_text(json.dumps({'sources':[{'url':'https://www.ne.se/uppslagsverk/skola/avancerad/demetrios-ii-%28nikator-seleukidisk-kung-d-125-fkr%29','supports':'Demetrios II Nikator.'},{'url':'https://www.ne.se/uppslagsverk/skola/avancerad/agesilaos','supports':'Agesilaos.'},{'url':'https://www.ne.se/uppslagsverk/skola/avancerad/archidamos-iii','supports':'Archidamos.'},{'url':'https://www.ne.se/uppslagsverk/encyklopedi/lang/britoner','supports':'Britons are “britanner”; reviewed target is already correct.'},{'url':'https://www.ne.se/uppslagsverk/skola/avancerad/ptolemeiska-riket','supports':'Ptolemies/ptoleméer form.'}]},ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'rows_reviewed':len(review),'changes':len(changes),'patches_sent':patches,'readback_verified':sum(x['verified'] for x in readback),'reviewed_status_verified':sum(x['reviewed_status_readback_verified'] for x in readback)}))
