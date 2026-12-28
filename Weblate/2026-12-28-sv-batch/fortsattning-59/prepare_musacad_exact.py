import xml.etree.ElementTree as E,collections
tree=E.parse('musacad-current.ts');m=tree.findall('.//message');d=collections.defaultdict(set)
for x in m:
 t=x.find('translation')
 if t is not None and t.get('type')!='unfinished' and ''.join(t.itertext()).strip() and x.get('numerus')!='yes':d[x.findtext('source')].add(''.join(t.itertext()))
rows=[]
for i,x in enumerate(m):
 t=x.find('translation');s=x.findtext('source')
 if t is not None and t.get('type')=='unfinished' and len(d[s])==1 and x.get('numerus')!='yes':
  rows.append((i,s,next(iter(d[s]))))
with open('musacad-exact.tsv','w') as f:
 for i,s,t in rows:f.write(f'{i}|{t}\n')
print('count',len(rows))
for i,s,t in rows:print(i,repr(s),'=>',t)
import copy
vals={i:t for i,s,t in rows};out=E.Element('TS',{'version':'2.1','language':'sv','sourcelanguage':'en'});i=0
for c in tree.getroot().findall('context'):
 z=E.Element('context');E.SubElement(z,'name').text=c.findtext('name')
 for x in c.findall('message'):
  if i in vals:
   y=copy.deepcopy(x);t=y.find('translation');t.attrib.clear();t.text=vals[i];z.append(y)
  i+=1
 if len(z)>1:out.append(z)
E.indent(out);open('musacad-exact.ts','w').write('<?xml version="1.0" encoding="utf-8"?>\n<!DOCTYPE TS>\n'+E.tostring(out,encoding='unicode')+'\n')
