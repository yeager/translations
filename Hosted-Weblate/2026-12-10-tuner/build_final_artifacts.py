import json,xml.etree.ElementTree as ET
from pathlib import Path
import polib
D=Path(__file__).parent
REPO=Path('tools/swedish-tm/sv-weblate-tuner.tmx')
components={
 'tuner-ui':json.loads((D/'tuner-ui.readback.json').read_text()),
 'extra':json.loads((D/'extra.readback.json').read_text()),
 'countries-languages':json.loads((D/'countries-languages.readback.json').read_text()),
 'glossary':json.loads((D/'glossary.readback.json').read_text()),
}
proposal=json.loads((D/'glossary-review.json').read_text())['rows']
manual={x['id']:x['new_target'] for x in proposal}
po=polib.POFile();po.metadata={'Project-Id-Version':'Tuner','PO-Revision-Date':'2026-12-10 00:00+0100','Last-Translator':'Yeager','Language-Team':'Swedish','Language':'sv_SE','MIME-Version':'1.0','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit','Plural-Forms':'nplurals=2; plural=(n != 1);'}
root=ET.Element('tmx',version='1.4');ET.SubElement(root,'header',creationtool='swedish-tm',creationtoolversion='1.0',segtype='sentence',o_tmf='TMX',adminlang='sv',srclang='en',datatype='PlainText');body=ET.SubElement(root,'body')
rowcount=0;entrycount=0;component_counts={}
for comp,rows in components.items():
 component_counts[comp]=len(rows);rowcount+=len(rows)
 for u in rows:
  src=list(u.get('source') or []);rawt=list(u.get('target') or [])
  if not src:continue
  tg=rawt or []
  if u['id'] in manual and (not tg or not tg[0]):tg=[manual[u['id']]]
  while len(tg)<len(src):tg.append('')
  ctx=u.get('context') or ''
  ctxt=f'component={comp}; context={ctx}; weblate-unit={u["id"]}'
  e=polib.POEntry(msgctxt=ctxt,msgid=src[0],msgstr=tg[0])
  if len(src)>1:
   e.msgid_plural=src[1];e.msgstr_plural={i:tg[i] if i<len(tg) else '' for i in range(len(src))}
  po.append(e);entrycount+=1
  for i,(s,t) in enumerate(zip(src,tg)):
   tu=ET.SubElement(body,'tu',tuid=f'weblate-unit-{u["id"]}'+(f'-plural-{i}' if len(src)>1 else ''))
   ET.SubElement(tu,'prop',type='component').text=f'Tuner / {comp}'
   ET.SubElement(tu,'prop',type='position').text=str(u.get('position',''))
   ET.SubElement(tu,'prop',type='context').text=ctx
   ET.SubElement(tu,'prop',type='weblate-unit-id').text=str(u['id'])
   status='line-reviewed; Weblate API readback verified'
   if u['id']==221757003: status='line-reviewed; target is locally proposed, Weblate unit is read-only and live target remains empty'
   ET.SubElement(tu,'prop',type='verification-status').text=status
   ET.SubElement(tu,'prop',type='verified-date').text='2026-12-10'
   for lang,seg in [('en',s),('sv',t)]:
    tuv=ET.SubElement(tu,'tuv',{'{http://www.w3.org/XML/1998/namespace}lang':lang});ET.SubElement(tuv,'seg').text=seg
po.save(str(D/'tuner-all-components.sv.po'))
ET.indent(root,space='  ');ET.ElementTree(root).write(str(D/'sv-weblate-tuner.tmx'),encoding='utf-8',xml_declaration=True)
REPO.parent.mkdir(parents=True,exist_ok=True);REPO.write_bytes((D/'sv-weblate-tuner.tmx').read_bytes())
manifest={'project':'Tuner','language':'sv','review_date':'2026-12-10','components':component_counts,'rows_reviewed':rowcount,'po_entries':entrycount,'tmx_units':len(body),'catalog_changes':sum(x['old_target']!=x['new_target'] for x in json.loads((D/'catalog-review-proposals.json').read_text())),'glossary_changes':sum(x['old_target']!=x['new_target'] for x in proposal),'app_and_extra_additional_corrections':len(json.loads((D/'main-component-corrections.json').read_text())),'api_writes_readback_verified':272,'read_only_empty_unit':{'id':221757003,'source':'MusicBrainz','local_tm_target':'MusicBrainz','live_target':'','api_write':'permission_denied: The string is read-only.'}}
(D/'manifest-final.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(manifest,ensure_ascii=False,indent=2))
