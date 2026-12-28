import pathlib,xml.etree.ElementTree as ET,re,collections,json
D=pathlib.Path(__file__).parent
root=ET.parse(D/'live-sources/curvemole/interface-qt/source.ts').getroot()
vals={int(x.split('|',1)[0]):x.split('|',1)[1].replace(chr(92)+'n',chr(10)) for f in sorted(D.glob('qt-manual-*.tsv')) for x in f.read_text().splitlines()}
root.set('language','sv');root.set('sourcelanguage','en')
i=0;n=0
for ctx in list(root.findall('context')):
 for m in list(ctx.findall('message')):
  j=i;i+=1
  if j not in vals:ctx.remove(m);continue
  t=vals[j];s=m.findtext('source') or ''
  pat=r'\{[^{}]+\}|%\d+|%n'
  assert collections.Counter(re.findall(pat,s))==collections.Counter(re.findall(pat,t)),j
  
  tr=m.find('translation')
  if tr is None:tr=ET.SubElement(m,'translation')
  tr.attrib.clear()
  for child in list(tr):tr.remove(child)
  if m.get('numerus')=='yes':
   forms=json.loads((D/'qt-plurals.json').read_text())[str(j)]
   for f in forms:
    assert collections.Counter(re.findall(pat,s))==collections.Counter(re.findall(pat,f)),j
    ET.SubElement(tr,'numerusform').text=f
  else:tr.text=t
  n+=1
 if not ctx.findall('message'):root.remove(ctx)
ET.indent(root)
(D/'qt-manual.ts').write_text('<?xml version="1.0" encoding="utf-8"?>\n<!DOCTYPE TS>\n'+ET.tostring(root,encoding='unicode')+'\n')
print(n)
