from pathlib import Path
import xml.etree.ElementTree as ET
import yaml,collections,re,json,csv
p=Path(__file__).resolve().parents[1]
root=yaml.safe_load((p/'upstream/config/locales/en.yml').read_text())['en']
def flat(x,k=()):
 if isinstance(x,dict):
  for a,b in x.items():yield from flat(b,k+(a,))
 elif isinstance(x,list):
  for i,b in enumerate(x):yield from flat(b,k+(i,))
 elif isinstance(x,str):yield k,x
entries=dict(flat(root)); wanted=set(entries.values())
matches=collections.defaultdict(collections.Counter)
orig=collections.defaultdict(set)
xml_lang='{http://www.w3.org/XML/1998/namespace}lang'
pat=re.compile(r'%\{[^}]+\}|\{\{[^}]+\}\}|\$\{[^}]+\}|\{[\w.:-]+\}|%[-\d.]*[a-zA-Z%]')
for name in ['ubuntu','gnome','kde','weblate','fedora','transifex-reviewed']:
 file=Path('/usr/share/swedish-tm')/('sv-'+name+'.tmx')
 for _,el in ET.iterparse(file,events=('end',)):
  if el.tag!='tu':continue
  seg={}
  for tuv in el.findall('tuv'):
   lang=(tuv.get(xml_lang) or tuv.get('lang') or '').lower()
   s=tuv.find('seg')
   if s is not None and not len(s) and s.text:seg[lang]=s.text
  en=next((v for k,v in seg.items() if k in ('en','en-us','en-gb')),None)
  sv=next((v for k,v in seg.items() if k in ('sv','sv-se')),None)
  if en in wanted and sv and collections.Counter(pat.findall(en))==collections.Counter(pat.findall(sv)):
   matches[en][sv]+=1;orig[(en,sv)].add(name)
  el.clear()
print('entries',len(entries),'exact matches',sum(v in matches for v in entries.values()))
out=p/'qa/main-tm-candidates.tsv'
with out.open('w',newline='') as h:
 w=csv.writer(h,delimiter='\t');w.writerow(['key','English','candidate Swedish','TM sources','alternatives'])
 for k,v in entries.items():
  if v in matches:
   sv=matches[v].most_common(1)[0][0]
   w.writerow(['.'.join(map(str,k)),v,sv,','.join(sorted(orig[v,sv])),len(matches[v])])
