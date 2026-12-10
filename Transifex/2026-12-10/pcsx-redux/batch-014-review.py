import json, re, time, html, os
from pathlib import Path
import requests
import xml.etree.ElementTree as ET

D = Path(__file__).parent
rows = json.loads((D / 'batch-014-candidates.json').read_text())
fixes = {
 '73d751a6c3cd9e31db6998433c528f77': ('Storlek på huvudteckensnittet', 'Kort inställningsetikett; naturligare svensk ordföljd än den sammansatta formen.'),
 '752084497489f0adb910528af07c6d1f': ('Mappningsfunktionen är enkel i grunden men behöver förklaras. Mer information finns i dokumentationen under Felsökning > Övriga funktioner.', 'Bevarar hänvisningen till avsnittet Övriga funktioner i Felsökning och gör meningen idiomatisk.'),
 '757d65247b09240fbf59ab7431e2ebeb': ('BIOS inläst: %s\n', 'Statusmeddelande med naturlig svensk ordföljd; formatplatshållare och radbrytning bevaras.'),
 '75d51d4cdf58ad5cc7ce633b0e8ce10c': ('Tangentbordets Escape-tangent', 'Källkodsreferensen ligger bland tangentbordsbindningar; följer svensk form i närliggande tangentnamn.'),
 '767bb195419c8c804f61469dc47ddd0f': ('Utlös en gång', 'Gör den avsedda engångsfunktionen begriplig på svenska i stället för det ofullständiga adjektivet ”engångs”.'),
 '77942246430ecf9cdf03d2c5feaadf71': ('Färgväljare för skrivmarkering', 'VRAM-visarens färgväljare för markering av skrivningar.'),
 '783139380a4c30899f01b3c099b9b54f': ('Typ av handkontroll', 'Källkodsreferensen är PS1-portens handkontrollinställning.'),
 '78c6407f1edff3e477f24288f31d08c3': ('Bevakning', 'Debuggerns Watch-flik visar bevakade värden; ”Titta” beskriver inte funktionen.'),
 '78da2eb191b140a56a06f2f5697a8dbd': ('Filen är inte en CPU-spårningsfil.', 'Svensk hel mening med bevarad teknisk betydelse.'),
 '7901740db8c43a8c45c542893ec197b1': ('Ett fel uppstod när uppdateringen skulle hämtas\neller tillämpas.', 'Korrekt svensk formulering; källans radbrytning och hämtning/tillämpning bevaras.'),
 '7987dd4ca5c11cbaa1bc4c2bd78a8b82': ('Gräns (MiB, 0 = obegränsat)', '0 betyder ingen övre gräns; ”obegränsat” uttrycker det tydligare än ”ingen”.'),
 '7ab5b62ac85dbe1ccd0cb05b93aa80aa': ('Välj färg för skrivmarkering', 'Samma etablerade VRAM-term som i etiketten för färgväljaren.'),
 '7c60ee3b6a267247602cc96b51f59ff7': ('Det här aktiverar stöd för olika brytpunkter\nunder körning av MIPS-kod. Funktionen kan göra\nemuleringen märkbart långsammare.', 'Jämn svensk hjälptext, samma antal rader och bevarad varning.'),
 '7d5e8281cb0e13ae935c82a828d918b3': ('Storlek på teckensnitt med fast bredd', '”Mono” avser monospace-typsnitt; fast bredd är en tydlig svensk beskrivning.'),
 '7d7f9f5d1ae18811fd3acb31fe932fb6': ('Karta över exekvering', 'Naturligare benämning på debuggerns karta över kodexekvering.'),
 '7eda24bd9c9956ef902d0f973a5a0233': ('Kort 2 PocketStation', 'Produktnamnet skrivs PocketStation enligt befintlig terminologi i katalogen.'),
 '7fa25650e8f5a564b4c4a199e41c4b72': ('Rita i visningsområdet (E1h.10): %s', 'Naturlig instruktion; formatplatshållaren bevaras.'),
 '82602ac8fbb0d9bd1ad61b19c8acd7a8': ('Kör', 'Korrekt kort knapptext för Run.'),
}
# Always fetch the token from the mode-600 user configuration; never print or persist it.
envfile = Path.home()/'.config/l10n/transifex.env'
token = next(x.split('=',1)[1].strip() for x in envfile.read_text().splitlines() if x.startswith('TRANSIFEX_TOKEN='))
s = requests.Session(); s.headers.update({'Authorization':'Bearer '+token,'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json'})
base='https://rest.api.transifex.com/resource_translations/'

def get(r):
 q=s.get(base+r['translation_id'],timeout=60); q.raise_for_status(); return q.json()['data']
def target_of(d): return (d['attributes'].get('strings') or {}).get('other','')
# Guard against stale candidate snapshots before writing any live data.
for r in rows:
 d=get(r)
 if target_of(d) != r['target']:
  raise SystemExit('Live target changed since inventory: '+r['translation_id'])
if len({r['translation_id'] for r in rows}) != 50: raise SystemExit('Duplicate translation ID')
for r in rows:
 r['target_new'],r['note']=fixes.get(r['translation_id'].split(':s:')[-1].split(':l:')[0], (r['target'],'Granskad rad för rad mot källtext, källkodskontext och svensk formulering; befintlig översättning fungerar.'))
# Format signatures and protected technical names must remain intact.
def signature(text):
 return sorted(re.findall(r'%(?:\d+\$)?[-+#0 ]*(?:\d+|\*)?(?:\.(?:\d+|\*))?[hlLzjt]*[diuoxXfFeEgGaAcspn]|%\{[^}]+\}|\{[^{}]*\}|##\{[^}]*\}',text))
for r in rows:
 if signature(r['source']) != signature(r['target_new']): raise SystemExit('Placeholder/token mismatch: '+r['source'])
 if r['source'].count('\n') != r['target_new'].count('\n'): raise SystemExit('Newline mismatch: '+r['source'])
# Update only strings that need corrections.
changed=[r for r in rows if r['target_new'] != r['target']]
for r in changed:
 payload={'data':{'id':r['translation_id'],'type':'resource_translations','attributes':{'strings':{'other':r['target_new']}}}}
 q=s.patch(base+r['translation_id'],json=payload,timeout=60); q.raise_for_status(); time.sleep(.2)
# Verify every reviewed row against Transifex individually.
readback=[]
for r in rows:
 d=get(r); actual=target_of(d)
 if actual != r['target_new']: raise SystemExit('Readback mismatch: '+r['translation_id'])
 readback.append({'translation_id':r['translation_id'],'string_id':r['string_id'],'source':r['source'],'target_before':r['target'],'target_after':actual,'verified':True,'reviewed_flag':d['attributes'].get('reviewed',False),'proofread_flag':d['attributes'].get('proofread',False)})
reviewed=[]
for r in rows:
 reviewed.append({**r,'translation_readback_verified':True,'review_decision':'changed' if r['target_new']!=r['target'] else 'kept','reviewed_flag_set':False,'proofread_flag_set':False})
(D/'batch-014-reviewed.json').write_text(json.dumps(reviewed,ensure_ascii=False,indent=2)+'\n')
(D/'batch-014-readback.json').write_text(json.dumps({'project':'pcsx-redux','resource_id':rows[0]['translation_id'].split(':s:')[0],'language':'l:sv','reviewed_rows':50,'updated_rows':len(changed),'verified_rows':len(readback),'rows':readback},ensure_ascii=False,indent=2)+'\n')
(D/'batch-014-targets.txt').write_text('\n'.join(r['target_new'] for r in rows)+'\n')
(D/'batch-014-plain.txt').write_text('\n'.join(r['target_new'] for r in rows)+'\n')
# PO artifact.
def q(s): return json.dumps(s,ensure_ascii=False)
po='msgid ""\nmsgstr ""\n"Project-Id-Version: PCSX Redux\\n"\n"Language: sv\\n"\n"MIME-Version: 1.0\\n"\n"Content-Type: text/plain; charset=UTF-8\\n"\n"Content-Transfer-Encoding: 8bit\\n"\n\n'
for r in rows: po+=f"msgctxt {q(r.get('context') or '')}\nmsgid {q(r['source'])}\nmsgstr {q(r['target_new'])}\n\n"
(D/'batch-014-reviewed.sv.po').write_text(po)
# Update the canonical project TMX; translation IDs ensure no duplicates.
tm=Path('tools/swedish-tm/sv-transifex-pcsx-redux-reviewed-20261210.tmx')
tree=ET.parse(tm); root=tree.getroot(); body=root.find('body')
existing={el.findtext("prop[@type='x-transifex-id']") for el in body}
for r in rows:
 tu=next((x for x in body if x.findtext("prop[@type='x-transifex-id']")==r['translation_id']),None)
 if tu is None:
  tu=ET.SubElement(body,'tu'); ET.SubElement(tu,'prop',type='x-project').text='pcsx-redux'; ET.SubElement(tu,'prop',type='x-resource').text='i18n/pcsx-redux.pot (main)'; ET.SubElement(tu,'prop',type='x-transifex-id').text=r['translation_id']; ET.SubElement(tu,'prop',type='x-reviewed-by').text='svlang-assisted-human-line-review'
  tuv=ET.SubElement(tu,'tuv',{'{http://www.w3.org/XML/1998/namespace}lang':'en'}); ET.SubElement(tuv,'seg').text=r['source']
  tuv=ET.SubElement(tu,'tuv',{'{http://www.w3.org/XML/1998/namespace}lang':'sv'}); ET.SubElement(tuv,'seg').text=r['target_new']
 else:
  sw=tu.find("tuv[@xml:lang='sv']",{'xml':'http://www.w3.org/XML/1998/namespace'}); sw.find('seg').text=r['target_new']
ET.indent(tree,space='  '); tree.write(tm,encoding='utf-8',xml_declaration=True)
summary={'project':'PCSX Redux','resource':'i18n/pcsx-redux.pot (main)','batch':14,'reviewed_this_batch':50,'updated_this_batch':len(changed),'verified_by_api':len(readback),'reviewed_flag_set':False,'proofread_flag_set':False,'previous_total_reviewed':665,'total_reviewed':715,'source_total':1266,'remaining_unreviewed':551,'updated_translation_ids':[r['translation_id'] for r in changed],'format_checks':'passed','qa_pending':True}
(D/'batch-014-summary.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2)+'\n')
print('REVIEWED=50 UPDATED='+str(len(changed))+' API_READBACK=50')
