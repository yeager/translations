from lxml import etree as E
from curated import LABELS
import pathlib,json,subprocess
D=pathlib.Path(__file__).parent
for p,c in [('musacad','musacad'),('curvemole','interface-qt')]:
 f=D/'live-sources'/p/c/'source.ts';root=E.parse(str(f));root.getroot().set('language','sv');root.getroot().set('sourcelanguage','en')
 for m in root.xpath('//message'):
  src=m.findtext('source')
  if src not in LABELS or m.get('numerus')=='yes':
   m.getparent().remove(m);continue
  tr=m.find('translation')
  if tr is None:tr=E.SubElement(m,'translation')
  tr.clear();tr.text=LABELS[src]
 for ctx in root.xpath('//context'):
  if not ctx.findall('message'):ctx.getparent().remove(ctx)
 out=D/'reviewed-qt'/p/(c+'.ts');out.parent.mkdir(parents=True,exist_ok=True)
 out.write_bytes(E.tostring(root,encoding='utf-8',xml_declaration=True,doctype='<!DOCTYPE TS>'))
 print(p,c,len(root.xpath('//message')))
