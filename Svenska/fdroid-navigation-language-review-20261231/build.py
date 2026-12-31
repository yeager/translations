from pathlib import Path
import polib,json
d=Path(__file__).parent
p=polib.pofile(str(d.parent/'fdroid-technical-language-review-20261231/website-posts.sv.po'))
rules=[
('One of our main goals','Inställningar och Byte i närheten','Inställningar och ”I närheten”'),
('The new user interface is built','standardverktyget för Android-appar','den etablerade verktygsuppsättningen för Android-appar'),
('Most importantly, these changes','släppa stödet för Android 6','slopa stödet för Android 6'),
('As part of this effort, the','åtgärdade alla resultat som var relevanta','hanterade alla relevanta iakttagelser'),
('All new code in this effort','moderna kodstandarder och designmönster för Android','moderna kodstandarder och designmönster för Android')
]
changes=[];seen=set()
for prefix,old,new in rules:
 found=[(i,e) for i,e in enumerate(p) if e.msgid.startswith(prefix) and any('2026-09-24-f-droid-2.0-a-new-chapter' in o[0] for o in e.occurrences)]
 assert len(found)==1,(prefix,len(found))
 i,e=found[0];assert old in e.msgstr,(prefix,old)
 if old==new:continue
 if i not in seen:changes.append(dict(index=i,source=e.msgid,before=e.msgstr));seen.add(i)
 e.msgstr=e.msgstr.replace(old,new)
for r in changes:r['after']=p[r['index']].msgstr
out=polib.POFile();out.metadata=p.metadata
for r in changes:out.append(polib.POEntry(msgctxt=str(r['index']),msgid=r['source'],msgstr=r['after']))
p.save(str(d/'website-posts.sv.po'));out.save(str(d/'catalog.po'))
(d/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
(d/'text.txt').write_text('\n'.join(r['after'] for r in changes)+'\n')
print('Changed',len(changes),'entries')
