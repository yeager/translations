import json,pathlib,collections,re,xml.etree.ElementTree as ET
from icu_structure import structure
P=pathlib.Path
tree=ET.parse('yumaplayer-sv-435.xml')
e=next(x for x in tree.getroot() if x.get('name')=='n_selected')
before=ET.tostring(e,encoding='unicode')
for q in list(e):e.remove(q)
ET.SubElement(e,'item',{'quantity':'one'}).text='%d vald'
ET.SubElement(e,'item',{'quantity':'other'}).text='%d valda'
ET.indent(tree,space='    ');tree.write('yumaplayer-sv-454.xml',encoding='utf-8',xml_declaration=True)
f=P('aligned-candidates-453/yumaplayer--yumaplayer.jsonl')
rows=[json.loads(l) for l in f.read_text().splitlines()]
x=next(x for x in rows if x['context']=='n_selected')
x['candidate']={'one':'%d vald','other':'%d valda'};x['status']='needs_review'
f.write_text(''.join(json.dumps(x,ensure_ascii=False)+'\n' for x in rows))
report=json.loads(P('aligned-candidates-453/report.json').read_text())
report['yumaplayer/yumaplayer'].update(candidate_rows=len(rows),missing=[])
P('aligned-candidates-453/report.json').write_text(json.dumps(report,ensure_ascii=False,indent=2))
rx=re.compile(r'\{\{[^{}]+\}\}|\$\{[^{}]+\}|\{[^{}]*\}|%(?:\([^)]+\))?(?:\d+\$)?[-+#0]*(?:\d+|\*)?(?:\.(?:\d+|\*))?(?:hh|ll|[hljztL])?[diuoxXfFeEgGaAcspn%]|%\d+|</?\w+[^>]*>')
issues=[];totals={}
for f in sorted(P('aligned-candidates-453').glob('*.jsonl')):
 count=0
 for line in f.open():
  x=json.loads(line);c=x['candidate'];src=x['source']
  if not c:continue
  if isinstance(c,str) and any(z in src[0] for z in [', plural,',', select,',', selectordinal,']):
   try:
    if structure(src[0])==structure(c):continue
   except ValueError:pass
  if isinstance(c,dict): pairs=[(src[0] if k in ('0','one') and src[0] else src[-1],v) for k,v in c.items()]
  else:pairs=[(src[0] or src[-1],c)]
  for a,b in pairs:
   if not isinstance(b,str):continue
   if collections.Counter(rx.findall(a))!=collections.Counter(rx.findall(b)):
    issues.append({'project':f.stem,'context':x['context'],'source':a,'candidate':b});count+=1
 totals[f.stem]=count
P('candidate-format-risks-454.json').write_text(json.dumps(issues,ensure_ascii=False,indent=2))
print('format flags',len(issues),totals)
P('yuma-plural-fix-454.json').write_text(json.dumps({'context':'n_selected','before':before,'after':ET.tostring(e,encoding='unicode'),'reason':'Svenska behöver skilda former för en och flera valda poster.'},ensure_ascii=False,indent=2))
