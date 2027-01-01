from pathlib import Path
import polib,json
r=Path(__file__).parent
fixes={
'categories':{
35:'Lättsamt spel',
109:'Ersättare för startskärmen och appar för skrivbordsmiljöer',
163:'Strömma direktsända FM- och AM-radiostationer samt internetradio',
195:'Taligenkänning, tal-till-text, röstinmatning och transkribering',
201:'Mät förlopp, förfluten tid och varvtider',
},
'anti-features':{
11:'Källkod saknas sedan',
12:'Den här appen främjar användning av icke-fria tillägg',
29:'Beroende av en viss nätverkstjänst',
}}
for component,fix in fixes.items():
 d=r/component;d.mkdir(exist_ok=True)
 p=polib.pofile(str(r/(component+'.po')))
 p.save(str(d/'original.po'))
 f=polib.POFile();f.metadata=dict(p.metadata)
 f.metadata.update({'PO-Revision-Date':'2027-01-01 00:00+0000','Last-Translator':'Swedish review'})
 changes=[]
 for i,v in fix.items():
  e=p[i];assert e.msgstr and e.msgstr!=v
  changes.append(dict(source=e.msgid,before=e.msgstr,after=v))
  e.msgstr=v;f.append(e)
 p.save(str(d/'submitted.po'));f.save(str(d/'focused.po'))
 (d/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
 (d/'text.txt').write_text('\n'.join(c['after'] for c in changes)+'\n')
