import json,polib,xml.etree.ElementTree as ET
from pathlib import Path
D=Path(__file__).parent; rows=sorted(json.loads((D/'live-units-final.json').read_text()),key=lambda x:x['position'])
p=polib.POFile();p.metadata={'Project-Id-Version':'Matomo','PO-Revision-Date':'2026-12-09 22:30+0100','Last-Translator':'Yeager','Language-Team':'Swedish','Language':'sv_SE','MIME-Version':'1.0','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit','Plural-Forms':'nplurals=2; plural=(n != 1);'}
t=ET.Element('tmx',version='1.4');ET.SubElement(t,'header',creationtool='swedish-tm',creationtoolversion='1.0',segtype='sentence',o_tmf='TMX',adminlang='sv',srclang='en',datatype='PlainText');b=ET.SubElement(t,'body')
for u in rows:
 s=u['source'];v=u['target'];e=polib.POEntry(msgctxt=f"weblate-unit-{u['id']}; {u.get('context','')}",msgid=s[0],msgstr=v[0] if v else '')
 if len(s)>1:e.msgid_plural=s[1];e.msgstr_plural={0:v[0] if v else '',1:v[1] if len(v)>1 else ''}
 p.append(e)
 tu=ET.SubElement(b,'tu',tuid=f"weblate-unit-{u['id']}");ET.SubElement(tu,'prop',type='context').text=u.get('context','');ET.SubElement(tu,'prop',type='verification-method').text='Line reviewed; Weblate API live readback';ET.SubElement(tu,'prop',type='verified-date').text='2026-12-09'
 for lang,seg in [('en',s[0]),('sv',v[0] if v else '')]:
  tv=ET.SubElement(tu,'tuv',{'{http://www.w3.org/XML/1998/namespace}lang':lang});ET.SubElement(tv,'seg').text=seg
p.save(str(D/'sv.po'));ET.indent(t,space='  ');ET.ElementTree(t).write(D/'sv-weblate-matomo.tmx',encoding='utf-8',xml_declaration=True)
