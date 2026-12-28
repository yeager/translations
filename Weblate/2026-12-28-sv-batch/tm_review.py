import pathlib,collections,json,re,polib
from lxml import etree as E
from curated import LABELS
D=pathlib.Path(__file__).parent
files=list((D/'live-sources').glob('*/*/source.po'))
targets={e.msgid for f in files for e in polib.pofile(str(f)) if not e.msgid_plural}
base=pathlib.Path('/home/yeager/Dokument/ChatGPT/Ubuntu/gonnect-sv-review/swedish-tm')
votes=collections.defaultdict(lambda:collections.defaultdict(set))
for name in ['nextcloud','gnome','kde','musescore','inkscape','blender','ubuntu','weblate','pcsx-redux']:
 f=base/('sv-'+name+'.tmx')
 if not f.exists():continue
 for _,el in E.iterparse(str(f),events=('end',),tag='tu'):
  seg={}
  for v in el.findall('tuv'):
   z=v.find('seg')
   if z is not None:seg[v.get('{http://www.w3.org/XML/1998/namespace}lang')]=''.join(z.itertext())
  a,b=seg.get('en'),seg.get('sv')
  if a in targets and b and a!=b:votes[a][b].add(name)
  el.clear()
  while el.getprevious() is not None:del el.getparent()[0]
selected={}
for a,choices in votes.items():
 if not (3<=len(a.split())<=14) or re.search(r'[{}%<>\[\]$]|https?://|\n|\b(?:true|false|null|undefined)\b',a,re.I):continue
 b,n=max(choices.items(),key=lambda z:len(z[1]))
 if len(n)>=2 and len(choices)==1 and not re.search(r'[{}%<>\[\]$]|https?://|\n',b) and re.search('[åäöÅÄÖ]',b):selected[a]=b
(D/'tm-consensus.json').write_text(json.dumps(selected,ensure_ascii=False,indent=2))
print('consensus',len(selected))
