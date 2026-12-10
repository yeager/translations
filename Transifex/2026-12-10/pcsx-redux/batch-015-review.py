import json, re, time
from pathlib import Path
import requests, polib
import xml.etree.ElementTree as ET

D = Path(__file__).parent
rows = json.loads((D / 'batch-015-candidates.json').read_text())
fixes = {
 '82940a53be19aa403b9606e76f77e703': ('Skuggning: platt', 'GPU-skuggningsläge; svensk löptext använder gemen efter kolon.'),
 '82c7195d587174870a84e608047cdcf2': ('Välj färg för skrivningar', 'RAM-visarens meny väljer färg som markerar skrivningar.'),
 '834eecfcf265993830204abfa9a9ff31': ('Visa Lua-inspektören', 'Översätter Inspector till svenska och behåller Lua som produktnamn.'),
 '83647e775b83698fb9d97d19b6693f47': ('Retur från allokeringsspåraren', 'Return avser retur i den tekniska allokeringsspåraren.'),
 '83a3cdbebbe62dfafa3ef355d050464c': ('Aktiverar sändning av processorns manifest\nfrån GDB-servern. Låt funktionen vara aktiverad om du\ninte vill ansluta IDA till servern, eftersom IDA har\nen bugg i sin manifesttolkare.', 'Gör inställningshjälpen naturlig och tydliggör att felet finns i IDA:s manifesttolkning.'),
 '83c55eb5a9f46dc46570434711ac702c': ('Visa ISO-bläddraren', 'ISO är filformatet och skrivs med versaler; bläddraren avser skivavbildningar.'),
 '84a5912d4d8a90a9e02010bd69011534': ('Utfyllnad av pseudoinstruktioner', 'Hjälptexten säger att funktionen lägger in en platshållare för den andra instruktionen.'),
 '85b7333253d4260f5c3a6aed2dfa3eb4': ('Rensa patchar', 'Avser patchar i ISO-bläddrarens patchlista, inte ändringar i allmänhet.'),
 '85d4c89d1753367b8f09f4a815e92dc1': ('Det gick inte att skapa blocket för delat bildskärmsminne\n', 'Felmeddelandet får naturlig ordföljd och behåller radbrytningen.'),
 '8685a7a28f503dea133e9b91b95a2174': ('50\u00a0% bakgrund + 50\u00a0% förgrund', 'GPU-loggens blandningsläge beskriver blandning av bakgrunds- och förgrundsfärg.'),
 '86a11c7e6bad6e8f05f1cf9460a11802': ('Använd alltid gittermönster för Gouraud-skuggade polygoner (långsammast)', 'Dithering återges med svensk fackterm gittermönster; Gouraud-shading med svensk fackterm.'),
 '8768a737adc54621ec73a77ba7032ee0': ('Redigera GPU-skuggprogram för OpenGL', 'Shader översätts konsekvent som skuggprogram; OpenGL och GPU är etablerade namn/förkortningar.'),
 '881fcc9d979a3f80f15a22ce55fa94dd': ('Färgväljare för läsmarkeringar', 'VRAM-visarens dialog väljer färgen för markering av läsningar.'),
 '88fb7466e3bea105893ab157fa3c5e63': ('Sök efter spelkontroller på nytt och läs in databasen för spelkontroller igen', 'Naturlig instruktion i stället för det engelsknära ”skanna om”.'),
 '8b0b7c1cc3c65e07cfaf5ee956fb5913': ('SBI-filen %s lästes in.\n', 'Naturligt statusmeddelande; formatplatshållare och radbrytning bevaras.'),
 '8c8cee2b4cc3f4a7def40fdbe37a1713': ('Karta över 8-bitars läsningar', 'Debuggerns karta markeras vid 8-bitars läsningar; samma mönster som tidigare granskade 32-bitarskartor.'),
 '8cb254b0b717b1eb4853c12a254e135b': ('Fel vid disassemblering', 'Svensk benämning på felet i disassembleringsvyn.'),
 '8d23198a2becb491560a086567f724d7': ('{}× MSAA', 'Svensk typografisk multiplikation; platshållare och etablerad grafikförkortning bevaras.'),
 '8e3de926beafb18b74ae147881bc7bd2': ('GDB-servern avvisar en brytpunkt vid %08x eftersom felsökaren är inaktiverad (använd -debugger)\n', 'Naturlig svensk feltext; adressplatshållare, kommandoflagga och radbrytning bevaras.'),
 '8c5ffddb59e04a9ea180c0eec817e32d': ('Importera en minneskortfil', 'Gör knapptexten naturligare och behåller betydelsen.'),
}
token = next(x.split('=', 1)[1].strip() for x in (Path.home()/'.config/l10n/transifex.env').read_text().splitlines() if x.startswith('TRANSIFEX_TOKEN='))
s = requests.Session(); s.headers.update({'Authorization':'Bearer '+token,'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json'})
base = 'https://rest.api.transifex.com/resource_translations/'
def get(r):
 q=s.get(base+r['translation_id'],timeout=60); q.raise_for_status(); return q.json()['data']
def target(d): return (d['attributes'].get('strings') or {}).get('other','')
if len(rows)!=50 or len({r['translation_id'] for r in rows})!=50: raise SystemExit('Bad candidate batch')
for r in rows:
 d=get(r)
 if target(d)!=r['target']: raise SystemExit('Stale live target '+r['translation_id'])
 key=r['translation_id'].split(':s:')[-1].split(':l:')[0]
 r['target_new'],r['note']=fixes.get(key,(r['target'],'Granskad rad för rad mot källtext, källkodskontext och svensk formulering; befintlig översättning fungerar.'))
def sig(t): return sorted(re.findall(r'%(?:\d+\$)?[-+#0]*(?:\d+|\*)?(?:\.(?:\d+|\*))?[hlLzjt]*[diuoxXfFeEgGaAcspn]|%\{[^}]+\}|\{[^{}]*\}|##\{[^}]*\}',t))
for r in rows:
 if sig(r['source'])!=sig(r['target_new']): raise SystemExit('Placeholder mismatch '+r['source'])
 if r['source'].count('\n')!=r['target_new'].count('\n'): raise SystemExit('Newline mismatch '+r['source'])
changed=[r for r in rows if r['target_new']!=r['target']]
for r in changed:
 q=s.patch(base+r['translation_id'],json={'data':{'id':r['translation_id'],'type':'resource_translations','attributes':{'strings':{'other':r['target_new']}}}},timeout=60); q.raise_for_status(); time.sleep(.2)
readback=[]
for r in rows:
 d=get(r); got=target(d)
 if got!=r['target_new']: raise SystemExit('Readback mismatch '+r['translation_id'])
 readback.append({'translation_id':r['translation_id'],'string_id':r['string_id'],'source':r['source'],'target_before':r['target'],'target_after':got,'verified':True,'reviewed_flag':d['attributes'].get('reviewed',False),'proofread_flag':d['attributes'].get('proofread',False)})
for r in rows: r.update(translation_readback_verified=True,review_decision='changed' if r['target_new']!=r['target'] else 'kept',reviewed_flag_set=False,proofread_flag_set=False)
(D/'batch-015-reviewed.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
(D/'batch-015-readback.json').write_text(json.dumps({'project':'pcsx-redux','resource_id':rows[0]['translation_id'].split(':s:')[0],'language':'l:sv','reviewed_rows':50,'updated_rows':len(changed),'verified_rows':50,'rows':readback},ensure_ascii=False,indent=2)+'\n')
(D/'batch-015-targets.txt').write_text('\n'.join(r['target_new'] for r in rows)+'\n'); (D/'batch-015-plain.txt').write_text('\n'.join(r['target_new'] for r in rows)+'\n')
oldpo=polib.pofile(str(Path(__file__).resolve().parents[4] / 'translations/PCSX-Redux/pcsx-redux-sv-reviewed-20261011.po')); quote=lambda x:json.dumps(x,ensure_ascii=False)
po='msgid ""\nmsgstr ""\n"Project-Id-Version: PCSX Redux\\n"\n"Language: sv\\n"\n"MIME-Version: 1.0\\n"\n"Content-Type: text/plain; charset=UTF-8\\n"\n"Content-Transfer-Encoding: 8bit\\n"\n\n'
for r in rows:
 e=next((x for x in oldpo if x.msgid==r['source']),None)
 if e:r['occurrences']=e.occurrences
 po+=''.join(f'#: {f}:{line}\n' for f,line in (r.get('occurrences') or []))+f"msgctxt {quote(r.get('context') or '')}\nmsgid {quote(r['source'])}\nmsgstr {quote(r['target_new'])}\n\n"
(D/'batch-015-reviewed.sv.po').write_text(po)
tm=Path('../../../../tools/swedish-tm/sv-transifex-pcsx-redux-reviewed-20261210.tmx'); tree=ET.parse(tm); body=tree.getroot().find('body'); ns={'xml':'http://www.w3.org/XML/1998/namespace'}
for r in rows:
 tu=next((x for x in body if x.findtext("prop[@type='x-transifex-id']")==r['translation_id']),None)
 if tu is None:
  tu=ET.SubElement(body,'tu'); ET.SubElement(tu,'prop',type='x-project').text='pcsx-redux'; ET.SubElement(tu,'prop',type='x-resource').text='i18n/pcsx-redux.pot (main)'; ET.SubElement(tu,'prop',type='x-transifex-id').text=r['translation_id']; ET.SubElement(tu,'prop',type='x-reviewed-by').text='svlang-assisted-human-line-review'
  for lang,text in [('en',r['source']),('sv',r['target_new'])]:
   tuv=ET.SubElement(tu,'tuv',{'{http://www.w3.org/XML/1998/namespace}lang':lang}); ET.SubElement(tuv,'seg').text=text
 else: tu.find("tuv[@xml:lang='sv']",ns).find('seg').text=r['target_new']
ET.indent(tree,space='  '); tree.write(tm,encoding='utf-8',xml_declaration=True)
livep=D/'live-rows.json'; live=json.loads(livep.read_text()); idx={x['translation_id']:x for x in live}
for r in rows: idx[r['translation_id']]['target']=r['target_new']
livep.write_text(json.dumps(live,ensure_ascii=False,indent=2)+'\n')
summary={'project':'PCSX Redux','resource':'i18n/pcsx-redux.pot (main)','batch':15,'reviewed_this_batch':50,'updated_this_batch':len(changed),'verified_by_api':50,'reviewed_flag_set':False,'proofread_flag_set':False,'previous_total_reviewed':715,'total_reviewed':765,'source_total':1266,'remaining_unreviewed':501,'format_checks':'passed','qa_pending':True}
(D/'batch-015-summary.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2)+'\n')
print('REVIEWED=50 UPDATED='+str(len(changed))+' API_READBACK=50')
