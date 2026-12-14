import json,pathlib,xml.etree.ElementTree as ET
p=pathlib.Path(__file__).parent
rows=[r for batch in range(1,10) for r in json.load(open(p/f'passman-reviewed-batch-{batch:03}.json'))['rows']]
rootpath=pathlib.Path('/home/yeager/.codex/worktrees/nextcloud/swedish-tm/sv-transifex-nextcloud.tmx')
tree=ET.parse(rootpath);root=tree.getroot();body=root.find('body');ids={tu.get('tuid') for tu in body.findall('tu')}
entries=[]
for row in rows:
 for form,source in row['source'].items():
  tuid=row['translation_id']+':'+form;target=row['target'][form]
  entries.append((tuid,source,target))
  if tuid not in ids:
   tu=ET.SubElement(body,'tu',tuid=tuid)
   for k,v in [('x-project','Nextcloud'),('x-resource','passman'),('x-review-date','2026-12-14'),('x-reviewed','true')]:ET.SubElement(tu,'prop',type=k).text=v
   for lang,text in [('en',source),('sv',target)]:
    tuv=ET.SubElement(tu,'tuv',{'{http://www.w3.org/XML/1998/namespace}lang':lang});ET.SubElement(tuv,'seg').text=text
  else:
   tu=next(tu for tu in body.findall('tu') if tu.get('tuid')==tuid)
   tuv=next(x for x in tu.findall('tuv') if x.get('{http://www.w3.org/XML/1998/namespace}lang')=='sv');tuv.find('seg').text=target
retro=json.load(open(p/'passman-retroactive-fix-001.json'))
rtuid=retro['translation_id']+':other';tu=next(tu for tu in body.findall('tu') if tu.get('tuid')==rtuid);sv=next(t for t in tu.findall('tuv') if t.get('{http://www.w3.org/XML/1998/namespace}lang')=='sv');sv.find('seg').text=retro['new']['other']
ET.indent(root,space='  ');tree.write(rootpath,encoding='utf-8',xml_declaration=True)
# Resource-scoped export is useful for independent revalidation.
tmx=ET.Element('tmx',version='1.4');ET.SubElement(tmx,'header',creationtool='yeager-l10n-review',creationtoolversion='1',segtype='sentence',o_tmf='PlainText',adminlang='en',srclang='en',datatype='PlainText');b=ET.SubElement(tmx,'body')
for tuid,source,target in entries:
 if tuid==rtuid: target=retro['new']['other']
 tu=ET.SubElement(b,'tu',tuid=tuid)
 for k,v in [('x-project','Nextcloud'),('x-resource','passman'),('x-review-date','2026-12-14'),('x-reviewed','true')]:ET.SubElement(tu,'prop',type=k).text=v
 for lang,text in [('en',source),('sv',target)]:
  tuv=ET.SubElement(tu,'tuv',{'{http://www.w3.org/XML/1998/namespace}lang':lang});ET.SubElement(tuv,'seg').text=text
ET.indent(tmx,space='  ');ET.ElementTree(tmx).write(p/'passman-reviewed-through-batch-009.tmx',encoding='utf-8',xml_declaration=True)
allids=[tu.get('tuid') for tu in body.findall('tu')];assert len(allids)==len(set(allids));print('added/updated',len(entries),'Passman forms; canonical TU total',len(allids))
