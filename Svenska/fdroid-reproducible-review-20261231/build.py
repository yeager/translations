from pathlib import Path
import polib,json
d=Path(__file__).parent
p=polib.pofile(str(d.parent/'fdroid-style-guide-review-20261231/website-docs.sv.po'))
rules={
1413:[('för att underlätta reproduktion av byggen','för att göra det enkelt att reproducera byggen')],
1414:[('Vi följer problem','Vi följer upp problem'),('tillfälliga lösningar','kringlösningar')],
1416:[('kan reproducera en app','kan reproducera bygget av en app')],
1419:[('så ZIP-metadata och ordningsföljd saknar betydelse','(exempelvis saknar ZIP-metadata och ordningsföljd betydelse)')],
1426:[('påverkas av sorteringsordningen och så vidare','påverkas av sorteringsordningen eller har liknande egenskaper')],
1432:[('hämtas och direktivet','hämtas, och direktivet'),('från receptet i _fdroiddata_ publiceras','från receptet i _fdroiddata_, publiceras')],
1437:[('I stället för lokala filer','Utöver lokala filer kan du även använda')],
1438:[('en v1-signatur med manifest','en v1-signatur med ett manifest')],
1443:[('pipeline-artefakterna','pipelineartefakterna')]
}
del rules[1437]
changes=[];out=polib.POFile();out.metadata=p.metadata
for i,rs in rules.items():
 e=p[i];before=e.msgstr
 for old,new in rs:
  assert old in e.msgstr,(i,old)
  e.msgstr=e.msgstr.replace(old,new)
 changes.append(dict(index=i,source=e.msgid,before=before,after=e.msgstr))
 out.append(polib.POEntry(msgctxt=str(i),msgid=e.msgid,msgstr=e.msgstr))
p.save(str(d/'website-docs.sv.po'));out.save(str(d/'catalog.po'))
(d/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
(d/'reviewed.json').write_text(json.dumps(list(range(1406,1446)),indent=2)+'\n')
(d/'text.txt').write_text('\n'.join(r['after'] for r in changes)+'\n')
