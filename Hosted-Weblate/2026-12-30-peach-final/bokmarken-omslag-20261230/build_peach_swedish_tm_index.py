"""Index installed Swedish TMX translations relevant to Peach English source strings."""
import json, unicodedata, xml.etree.ElementTree as ET
from pathlib import Path
from collections import defaultdict, Counter

def norm(s):
    return " ".join(unicodedata.normalize("NFKC",s).casefold().split())

def strings(x):
    if isinstance(x,str): yield x
    elif isinstance(x,dict):
        for v in x.values(): yield from strings(v)
    elif isinstance(x,list):
        for v in x: yield from strings(v)

source=Path('/tmp/peach-source')
wanted=set()
for folder in [source/'resources/locales/en',source/'scripts/locales/en']:
    for file in folder.glob('*.json'):
        wanted.update(norm(s) for s in strings(json.loads(file.read_text())))
hits=Counter()
files=sorted(Path('/usr/share/swedish-tm').rglob('*.tmx'))
lang='{http://www.w3.org/XML/1998/namespace}lang'
for file in files:
    body=None
    for event,node in ET.iterparse(file,events=('start','end')):
        if event=='start' and node.tag=='body': body=node
        if event!='end' or node.tag!='tu': continue
        values=defaultdict(list)
        for variant in node.findall('tuv'):
            seg=variant.find('seg')
            if seg is not None:
                values[variant.get(lang,'').lower().split('-')[0]].append(''.join(seg.itertext()))
        for en in values['en']:
            key=norm(en)
            if key in wanted:
                for sv in values['sv']:
                    hits[(key,sv,str(file.relative_to('/usr/share/swedish-tm')))]+=1
        node.clear()
        if body is not None: body.clear()
result=defaultdict(list)
for (key,sv,file),count in sorted(hits.items()):
    result[key].append(dict(target=sv,memory=file,count=count))
out=Path('weblate-sv-batch-20261228/peach-swedish-tm-index.json')
out.write_text(json.dumps(dict(files=len(files),source_strings=len(wanted),matches=result),ensure_ascii=False))
print('TMX files',len(files),'source strings',len(wanted),'matched sources',len(result),'variants',len(hits),flush=True)
