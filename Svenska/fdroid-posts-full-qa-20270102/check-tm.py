import glob,json,csv,polib
from lxml import etree
from pathlib import Path
r=Path(__file__).parent
p=polib.pofile(str(r/'../fdroid-weblate-po-upload-20270101/website-posts.sv.po')); targets={e.msgid for e in p}; hits=[]
for f in glob.glob('/usr/share/swedish-tm/*.tmx'):
 for _,e in etree.iterparse(f,events=('end',),tag='tu',huge_tree=True):
  vals={t.get('{http://www.w3.org/XML/1998/namespace}lang','').lower():''.join(t.find('seg').itertext()) for t in e.findall('tuv') if t.find('seg') is not None}
  if any(v in targets for k,v in vals.items() if k.startswith('en')):hits.append([f,vals])
  e.clear()
  while e.getprevious() is not None:del e.getparent()[0]
(r/'tm.json').write_text(json.dumps(hits,ensure_ascii=False,indent=2))
