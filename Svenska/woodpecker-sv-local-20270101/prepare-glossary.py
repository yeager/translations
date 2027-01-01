from pathlib import Path
import json,xml.etree.ElementTree as ET,polib
r=Path(__file__).parent
a=json.loads((r/'glossary-units.json').read_text())
d={int(x.split('|',1)[0]):x.split('|',1)[1] for x in (r/'glossary-lines.txt').read_text().splitlines()}
assert set(d)==set(range(len(a)))
root=ET.Element('martif',{'type':'TBX','{http://www.w3.org/XML/1998/namespace}lang':'en'})
h=ET.SubElement(root,'martifHeader');fd=ET.SubElement(h,'fileDesc');sd=ET.SubElement(fd,'sourceDesc');ET.SubElement(sd,'p').text='Woodpecker Swedish terminology'
body=ET.SubElement(ET.SubElement(root,'text'),'body')
po=polib.POFile();po.metadata={'Project-Id-Version':'Woodpecker glossary','Language':'sv','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit','MIME-Version':'1.0','Plural-Forms':'nplurals=2; plural=(n != 1);'}
for i,x in enumerate(a):
 source=x['source'][0];target=d[i];e=ET.SubElement(body,'termEntry',{'id':f'term-{i}'})
 for lang,term in [('en',source),('sv',target)]:
  ls=ET.SubElement(e,'langSet',{'{http://www.w3.org/XML/1998/namespace}lang':lang})
  ET.SubElement(ET.SubElement(ls,'tig'),'term').text=term
 po.append(polib.POEntry(msgctxt=f'term-{i}',msgid=source,msgstr=target))
ET.indent(root)
ET.ElementTree(root).write(r/'glossary-sv.tbx',encoding='utf-8',xml_declaration=True)
po.save(str(r/'glossary.po'))
print('Glossary terms',len(a))
