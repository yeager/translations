import json, polib, xml.etree.ElementTree as ET
from pathlib import Path
D=Path(__file__).parent
rows=json.loads((D/'reviewed-core-candidates.json').read_text())
read=json.loads((D/'stellarium-core-review-batch-20261212-api-readback.json').read_text())
byid={x['translation_id']:x for x in read}
po=polib.POFile();po.metadata={'Project-Id-Version':'Stellarium','Language':'sv','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit','Plural-Forms':'nplurals=2; plural=(n != 1);'}
for x in rows:
 a=byid[x['translation_id']]
 entry=polib.POEntry(msgid=x['source_forms'].get('other',''),msgstr=a['target_forms'].get('other',''),comment=x.get('context',''),occurrences=[(z.strip(), '') for z in x.get('occurrences','').splitlines() if z.strip()])
 entry.msgctxt=x['translation_id']
 po.append(entry)
po.save(str(D/'stellarium-core-review-batch-20261212.sv.po'))
# Preserve, then upsert records into both the date-stamped Stellarium TM and the general reviewed TM.
for name in ['sv-transifex-stellarium-20261212.tmx','sv-transifex-reviewed.tmx']:
 p=Path('/home/yeager/Dokument/ChatGPT/l10n/.work-swedish-tm-main-20261208')/name
 tree=ET.parse(p);root=tree.getroot();body=root.find('body'); existing={tu.get('tuid'):tu for tu in body.findall('tu')}
 for x in rows:
  a=byid[x['translation_id']]; tu=existing.get(x['translation_id'])
  if tu is None:
   tu=ET.SubElement(body,'tu',{'tuid':x['translation_id']})
  for child in list(tu): tu.remove(child)
  for typ,val in [('project','Stellarium'),('resource','po-stellarium-stellarium-pot--master'),('key',x['source']),('verification-status','reviewed-and-read-back'),('verified-date','2026-12-12')]: ET.SubElement(tu,'prop',{'type':typ}).text=val
  for lang,text in [('en',x['source_forms'].get('other','')),('sv',a['target_forms'].get('other',''))]:
   tuv=ET.SubElement(tu,'tuv',{'{http://www.w3.org/XML/1998/namespace}lang':lang});ET.SubElement(tuv,'seg').text=text
 ET.indent(tree,space='  ');tree.write(p,encoding='utf-8',xml_declaration=True)
print('PO rows',len(po),'TMX rows upserted',len(rows))
