import pathlib,polib,collections,xml.etree.ElementTree as ET,re
D=pathlib.Path(__file__).parent
d=collections.defaultdict(set)
for f in (D/'manual-reviewed').glob('*/*.po'):
 for e in polib.pofile(str(f)):
  if e.msgstr:d[e.msgid].add(e.msgstr)
overrides={'Confidence':'Konfidens','Done':'Klart','Profile likelihood':'Profillikelihood','XRF / gamma / counting spectra':'XRF / gamma / räknespektra'}
root=ET.parse(D/'live-sources/curvemole/interface-qt/source.ts').getroot()
root.set('language','sv');root.set('sourcelanguage','en')
n=0
for ctx in list(root.findall('context')):
 for m in list(ctx.findall('message')):
  s=m.findtext('source'); t=overrides.get(s)
  if not t and len(d.get(s,()))==1:t=next(iter(d[s]))
  if not t or m.get('numerus')=='yes':ctx.remove(m);continue
  assert collections.Counter(re.findall(r'\{[^{}]+\}|%\d+|%n',s))==collections.Counter(re.findall(r'\{[^{}]+\}|%\d+|%n',t)),s
  tr=m.find('translation')
  if tr is None:tr=ET.SubElement(m,'translation')
  tr.attrib.clear();tr.text=t;n+=1
 if not ctx.findall('message'):root.remove(ctx)
ET.indent(root)
out=D/'reviewed-qt-reuse.ts'
out.write_text('<?xml version="1.0" encoding="utf-8"?>\n<!DOCTYPE TS>\n'+ET.tostring(root,encoding='unicode')+'\n')
print(n)
