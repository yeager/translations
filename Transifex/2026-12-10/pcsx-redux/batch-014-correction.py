import json, html, time
from pathlib import Path
import requests, polib
import xml.etree.ElementTree as ET
D=Path(__file__).parent
p=D/'batch-014-reviewed.json'; rows=json.loads(p.read_text())
r=next(x for x in rows if x['source'].startswith('Captures an in-memory save state'))
old=r['target_new']; new='Sparar ett tillstånd i minnet var N:e bildruta\noch behåller de senaste M tillstånden. Tryck på Backstegstangenten eller\nEmulering → Återspola för att stegvis gå bakåt genom dem.\nVarje ögonblicksbild innehåller för närvarande hela tillståndet (cirka 18 MB), så\ndjup × 18 MB motsvarar ungefär minnesåtgången. Ställ in\nintervallet på 0 för att inaktivera funktionen.'
assert old.count('\n')==new.count('\n')
r['target_new']=new;r['note'] += ' ”Backspace” byttes till den svenska tangentbeteckningen ”Backstegstangenten”; menypilen och radbrytningarna behålls.'
token=next(x.split('=',1)[1].strip() for x in (Path.home()/'.config/l10n/transifex.env').read_text().splitlines() if x.startswith('TRANSIFEX_TOKEN='))
s=requests.Session();s.headers.update({'Authorization':'Bearer '+token,'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json'})
u='https://rest.api.transifex.com/resource_translations/'+r['translation_id']
q=s.get(u,timeout=60);q.raise_for_status();d=q.json()['data'];actual=(d['attributes'].get('strings') or {}).get('other','')
if actual!=old: raise SystemExit('Live row differs from expected previous reviewed target')
payload={'data':{'id':r['translation_id'],'type':'resource_translations','attributes':{'strings':{'other':new}}}}
q=s.patch(u,json=payload,timeout=60);q.raise_for_status();time.sleep(.4)
q=s.get(u,timeout=60);q.raise_for_status();d=q.json()['data'];actual=(d['attributes'].get('strings') or {}).get('other','')
if actual!=new: raise SystemExit('Correction readback mismatch')
r['translation_readback_verified']=True;r['correction_readback_verified']=True
p.write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
rbp=D/'batch-014-readback.json'; rb=json.loads(rbp.read_text())
x=next(x for x in rb['rows'] if x['translation_id']==r['translation_id']);x['target_after']=new;x['verified']=True;x['correction_readback_verified']=True
rbp.write_text(json.dumps(rb,ensure_ascii=False,indent=2)+'\n')
(D/'batch-014-targets.txt').write_text('\n'.join(x['target_new'] for x in rows)+'\n');(D/'batch-014-plain.txt').write_text('\n'.join(x['target_new'] for x in rows)+'\n')
po=polib.pofile(str(D/'batch-014-reviewed.sv.po'));e=next(e for e in po if e.msgid==r['source']);e.msgstr=new;po.save(str(D/'batch-014-reviewed.sv.po'))
# Full live snapshot and full PO reflect the API correction.
livep=D/'live-rows.json'; live=json.loads(livep.read_text());lr=next(x for x in live if x['translation_id']==r['translation_id']);lr['target']=new;livep.write_text(json.dumps(live,ensure_ascii=False,indent=2)+'\n')
full=polib.pofile(str(D/'pcsx-redux-sv-reviewed-20261210.po'));fe=next(e for e in full if e.msgctxt==r['translation_id']);fe.msgstr=new;full.save(str(D/'pcsx-redux-sv-reviewed-20261210.po'))
# TMX unit for the translation ID.
tm=Path('../../../../tools/swedish-tm/sv-transifex-pcsx-redux-reviewed-20261210.tmx');tree=ET.parse(tm);body=tree.getroot().find('body');tu=next(tu for tu in body if tu.findtext("prop[@type='x-transifex-id']")==r['translation_id']);tuv=tu.find("tuv[@xml:lang='sv']",{'xml':'http://www.w3.org/XML/1998/namespace'});tuv.find('seg').text=new;ET.indent(tree,space='  ');tree.write(tm,encoding='utf-8',xml_declaration=True)
print('CORRECTION_READBACK_OK')
