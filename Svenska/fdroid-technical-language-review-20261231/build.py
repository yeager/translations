from pathlib import Path
import polib,json
d=Path(__file__).parent
p=polib.pofile(str(d.parent/'fdroid-droidcon-2-language-review-20261231/website-posts.sv.po'))
rules=[
('Users who want more control still have','i åtgärdsmenyn, med de tre punkterna','i menyn för fler åtgärder (de tre punkterna)'),
('One feature that has not yet returned','ta bort och rensa appar','avinstallera appar och radera deras data'),
('One feature that has not yet returned','eftersom användargruppen är liten','eftersom få använder funktionen'),
('The app-wiping feature remains','Funktionen för att rensa appar','Funktionen för att radera appdata'),
('Also, F-Droid Privileged Extension','Androids ”sessionsinstallerare”','Androids sessionsbaserade installationsprogram'),
('For the longest time, the experience','på installera eller uppdatera','på Installera eller Uppdatera')
]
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
