import json,xml.etree.ElementTree as ET
from pathlib import Path
from xml.sax.saxutils import escape,quoteattr
p=Path('/home/yeager/.codex/worktrees/swedish-tm-review-publish-full/projekt/sv-wireshark.tmx'); rows=json.loads(Path(__file__).with_name('batch-0006-reviewed.json').read_text()); text=p.read_text(encoding='utf-8');root=ET.fromstring(text); existing={x.get('tuid') for x in root.iter('tu')};new=[]
for row in rows:
 trans_id=row['translation_id']; plural=('one' in row['source'] and 'other' in row['source']);forms=('one','other') if plural else (next(iter(row['source'])),)
 for form in forms:
  tuid=trans_id+(':'+form if plural else '')
  if tuid in existing:raise RuntimeError('Duplicate TMX id: '+tuid)
  props=[('project','transifex:wireshark'),('resource','qt-50'),('context',row.get('context') or ''),('verification-status','manually-reviewed-and-read-back'),('reviewed-date','2026-12-19'),('transifex-id',tuid)]
  propxml=''.join(f'<prop type={quoteattr(k)}>{escape(v)}</prop>' for k,v in props)
  new.append(f'<tu tuid={quoteattr(tuid)}>{propxml}<tuv xml:lang="en"><seg>{escape(row["source"][form])}</seg></tuv><tuv xml:lang="sv"><seg>{escape(row["target"][form])}</seg></tuv></tu>');existing.add(tuid)
text=text.replace('</body>','\n'+'\n'.join(new)+'\n</body>');ET.fromstring(text);p.write_text(text,encoding='utf-8')
print(json.dumps({'new_tus':len(new),'resulting_tus':len(existing),'unique_tuid':len(existing),'xml_parse':'passed'}))
