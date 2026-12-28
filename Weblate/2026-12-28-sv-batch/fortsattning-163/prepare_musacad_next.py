import xml.etree.ElementTree as E,copy,json,sys
tag=sys.argv[1]
src=json.load(open('musacad-unique-index.json'))
d={src[int(i)]:t.replace(chr(92)+'n','\n') for i,t in (s.split('|',1) for s in open('musacad-next-'+tag+'.tsv').read().splitlines())}
r=E.parse('musacad-live-now.ts').getroot()
out=E.Element('TS',{'version':'2.1','language':'sv','sourcelanguage':'en'});n=0
for c in r.findall('context'):
 z=E.Element('context');E.SubElement(z,'name').text=c.findtext('name')
 for m in c.findall('message'):
  t=m.find('translation');s=m.findtext('source')
  if t is None or t.get('type')!='unfinished' or s not in d or m.get('numerus')=='yes':continue
  y=copy.deepcopy(m);q=y.find('translation');q.attrib.clear();q.text=d[s];z.append(y);n+=1
 if len(z)>1:out.append(z)
E.indent(out);open('musacad-next-'+tag+'.ts','w').write('<?xml version="1.0" encoding="utf-8"?>\n<!DOCTYPE TS>\n'+E.tostring(out,encoding='unicode')+'\n')
print(n)
