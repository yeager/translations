import json, html, re
from pathlib import Path
import xml.etree.ElementTree as ET
D=Path(__file__).parent
rows=json.loads((D/'review-proposal.json').read_text())

def poq(s):
 return '"'+s.replace('\\','\\\\').replace('"','\\"').replace('\n','\\n').replace('\t','\\t')+'"'
header='''# Swedish translation for the Brutal AI OpenXcom mod.\nmsgid ""\nmsgstr ""\n"Project-Id-Version: OpenXcom Mods (Brutal AI)\\n"\n"PO-Revision-Date: 2026-12-10 00:00+0100\\n"\n"Last-Translator: Swedish localization contributors\\n"\n"Language-Team: Swedish\\n"\n"Language: sv\\n"\n"MIME-Version: 1.0\\n"\n"Content-Type: text/plain; charset=UTF-8\\n"\n"Content-Transfer-Encoding: 8bit\\n"\n"Plural-Forms: nplurals=2; plural=(n != 1);\\n"\n\n'''
po=[header]
for r in rows:
 po.append(f"#. Transifex key: {r['key']}\nmsgctxt {poq(r['key'])}\nmsgid {poq(r['source'].get('other',''))}\nmsgstr {poq(r['target']['other'])}\n\n")
(D/'brutal-ai-reviewed.sv.po').write_text(''.join(po))

groups={}
for r in rows:
 pair=(r['source'].get('other',''),r['target']['other'])
 groups.setdefault(pair,[]).append(r)
root=ET.Element('tmx',version='1.4')
h=ET.SubElement(root,'header',{'creationtool':'Codex','creationtoolversion':'2026-12-10','segtype':'sentence','o-tmf':'none','adminlang':'en','srclang':'en','datatype':'PlainText'})
body=ET.SubElement(root,'body')
for (src,dst),rs in groups.items():
 tu=ET.SubElement(body,'tu',tuid=rs[0]['string_id'])
 ET.SubElement(tu,'prop',type='resource').text='OpenXcom Mods / Brutal AI'
 ET.SubElement(tu,'prop',type='review-date').text='2026-12-10'
 ET.SubElement(tu,'prop',type='review-method').text='Manual source/key/context review; Transifex API readback'
 for r in rs:
  ET.SubElement(tu,'prop',type='key').text=r['key']
  ET.SubElement(tu,'prop',type='transifex-string-id').text=r['string_id']
  ET.SubElement(tu,'prop',type='translation-id').text=r['translation_id']
 for lang,text in [('en',src),('sv',dst)]:
  tuv=ET.SubElement(tu,'tuv',{'xml:lang':lang})
  ET.SubElement(tuv,'seg').text=text
ET.indent(root,space='  ')
tmx='<?xml version="1.0" encoding="UTF-8"?>\n'+ET.tostring(root,encoding='unicode')+'\n'
(D/'sv-transifex-openxcom-mods-brutal-ai.tmx').write_text(tmx)
unique=len(groups)
report=f'''# OpenXcom Mods — Brutal AI svenskgranskning\n\n- Resurs: `o:openxcom:p:openxcom-mods:r:brutal-ai`\n- Radvis granskade: {len(rows)} av {len(rows)}.\n- Tidigare tomma översättningar kompletterade: {sum(not r.get('target') or not r['target'].get('other') for r in json.loads((D/'live.json').read_text()))}.\n- TMX innehåller {unique} unika engelsk-svenska par; upprepade identiska par är sammanslagna och alla Transifex-strängs-ID:n finns kvar som metadata.\n- Bevarade formatteringsmarkörer och källkodstoken, inklusive `{{ALT}}`, `{{NEWLINE}}`, `Sqrt(T.Accuracy)*3` och `terrainMeleeExtended`.\n- Använde befintlig OpenXcom-översättning för bland annat `Träffsäkerhet`, `Förbered granat`, `Rörelsekänslig granat` och `Vapenplattform`.\n- Källkodens innebörd kontrollerades för `Default Remain Autocombat`: den gäller övriga enheter som inte är spelarenheter, fientliga eller neutrala enheter.\n- Källfel normaliserades i svensk text: `consideres`, `it's`, `largests` och `consumation` är inte återgivna som felaktig svenska.\n- QA-filer: `qa-report.json`, `review-proposal.json`, `readback.json`.\n'''
(D/'README.md').write_text(report)
print('PO rows',len(rows),'TMX unique pairs',unique)
