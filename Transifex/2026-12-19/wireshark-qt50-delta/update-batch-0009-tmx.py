import json,re,xml.etree.ElementTree as ET
from pathlib import Path
from xml.sax.saxutils import escape,quoteattr
p=Path('/home/yeager/.codex/worktrees/swedish-tm-review-publish-full/projekt/sv-wireshark.tmx'); rows=json.loads(Path(__file__).with_name('batch-0009-reviewed.json').read_text()); text=p.read_text(encoding='utf-8');root=ET.fromstring(text); existing={x.get('tuid'):x for x in root.iter('tu')};new=[];updated=[]
for row in rows:
 tid=row['translation_id']; plural=('one' in row['source'] and 'other' in row['source']);forms=('one','other') if plural else (next(iter(row['source'])),)
 for form in forms:
  tuid=tid+(':'+form if plural else '')
  src=row['source'][form];tgt=row['target'][form]
  if tuid in existing:
   tu=existing[tuid];views={v.get('{http://www.w3.org/XML/1998/namespace}lang'):v for v in tu.findall('tuv')}
   if 'en' not in views or views['en'].findtext('seg','')!=src:raise RuntimeError('Existing TM source mismatch: '+tuid)
   views['sv'].find('seg').text=tgt
   props={x.get('type'):x for x in tu.findall('prop')}
   for name,value in [('verification-status','manually-reviewed-and-read-back'),('reviewed-date','2026-12-19'),('transifex-id',tuid)]:
    if name in props:props[name].text=value
    else:ET.SubElement(tu,'prop',{'type':name}).text=value
   updated.append({'tuid':tuid,'target':tgt})
  else:
   props=[('project','transifex:wireshark'),('resource','qt-50'),('context',row.get('context') or ''),('verification-status','manually-reviewed-and-read-back'),('reviewed-date','2026-12-19'),('transifex-id',tuid)]
   propxml=''.join(f'<prop type={quoteattr(k)}>{escape(v)}</prop>' for k,v in props)
   new.append(f'<tu tuid={quoteattr(tuid)}>{propxml}<tuv xml:lang="en"><seg>{escape(src)}</seg></tuv><tuv xml:lang="sv"><seg>{escape(tgt)}</seg></tuv></tu>')
   existing[tuid]=None
# Replace only existing TUs touched, preserving other file formatting.
for info in updated:
 tu=next(x for x in root.iter('tu') if x.get('tuid')==info['tuid'])
 old=re.search(r'<tu\b[^>]*\btuid="'+re.escape(info['tuid'])+r'"[^>]*>.*?</tu>',text).group(0)
 replacement=ET.tostring(tu,encoding='unicode',short_empty_elements=True)
 text=text.replace(old,replacement,1)
if new:text=text.replace('</body>','\n'+'\n'.join(new)+'\n</body>')
check=ET.fromstring(text);ids=[x.get('tuid') for x in check.iter('tu')]
if len(ids)!=len(set(ids)):raise RuntimeError('TMX has duplicate TUIDs')
p.write_text(text,encoding='utf-8')
print(json.dumps({'new_tus':len(new),'updated_existing_tus':len(updated),'resulting_tus':len(ids),'unique_tuid':len(set(ids)),'updated_ids':updated,'xml_parse':'passed'},ensure_ascii=False))
