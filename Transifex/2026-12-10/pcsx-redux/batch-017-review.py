import json,re,time
from pathlib import Path
import requests,polib
import xml.etree.ElementTree as ET
D=Path(__file__).parent
rows=json.loads((D/'batch-017-candidates.json').read_text())
fixes={
 '9aa34770e312cc9a9aa873ab812b463e':('Zooma','Svenskt verb för att ändra förstoringsgrad.'),
 '9aab243bf9ebd607b40e7c528a7cb688':('VRAM-visare #','Etablerad förkortning skrivs med versaler; visarnamnet behålls.'),
 '9b2b929fd3850c679405977dd48c452f':('Visa huvudvisaren för VRAM','Naturligare benämning på huvudfönstret för VRAM-visaren.'),
 '9b6e30c55232bb6da15156f70865410f':('Välj färg för pixelrutnätet','Färgväljaren styr pixelrutnätet i VRAM-visaren.'),
 '9c19ff5d4a2961a0d7cdf80f94ebcee6':('GDB-server-spårning','Svensk term för trace; GDB behålls som verktygsnamn.'),
 '9ce04a5715756f9c0fece348db9b7da1':('Upprepa','Kort och idiomatisk knapp/inställningstext för loopad uppspelning.'),
 '9d05feae6224646b7f139219721b81b1':('Trådram','Svensk grafikterm för visning av polygonernas kanter.'),
 '9d4b0d10464c4ccca402af8004e184a6':('100\u00a0% bakgrund + 25\u00a0% förgrund','GPU-loggens blandningsläge anger bakgrunds- och förgrundsfärg.'),
 '9d9bdbbc2ef789ea49decdca041de817':('Karta över 16-bitars läsningar','Debuggerns karta visar 16-bitars läsningar.'),
 '9eb5577ff4d491e08c6918ca37d8ca7d':('Sök igenom sektorglapp efter dolda filer','ISO-bläddraren söker igenom sektorglapp efter dolda filer.'),
 '9ef5c42b307d36e3a756a5b6890e1ae1':('Standardskuggprogram','Shader översätts som skuggprogram.'),
 '9f71ec4b5266bdb9ea2edd87c01b23c9':('Filen är inte en GPU-fångstfil.','Överensstämmer med att GPU-dumpen är en inspelad GPU-fångst.'),
 'a00a5cf0d57bbbca61b5f07af408b115':('Brytpunktsvillkor uppfyllt! Typ: %s, läsning: %d, villkorsvärde: %d\n','Gör loggtexten begriplig och översätter condVal; formatplatshållare/radbrytning bevaras.'),
 'a00e928137b2abff1e2df2ec93b00ee7':('Pixelskuggprogram','Svensk sammansättning för pixel shader.'),
 'a05f89242bb26333ebac665e1d952aaa':('Visa i minnesredigeraren##{}','Bevarar den dolda ImGui-ID-platshållaren.'),
 'a17880ea0498d4cb8f0e7908947c8a8a':('Filändelser:','Extensions avser filändelser i filvisaren.'),
 'a19a5fec520d11a6243b42eb9c68213f':('Fyllvärde för minne','Kort svensk etikett för värdet som fyller minnesområdet.'),
 'a219841fd7fddcd48f5eee4553046d10':('Bakände','Svensk datorterm för backend.'),
 'a23b8b6e1992dc40fc2f9e3f20308308':('Markera när pekaren förs över','Beskriver markering vid hover med tydlig svensk formulering.'),
 'a359333a798220e44843457854e82485':('Det gick inte att läsa in tillstånd från {}','Naturligt felmeddelande; platshållaren bevaras.'),
 'a38f6bd5bb040c14c8aa2fe18792f4f7':('Interpolering','Svensk teknisk term; tidigare måltext var oöversatt.'),
 'a3d59111ea45d11e41326b277f377b9b':('Visa minneskorrigeringar','Källkoden visar att detta visar minnespatchar; välj svensk term.'),
 'a47d76f0904387f42b13b3421ceb8e2b':('Ta bort NOP-korrigering','Beskriver den särskilda NOP-minneskorrigeringen utan engelska substantivet patch.'),
 'a4840c769f436ae92c071483c92aa86f':('Tangentbordets returtangent','Svensk beteckning för Enter-tangenten.'),
 'a503042ea6b7d00dc9be24bc923626ee':('100\u00a0% bakgrund + 100\u00a0% förgrund','GPU-loggens blandningsläge anger bakgrunds- och förgrundsfärg.'),
 'a5b6a14aafaa5616fb20c712fc15eb6b':('Lägg till ett litet synligt hack som markerar instruktioner i fördröjningsplatsen efter ett hopp.','Förklarar branch delay slot begripligt och undviker den felaktiga översättningen ”gren”.'),
 'a5fd04491d39f3ffc528d70f5fea02a7':('Behåll infällda','Naturligt kort kommando för paneler som ska förbli infällda.'),
}
token=next(x.split('=',1)[1].strip() for x in (Path.home()/'.config/l10n/transifex.env').read_text().splitlines() if x.startswith('TRANSIFEX_TOKEN='))
s=requests.Session();s.headers.update({'Authorization':'Bearer '+token,'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json'})
base='https://rest.api.transifex.com/resource_translations/'
def get(r):
 q=s.get(base+r['translation_id'],timeout=60);q.raise_for_status();return q.json()['data']
def target(d):return (d['attributes'].get('strings') or {}).get('other','')
if len(rows)!=50 or len({r['translation_id'] for r in rows})!=50:raise SystemExit('Bad or duplicate candidates')
for r in rows:
 d=get(r)
 if target(d)!=r['target']:raise SystemExit('Stale live target '+r['translation_id'])
 key=r['translation_id'].split(':s:')[-1].split(':l:')[0]
 r['target_new'],r['note']=fixes.get(key,(r['target'],'Granskad rad för rad mot källtext, källkodskontext och svensk formulering; befintlig översättning fungerar.'))
def sig(t):return sorted(re.findall(r'%(?:\d+\$)?[-+#0]*(?:\d+|\*)?(?:\.(?:\d+|\*))?[hlLzjt]*[diuoxXfFeEgGaAcspn]|%\{[^}]+\}|\{[^{}]*\}|##\{[^}]*\}',t))
for r in rows:
 if sig(r['source'])!=sig(r['target_new']):raise SystemExit('Placeholder mismatch '+r['source'])
 if r['source'].count('\n')!=r['target_new'].count('\n'):raise SystemExit('Newline mismatch '+r['source'])
changed=[r for r in rows if r['target_new']!=r['target']]
for r in changed:
 q=s.patch(base+r['translation_id'],json={'data':{'id':r['translation_id'],'type':'resource_translations','attributes':{'strings':{'other':r['target_new']}}}},timeout=60);q.raise_for_status();time.sleep(.2)
readback=[]
for r in rows:
 d=get(r);got=target(d)
 if got!=r['target_new']:raise SystemExit('Readback mismatch '+r['translation_id'])
 readback.append({'translation_id':r['translation_id'],'string_id':r['string_id'],'source':r['source'],'target_before':r['target'],'target_after':got,'verified':True,'reviewed_flag':d['attributes'].get('reviewed',False),'proofread_flag':d['attributes'].get('proofread',False)})
for r in rows:r.update(translation_readback_verified=True,review_decision='changed' if r['target_new']!=r['target'] else 'kept',reviewed_flag_set=False,proofread_flag_set=False)
(D/'batch-017-reviewed.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
(D/'batch-017-readback.json').write_text(json.dumps({'project':'pcsx-redux','resource_id':rows[0]['translation_id'].split(':s:')[0],'language':'l:sv','reviewed_rows':50,'updated_rows':len(changed),'verified_rows':50,'rows':readback},ensure_ascii=False,indent=2)+'\n')
(D/'batch-017-targets.txt').write_text('\n'.join(r['target_new'] for r in rows)+'\n');(D/'batch-017-plain.txt').write_text('\n'.join(r['target_new'] for r in rows)+'\n')
root=Path(__file__).resolve().parents[4];oldpo=polib.pofile(str(root/'translations/PCSX-Redux/pcsx-redux-sv-reviewed-20261011.po'));quote=lambda x:json.dumps(x,ensure_ascii=False)
po='msgid ""\nmsgstr ""\n"Project-Id-Version: PCSX Redux\\n"\n"Language: sv\\n"\n"MIME-Version: 1.0\\n"\n"Content-Type: text/plain; charset=UTF-8\\n"\n"Content-Transfer-Encoding: 8bit\\n"\n\n'
for r in rows:
 e=next((x for x in oldpo if x.msgid==r['source']),None);r['occurrences']=e.occurrences if e else []
 po+=''.join(f'#: {f}:{line}\n' for f,line in r['occurrences'])+f"msgctxt {quote(r.get('context') or '')}\nmsgid {quote(r['source'])}\nmsgstr {quote(r['target_new'])}\n\n"
(D/'batch-017-reviewed.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n');(D/'batch-017-reviewed.sv.po').write_text(po)
tm=root/'tools/swedish-tm/sv-transifex-pcsx-redux-reviewed-20261210.tmx';tree=ET.parse(tm);body=tree.getroot().find('body');ns={'xml':'http://www.w3.org/XML/1998/namespace'}
for r in rows:
 tu=next((x for x in body if x.findtext("prop[@type='x-transifex-id']")==r['translation_id']),None)
 if tu is None:
  tu=ET.SubElement(body,'tu');ET.SubElement(tu,'prop',type='x-project').text='pcsx-redux';ET.SubElement(tu,'prop',type='x-resource').text='i18n/pcsx-redux.pot (main)';ET.SubElement(tu,'prop',type='x-transifex-id').text=r['translation_id'];ET.SubElement(tu,'prop',type='x-reviewed-by').text='svlang-assisted-human-line-review'
  for lang,text in [('en',r['source']),('sv',r['target_new'])]:
   tuv=ET.SubElement(tu,'tuv',{'{http://www.w3.org/XML/1998/namespace}lang':lang});ET.SubElement(tuv,'seg').text=text
 else:tu.find("tuv[@xml:lang='sv']",ns).find('seg').text=r['target_new']
ET.indent(tree,space='  ');tree.write(tm,encoding='utf-8',xml_declaration=True)
livep=D/'live-rows.json';live=json.loads(livep.read_text());idx={x['translation_id']:x for x in live}
for r in rows:idx[r['translation_id']]['target']=r['target_new']
livep.write_text(json.dumps(live,ensure_ascii=False,indent=2)+'\n')
summary={'project':'PCSX Redux','resource':'i18n/pcsx-redux.pot (main)','batch':17,'reviewed_this_batch':50,'updated_this_batch':len(changed),'verified_by_api':50,'reviewed_flag_set':False,'proofread_flag_set':False,'previous_total_reviewed':815,'total_reviewed':865,'source_total':1266,'remaining_unreviewed':401,'format_checks':'passed','qa_pending':True}
(D/'batch-017-summary.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2)+'\n')
print('REVIEWED=50 UPDATED='+str(len(changed))+' API_READBACK=50')
