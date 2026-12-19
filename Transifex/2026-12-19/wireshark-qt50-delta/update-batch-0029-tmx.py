import json,re,xml.etree.ElementTree as ET
from pathlib import Path
from xml.sax.saxutils import escape,quoteattr
p=Path('/home/yeager/.codex/worktrees/swedish-tm-review-publish-full/projekt/sv-wireshark.tmx');rows=json.loads(Path(__file__).with_name('batch-0029-reviewed.json').read_text());text=p.read_text(encoding='utf-8');root=ET.fromstring(text);existing={x.get('tuid'):x for x in root.iter('tu')};new=[];updated=[]
for row in rows:
 tid=row['translation_id'];plural=('one' in row['source'] and 'other' in row['source']);forms=('one','other') if plural else (next(iter(row['source'])),)
 for form in forms:
  tuid=tid+(':'+form if plural else '');src=row['source'][form];tgt=row['target'][form]
  if tuid in existing:
   tu=existing[tuid];views={v.get('{http://www.w3.org/XML/1998/namespace}lang'):v for v in tu.findall('tuv')}
   if 'en' not in views or views['en'].findtext('seg','')!=src:raise RuntimeError('Existing TM source mismatch: '+tuid)
   views['sv'].find('seg').text=tgt;props={x.get('type'):x for x in tu.findall('prop')}
   for name,value in [('verification-status','manually-reviewed-and-read-back'),('reviewed-date','2026-12-19'),('transifex-id',tuid)]:
    if name in props:props[name].text=value
    else:ET.SubElement(tu,'prop',{'type':name}).text=value
   updated.append(tuid)
  else:
   props=[('project','transifex:wireshark'),('resource','qt-50'),('context',row.get('context') or ''),('verification-status','manually-reviewed-and-read-back'),('reviewed-date','2026-12-19'),('transifex-id',tuid)]
   propxml=''.join(f'<prop type={quoteattr(k)}>{escape(v)}</prop>' for k,v in props)
   new.append(f'<tu tuid={quoteattr(tuid)}>{propxml}<tuv xml:lang="en"><seg>{escape(src)}</seg></tuv><tuv xml:lang="sv"><seg>{escape(tgt)}</seg></tuv></tu>');existing[tuid]=None
for tid in updated:
 tu=next(x for x in root.iter('tu') if x.get('tuid')==tid);old=re.search(r'<tu\b[^>]*\btuid="'+re.escape(tid)+r'"[^>]*>.*?</tu>',text,re.S).group(0);text=text.replace(old,ET.tostring(tu,encoding='unicode',short_empty_elements=True),1)
if new:text=text.replace('</body>','\n'+'\n'.join(new)+'\n</body>')
parsed=ET.fromstring(text);retro_updated=[]
# Correct the superseded qt-master translation for the same ImportTextDialog help string.
legacy=next(x for x in rows if x['order']==1414)
legacy_src=legacy['source']['other'];legacy_tgt=legacy['target']['other']
for tu in parsed.iter('tu'):
 tuid=tu.get('tuid','')
 if ':r:qt-master:' not in tuid:continue
 views={v.get('{http://www.w3.org/XML/1998/namespace}lang'):v for v in tu.findall('tuv')}
 if 'en' not in views or views['en'].findtext('seg','')!=legacy_src:continue
 if 'sv' not in views:raise RuntimeError('Legacy TM unit has no Swedish target: '+tuid)
 oldtarget=views['sv'].findtext('seg','')
 if oldtarget==legacy_tgt:continue
 views['sv'].find('seg').text=legacy_tgt;props={x.get('type'):x for x in tu.findall('prop')}
 for name,value in [('verification-status','manually-reviewed-and-read-back'),('reviewed-date','2026-12-19'),('resource','qt-master'),('context','ImportTextDialog'),('transifex-id',tuid)]:
  if name in props:props[name].text=value
  else:ET.SubElement(tu,'prop',{'type':name}).text=value
 old=re.search(r'<tu\b[^>]*\btuid="'+re.escape(tuid)+r'"[^>]*>.*?</tu>',text,re.S).group(0)
 text=text.replace(old,ET.tostring(tu,encoding='unicode',short_empty_elements=True),1);retro_updated.append(tuid)
parsed=ET.fromstring(text);ids=[x.get('tuid') for x in parsed.iter('tu')]
if len(ids)!=len(set(ids)):raise RuntimeError('TMX has duplicate TUIDs')
p.write_text(text,encoding='utf-8');print(json.dumps({'new_tus':len(new),'updated_existing_tus':len(updated),'resulting_tus':len(ids),'unique_tuid':len(set(ids)),'updated_ids':updated,'xml_parse':'passed'}))
