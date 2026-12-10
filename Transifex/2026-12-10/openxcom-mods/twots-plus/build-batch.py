import json
from pathlib import Path
import xml.etree.ElementTree as ET
D=Path(__file__).parent;batch=json.load(open(D/'batch-0000-0099.json'));live=json.load(open(D/'live.json'))
rows=[{'i':e['i'],**live[e['i']],'target':{'other':e['t']}} for e in batch]
def q(s):return '"'+s.replace('\\','\\\\').replace('"','\\"').replace('\n','\\n').replace('\t','\\t')+'"'
header='''# Swedish translation for OpenXcom Mods: The World of (Terrifying) Silence.\nmsgid ""\nmsgstr ""\n"Project-Id-Version: OpenXcom Mods (TWoTS+)\\n"\n"PO-Revision-Date: 2026-12-10 00:00+0100\\n"\n"Last-Translator: Swedish localization contributors\\n"\n"Language-Team: Swedish\\n"\n"Language: sv\\n"\n"MIME-Version: 1.0\\n"\n"Content-Type: text/plain; charset=UTF-8\\n"\n"Content-Transfer-Encoding: 8bit\\n"\n"Plural-Forms: nplurals=2; plural=(n != 1);\\n"\n\n'''
po=[header]
for x in rows:po.append(f"#. Transifex key: {x['key']}\nmsgctxt {q(x['key'])}\nmsgid {q(x['source']['other'])}\nmsgstr {q(x['target']['other'])}\n\n")
(D/'twots-plus-reviewed-0000-0099.sv.po').write_text(''.join(po))
groups={}
for x in rows:groups.setdefault((x['source']['other'],x['target']['other']),[]).append(x)
root=ET.Element('tmx',version='1.4');ET.SubElement(root,'header',{'creationtool':'Codex','creationtoolversion':'2026-12-10','segtype':'sentence','o-tmf':'none','adminlang':'en','srclang':'en','datatype':'PlainText'});body=ET.SubElement(root,'body')
for (src,dst),rs in groups.items():
 tu=ET.SubElement(body,'tu',tuid=rs[0]['string_id'])
 for typ,val in [('resource','OpenXcom Mods / TWoTS+'),('review-date','2026-12-10'),('review-method','Manual row-by-row source/target/context review; Transifex API readback')]:ET.SubElement(tu,'prop',type=typ).text=val
 for x in rs:
  for typ,val in [('key',x['key']),('transifex-string-id',x['string_id']),('translation-id',x['translation_id'])]:ET.SubElement(tu,'prop',type=typ).text=val
 for lang,val in [('en',src),('sv',dst)]:ET.SubElement(ET.SubElement(tu,'tuv',{'{http://www.w3.org/XML/1998/namespace}lang':lang}),'seg').text=val
ET.indent(root,space='  ');(D/'sv-transifex-openxcom-mods-twots-plus.tmx').write_text('<?xml version="1.0" encoding="UTF-8"?>\n'+ET.tostring(root,encoding='unicode')+'\n')
print('PO rows',len(rows),'TMX pairs',len(groups),'IDs retained',sum(len(v) for v in groups.values()))
