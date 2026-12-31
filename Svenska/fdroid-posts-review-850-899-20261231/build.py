from pathlib import Path
import polib,json
d=Path(__file__).parent
p=polib.pofile(str(d.parent/'fdroid-posts-review-800-849-20261231/website-posts.sv.po'))
rules={861: [['Kringgående av Bleachs sanering', 'Kringgående av Bleachs rensningsfunktion']], 865: [['Fynd som saknar relevans eller är alltför pedantiska', 'Irrelevanta eller alltför petiga fynd']], 879: [['hos de slutpunkter som använder filerna', 'vid de slutpunkter som använder filerna']], 889: [['som svar fått öppen källkod', 'därefter ha släppts med öppen källkod']], 898: [['automatisk maskering av smeknamnsomnämnanden', 'automatisk escapning av smeknamnsomnämnanden']]}
changes=[];out=polib.POFile();out.metadata=p.metadata
for i,rs in rules.items():
 e=p[i];before=e.msgstr
 for old,new in rs:
  assert old in e.msgstr,(i,old)
  e.msgstr=e.msgstr.replace(old,new)
 if e.msgstr==before:continue
 changes.append(dict(index=i,source=e.msgid,before=before,after=e.msgstr))
 out.append(polib.POEntry(msgctxt=str(i),msgid=e.msgid,msgstr=e.msgstr))
p.save(str(d/'website-posts.sv.po'));out.save(str(d/'catalog.po'))
(d/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
(d/'reviewed.json').write_text(json.dumps(list(range(850,900)))+'\n')
(d/'text.txt').write_text('\n'.join(c['after'] for c in changes)+'\n')
