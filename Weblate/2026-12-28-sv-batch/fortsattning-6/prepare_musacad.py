import pathlib,xml.etree.ElementTree as ET,copy,re,collections,sys
D=pathlib.Path(__file__).parent
root=ET.parse(D/'musacad-live.ts').getroot()
vals={int(a):b.replace(chr(92)+'n','\n') for a,b in (x.split('|',1) for x in ((D/'musacad-manual.tsv').read_text()+(D/'musacad-reuse.tsv').read_text()).splitlines())}
if len(sys.argv)>1:vals={k:v for k,v in vals.items() if int(sys.argv[1])<=k<=int(sys.argv[2])}
out=ET.Element('TS',{'version':'2.1','language':'sv','sourcelanguage':'en'})
i=0
for ctx in root.findall('context'):
 c=ET.Element('context');ET.SubElement(c,'name').text=ctx.findtext('name')
 for m in ctx.findall('message'):
  j=i;i+=1
  if j not in vals:continue
  t=m.find('translation')
  assert t is not None and t.get('type')=='unfinished',(j,'already translated')
  assert m.get('numerus')!='yes',(j,'plural')
  n=copy.deepcopy(m);tr=n.find('translation');tr.attrib.clear()
  for ch in list(tr):tr.remove(ch)
  tr.text=vals[j]
  assert collections.Counter(re.findall(r'%\d+|%n|\{[^{}]+\}',m.findtext('source') or ''))==collections.Counter(re.findall(r'%\d+|%n|\{[^{}]+\}',vals[j])),j
  c.append(n)
 if len(c)>1:out.append(c)
assert len(out.findall('.//message'))==len(vals)
ET.indent(out)
(D/'musacad-reviewed.ts').write_text('<?xml version="1.0" encoding="utf-8"?>\n<!DOCTYPE TS>\n'+ET.tostring(out,encoding='unicode')+'\n')
print('reviewed',len(vals))
