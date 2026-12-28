import xml.etree.ElementTree as E,copy,re,collections
r=E.parse('musacad-live-current.ts').getroot()
vals=dict((int(i),t) for i,t in (s.split('|',1) for s in open('musacad-requires.tsv').read().splitlines()))
out=E.Element('TS',{'version':'2.1','language':'sv','sourcelanguage':'en'});i=0
for c in r.findall('context'):
 n=E.Element('context');E.SubElement(n,'name').text=c.findtext('name')
 for m in c.findall('message'):
  if i in vals:
   s=m.findtext('source');assert s.startswith('Requires ') and m.find('translation').get('type')=='unfinished',i
   t=vals[i];assert collections.Counter(re.findall(r'%\d+|%n',s))==collections.Counter(re.findall(r'%\d+|%n',t)),i
   z=copy.deepcopy(m);q=z.find('translation');q.attrib.clear();q.text=t;n.append(z)
  i+=1
 if len(n)>1:out.append(n)
E.indent(out);open('musacad-requires.ts','w').write('<?xml version="1.0" encoding="utf-8"?>\n<!DOCTYPE TS>\n'+E.tostring(out,encoding='unicode')+'\n')
