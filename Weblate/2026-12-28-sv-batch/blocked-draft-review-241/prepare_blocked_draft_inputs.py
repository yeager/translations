import pathlib,json,polib,yaml,xml.etree.ElementTree as E
D=pathlib.Path('.')
def flat(j,k=()):
 if isinstance(j,dict):
  for a,b in j.items():yield from flat(b,k+(a,))
 elif isinstance(j,str):yield k,j
def save(project,comp,rows):
 d=D/'blocked-draft-input'/project/comp;d.mkdir(parents=True,exist_ok=True)
 p=polib.POFile();p.metadata={'Language':'en','Content-Type':'text/plain; charset=UTF-8'}
 manifest=[]
 for i,(key,source) in enumerate(rows):
  manifest.append({'index':i,'path':key,'source':source})
  p.append(polib.POEntry(msgctxt=str(i),msgid=source,msgstr=source))
 p.save(str(d/'source.po'));(d/'manifest.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2))
 print(project,len(p),flush=True)
base=D/'blocked-sources'
j=json.loads((base/'meadowboard/web/source.export').read_text());save('meadowboard','web',list(flat(j)))
j=json.loads((base/'rotorflight/rotorflight-configurator/source.export').read_text())
save('rotorflight','rotorflight-configurator',[((k,'message'),v['message']) for k,v in j.items() if isinstance(v,dict) and isinstance(v.get('message'),str)])
j=yaml.safe_load((base/'helixscreen/helixscreen/source.export').read_text())
save('helixscreen','helixscreen',[( (k,),v) for k,v in j['translations'].items() if isinstance(v,str)])
root=E.parse(base/'yumaplayer/yumaplayer/source.export').getroot();rows=[]
for el in root:
 name=el.get('name')
 if not name:continue
 if el.tag=='string' and not len(el) and el.text is not None:rows.append(((name,),el.text))
 elif el.tag=='plurals':
  for child in el:
   if not len(child) and child.text is not None:rows.append(((name,child.get('quantity')),child.text))
save('yumaplayer','yumaplayer',rows)
