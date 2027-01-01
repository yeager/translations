from pathlib import Path
import json,html,polib,xml.etree.ElementTree as ET
p=Path(__file__).parent
rows=json.loads((p.parent/'swedish-weblate-inventory-20270101/suggestions.json').read_text())
fixes={
4:'Grundläggande autentisering',
5:'F-Nightly Basic',
7:'Uppdaterad %1$s',
33:'Tillåter att appen visar ett användargränssnitt för pågående samtal.',
38:'Tillåter att appen visar och styr pågående samtal på enheten. Detta omfattar bland annat samtalsnummer och samtalens status.',
47:'Den här appen kan ta emot återanrop när en kameraenhet öppnas (och av vilken app) eller stängs.',
50:'Tillåter att en tillhörande app startar förgrundstjänster när appen är i bakgrunden.',
53:'Åtkomst till senast kända cell-ID.',
55:'Blockera värdar via DNS, lokalt VPN och en blocklista',
}
po=polib.POFile();po.metadata={'Language':'sv','Content-Type':'text/plain; charset=UTF-8'}
changes=[]
for component in sorted({rows[i]['component'] for i in fixes}):
 raw=(p/(component+'.original')).read_text()
 for i,new in fixes.items():
  u=rows[i]
  if u['component']!=component:continue
  old=u['target'][0]
  assert raw.count(old)==1,(i,raw.count(old))
  raw=raw.replace(old,new,1)
  po.append(polib.POEntry(msgctxt=str(u['id']),msgid=u['source'][0],msgstr=new))
  changes.append({'component':component,'id':u['id'],'source':u['source'][0],'old':old,'new':new})
 if component in ('f-droid','fdroiddata'):ET.fromstring(raw)
 if component=='website':json.loads(raw)
 if component=='fdroidserver':polib.pofile(raw)
 (p/(component+'.submitted')).write_text(raw)
po.save(str(p/'review.po'))
(p/'text.txt').write_text('\n'.join(c['new'] for c in changes)+'\n')
(p/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
print('Prepared',len(changes),'changes')
