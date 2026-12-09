import json, polib, xml.etree.ElementTree as ET
from pathlib import Path
D=Path(__file__).parent
rows=sorted(json.loads((D/'live-units-final.json').read_text()),key=lambda x:x['position'])
po=polib.POFile(); po.metadata={'Project-Id-Version':'Tuner','PO-Revision-Date':'2026-12-09 22:00+0100','Last-Translator':'Yeager','Language-Team':'Swedish','Language':'sv_SE','MIME-Version':'1.0','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit','Plural-Forms':'nplurals=2; plural=(n != 1);'}
root=ET.Element('tmx',version='1.4'); ET.SubElement(root,'header',creationtool='swedish-tm',creationtoolversion='1.0',segtype='sentence',o_tmf='TMX',adminlang='sv',srclang='en',datatype='PlainText');body=ET.SubElement(root,'body')
for u in rows:
 src=u['source']; tgt=u['target']; pos=u['position']; uid=u['id']; ctx=u.get('context') or ''
 e=polib.POEntry(msgctxt=f'weblate-unit-{uid}; position={pos}; context={ctx}',msgid=src[0],msgstr=tgt[0] if tgt else '')
 if len(src)>1:
  e.msgid_plural=src[1]; e.msgstr_plural={0:tgt[0] if len(tgt)>0 else '',1:tgt[1] if len(tgt)>1 else ''}
 po.append(e)
 tu=ET.SubElement(body,'tu',tuid=f'weblate-unit-{uid}')
 ET.SubElement(tu,'prop',type='component').text='Tuner / Application'
 ET.SubElement(tu,'prop',type='position').text=str(pos)
 ET.SubElement(tu,'prop',type='context').text=ctx
 ET.SubElement(tu,'prop',type='verification-method').text='Line reviewed; Weblate API live readback'
 ET.SubElement(tu,'prop',type='verified-date').text='2026-12-09'
 for lang,seg in [('en',src[0]),('sv',tgt[0] if tgt else '')]:
  tuv=ET.SubElement(tu,'tuv',{'{http://www.w3.org/XML/1998/namespace}lang':lang});ET.SubElement(tuv,'seg').text=seg
 if len(src)>1:
  tu2=ET.SubElement(body,'tu',tuid=f'weblate-unit-{uid}-plural')
  for lang,seg in [('en',src[1]),('sv',tgt[1] if len(tgt)>1 else '')]:
   tuv=ET.SubElement(tu2,'tuv',{'{http://www.w3.org/XML/1998/namespace}lang':lang});ET.SubElement(tuv,'seg').text=seg
po.save(str(D/'sv.po'))
ET.indent(root,space='  ');ET.ElementTree(root).write(D/'sv-weblate-tuner.tmx',encoding='utf-8',xml_declaration=True)
fails=[{'position':u['position'],'source':u['source'],'target':u['target']} for u in rows if u.get('has_failing_check')]
manifest=json.loads((D/'manifest.json').read_text());manifest['status_after']['failing_checks']=len(fails);manifest['failing_check_items']=fails;manifest['rows_read_back']=sum(u.get('translated') and u.get('state')==20 and not u.get('fuzzy') for u in rows);manifest['status_after']['translated']=sum(u.get('translated') for u in rows);manifest['status_after']['untranslated']=len(rows)-manifest['status_after']['translated'];manifest['status_after']['fuzzy']=sum(u.get('fuzzy') for u in rows)
(D/'manifest.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n')
