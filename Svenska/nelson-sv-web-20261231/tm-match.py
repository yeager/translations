import glob,json,collections
from pathlib import Path
from lxml import etree
r=Path(__file__).parent
keys=set(json.loads((r/'source.json').read_text()));found=collections.defaultdict(set)
for f in glob.glob('/usr/share/swedish-tm/*.tmx'):
 for _,e in etree.iterparse(f,events=('end',),tag='tu',huge_tree=True):
  vals={}
  for t in e.findall('tuv'):
   seg=t.find('seg')
   if seg is not None:vals[t.get('{http://www.w3.org/XML/1998/namespace}lang','').lower()]=''.join(seg.itertext())
  en=[v for k,v in vals.items() if k=='en' or k.startswith('en-') or k.startswith('en_')]
  sv=[v for k,v in vals.items() if k=='sv' or k.startswith('sv-') or k.startswith('sv_')]
  for s in en:
   if s in keys:found[s].update(v for v in sv if v.strip())
  e.clear()
  while e.getprevious() is not None:del e.getparent()[0]
(r/'tm-matches.json').write_text(json.dumps({k:sorted(v) for k,v in found.items() if v},ensure_ascii=False,indent=2)+'\n')
print('Exact matches',sum(bool(v) for v in found.values()),'unique',sum(len(v)==1 for v in found.values()))
