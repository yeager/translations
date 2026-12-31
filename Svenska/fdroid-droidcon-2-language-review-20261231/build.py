from pathlib import Path
import polib,json
d=Path(__file__).parent
p=polib.pofile(str(d.parent/'fdroid-issuebot-sv-review-20261230/website-posts.sv.po'))
rules=[
("This isn't just a visual refresh.",'dagens vanliga verktygslåda','som numera är standard för sådant arbete'),
('One of our main goals','tre kärnområden','tre huvudområden'),
('Like every major F-Droid release','Precis som tidigare stora F-Droid-utgåvor markerar version 2.0 början på nästa kapitel i ett pågående arbete.','Precis som varje större F-Droid-utgåva före den är version 2.0 början på nästa kapitel i ett pågående arbete.'),
('As the rollout reaches more users','utgåvekandidater','utgivningskandidater'),
('Finally, this work would not have been possible','gemenskapsarbete','arbete med gemenskapen'),
('Finally, this work would not have been possible','utgåvehantering','hantering av utgåvor'),
('Finally, this work would not have been possible','Bidragen hjälper F-Droid att må bra','Bidragen hjälper F-Droid att fortsätta fungera väl')]
changes=[];seen=set()
for prefix,old,new in rules:
 found=[(i,e) for i,e in enumerate(p) if e.msgid.startswith(prefix) and any('2026-09-24-f-droid-2.0-a-new-chapter' in o[0] for o in e.occurrences)]
 assert len(found)==1,(prefix,len(found))
 i,e=found[0];assert old in e.msgstr,(prefix,old)
 if i not in seen:changes.append(dict(index=i,source=e.msgid,before=e.msgstr));seen.add(i)
 e.msgstr=e.msgstr.replace(old,new)
for r in changes:r['after']=p[r['index']].msgstr
out=polib.POFile();out.metadata=p.metadata
for r in changes:out.append(polib.POEntry(msgctxt=str(r['index']),msgid=r['source'],msgstr=r['after']))
p.save(str(d/'website-posts.sv.po'));out.save(str(d/'catalog.po'))
(d/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
(d/'text.txt').write_text('\n'.join(r['after'] for r in changes)+'\n')
print('Changed',len(changes),'entries')
