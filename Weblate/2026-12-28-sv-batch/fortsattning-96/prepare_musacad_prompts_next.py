import xml.etree.ElementTree as E,copy,re
r=E.parse('musacad-live-now.ts').getroot()
d=dict(s.split('|',1) for s in open('musacad-prompt-phrases.tsv').read().splitlines())
out=E.Element('TS',{'version':'2.1','language':'sv','sourcelanguage':'en'})
count=0;skips=[]
for c in r.findall('context'):
 n=E.Element('context');E.SubElement(n,'name').text=c.findtext('name')
 for m in c.findall('message'):
  s=m.findtext('source') or '';tr=m.find('translation')
  if not s.startswith(('Specify ','Enter ')) or tr is None or tr.get('type')!='unfinished' or m.get('numerus')=='yes':continue
  base,*rest=re.split(r'(?= \[| <|: |: $|\.\.?$)',s,maxsplit=1)
  if base in d:
   t=d[base]+''.join(rest)
  else:
   x=re.fullmatch(r'Enter ([A-Z0-9?][A-Za-z0-9?, /]*?(?: or )[A-Z0-9?][A-Za-z0-9? /]*)\.',s)
   if not x:skips.append(s);continue
   opts=x[1]
   if re.fullmatch(r'[0-9, or]+',opts):t='Ange '+opts.replace(' or ',' eller ')+'.'
   else:t='Ange ett av alternativen: '+opts.replace(' or Enter to finish',' eller tryck på Enter för att avsluta').replace(' or ',' eller ')+'.'
  z=copy.deepcopy(m);q=z.find('translation');q.attrib.clear();q.text=t;n.append(z);count+=1
 if len(n)>1:out.append(n)
E.indent(out);open('musacad-prompts-next.ts','w').write('<?xml version="1.0" encoding="utf-8"?>\n<!DOCTYPE TS>\n'+E.tostring(out,encoding='unicode')+'\n')
print(count,'skips',len(skips))
for s in skips:print(repr(s))
