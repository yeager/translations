import json,re,time
from pathlib import Path
import requests,polib
import xml.etree.ElementTree as ET
D=Path(__file__).parent
rows=json.loads((D/'batch-016-candidates.json').read_text())
fixes={
 '8eb9573863056fd4f11c9cad2c828205':('Spara GPU-fångst','Källkoden visar att detta sparar en GPU-inspelning med VRAM och GPU-tillstånd.'),
 '8ecf3037816ef3bea9815ed65a96c42a':('Läste in %i byte till EXP1 från filen: %s\n','Bevarar kolon, filplatshållare och radbrytning; tekniskt minnesnamn EXP1 lämnas oförändrat.'),
 '8efdecbd57c24f1909e1b4a0e43391cd':('Gå till minnesredigeraren #%d','Naturlig instruktion; formatplatshållaren bevaras.'),
 '8f578b54cfaaccd5c96d2b0e82b07445':('Söktyp','Minnesgränssnittets alternativ väljer typ av sökning.'),
 '8f74dfc67effe0a6508f467ef1f2c326':('Återställ allt','Naturlig knapptext för att återställa alla inställningar.'),
 '8f94badd0beff0716ba9caff367b896e':('Filen {}({}) kopierades från kort {} till kort {}','Gör statusmeddelandet naturligt och behåller samtliga platshållare.'),
 '8f9c0acee2d161e0eed33f6bc3ad98b9':('Läspaus','Lokaliserar etiketten för en pausande läsbrytpunkt.'),
 '8fcbbe8331a674a1538f50bc7bf06d3c':('Spelsetikett: %s','GAME Label är skivavbildningens spel-/skivetikett; formatplatshållaren bevaras.'),
 '9092915185e1bfea90140519a454fd0c':('Större än','Brytpunktsjämförelse för värden som är större än villkorsvärdet.'),
 '90b4ca5a509d3c83ed25ab55f1c8e682':('Visa exekvering','RAM-visaren kan visa vilka områden som har körts av processorn.'),
 '90d62ab92bc6fd706b9b18cc8dd3e3b9':('Snabbminne','Avser PlayStations scratchpad-minne, inte ett anteckningsblock.'),
 '91ad2136380b20fb41cc8541c39aec25':('Rensningsfärg','Grafikdebuggern redigerar färgen som används när VRAM rensas.'),
 '920af5eca7fab1d819e71693bff55d4d':('Logga läsningar och skrivningar##{}{}','Knapptext i debuggern; imperativ verbform och båda ImGui-ID-platshållarna bevaras.'),
 '9328462b8d4c3534dbe3dbee0130bcab':('Kärnkontroll: läser %08x från %08x\n','Bevarar källans kolon och adressplatshållare; naturlig svensk loggtext.'),
 '9387e536efe7dd7142ae3d5f68b08e13':('Visa assemblerkod','Menyn öppnar vyn med assemblerkod.'),
 '94332fa02b37cf01b6f557b88e2a436a':('Ingen spårning har samlats in. Aktivera inspelning och kör programmet.','Naturlig instruktion och tydlig återgivning av Capture som inspelningsfunktion.'),
 '946461420a8d4121bea4e0817e142a1f':('Mindre än','Brytpunktsjämförelse för värden som är mindre än villkorsvärdet.'),
 '94ae4982b6cd527330f5ab3497b142a5':('Ritförskjutning','GPU-loggens Draw Offset är en förskjutning av ritområdet.'),
 '94bad4f3fd0ad5945d907610a395acf5':('Det gick inte att läsa in sparat tillstånd\n','Naturlig feltext; källans radbrytning bevaras.'),
 '954f48da4e32cc8ab6618b8985c006c8':('Ingen handkontroll vald eller ansluten','Etablerad svensk term för gamepad; kort statusmeddelande.'),
 '95ef51451a13ab90db4a7b9f4a546c37':('Om antalet är större än 1 skapas en matris. För typen char anger antalet strängens längd.','Förklarar att char är en kodtyp och att antalet anger strängens längd.'),
 '981b31e6752429dc0debd73b8cab2ca0':('Hexadecimal','Minnesvisarens formatval får svensk term.'),
 '9913177b999cf347d6a09f3afc10989b':('Retur','Källkoden använder Return som typ av minnespatch, dvs. en retur från funktion.'),
 '995988cbacb3481ae1d07c2d4a3ba38b':('GPU-DMA hamnade i otillgängligt MSan-minne: %8.8lx\n','Tydlig svensk feltext; adressplatshållare och radbrytning bevaras.'),
 '9a30d76122b40cd1e13811c019492247':('Karta över 32-bitars läsningar','Debuggerns karta visar 32-bitars läsningar; följer tidigare granskad kartterminologi.'),
 '9a41bb7611d4f9f1ce1ec2157d5b5861':('SPU-RAM','Sammansatt hårdvaruförkortning skrivs med svenskt bindestreck.'),
 '9a8723f8d125f7ada6f3cc895962ab65':('Återspolningshistorikens djup (ögonblicksbilder)','Naturligare benämning på inställningen för återspolningsbuffertens antal tillstånd.'),
}
token=next(x.split('=',1)[1].strip() for x in (Path.home()/'.config/l10n/transifex.env').read_text().splitlines() if x.startswith('TRANSIFEX_TOKEN='))
s=requests.Session();s.headers.update({'Authorization':'Bearer '+token,'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json'})
base='https://rest.api.transifex.com/resource_translations/'
def get(r):
 q=s.get(base+r['translation_id'],timeout=60);q.raise_for_status();return q.json()['data']
def target(d):return (d['attributes'].get('strings') or {}).get('other','')
if len(rows)!=50 or len({r['translation_id'] for r in rows})!=50:raise SystemExit('Bad or duplicate candidate batch')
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
(D/'batch-016-reviewed.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
(D/'batch-016-readback.json').write_text(json.dumps({'project':'pcsx-redux','resource_id':rows[0]['translation_id'].split(':s:')[0],'language':'l:sv','reviewed_rows':50,'updated_rows':len(changed),'verified_rows':50,'rows':readback},ensure_ascii=False,indent=2)+'\n')
(D/'batch-016-targets.txt').write_text('\n'.join(r['target_new'] for r in rows)+'\n');(D/'batch-016-plain.txt').write_text('\n'.join(r['target_new'] for r in rows)+'\n')
root=Path(__file__).resolve().parents[4];oldpo=polib.pofile(str(root/'translations/PCSX-Redux/pcsx-redux-sv-reviewed-20261011.po'));quote=lambda x:json.dumps(x,ensure_ascii=False)
po='msgid ""\nmsgstr ""\n"Project-Id-Version: PCSX Redux\\n"\n"Language: sv\\n"\n"MIME-Version: 1.0\\n"\n"Content-Type: text/plain; charset=UTF-8\\n"\n"Content-Transfer-Encoding: 8bit\\n"\n\n'
for r in rows:
 e=next((x for x in oldpo if x.msgid==r['source']),None);r['occurrences']=e.occurrences if e else []
 po+=''.join(f'#: {f}:{line}\n' for f,line in r['occurrences'])+f"msgctxt {quote(r.get('context') or '')}\nmsgid {quote(r['source'])}\nmsgstr {quote(r['target_new'])}\n\n"
(D/'batch-016-reviewed.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n');(D/'batch-016-reviewed.sv.po').write_text(po)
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
summary={'project':'PCSX Redux','resource':'i18n/pcsx-redux.pot (main)','batch':16,'reviewed_this_batch':50,'updated_this_batch':len(changed),'verified_by_api':50,'reviewed_flag_set':False,'proofread_flag_set':False,'previous_total_reviewed':765,'total_reviewed':815,'source_total':1266,'remaining_unreviewed':451,'format_checks':'passed','qa_pending':True}
(D/'batch-016-summary.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2)+'\n')
print('REVIEWED=50 UPDATED='+str(len(changed))+' API_READBACK=50')
