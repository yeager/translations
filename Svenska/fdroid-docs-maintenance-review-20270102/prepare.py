from pathlib import Path
import polib,json
p=Path(__file__).parent
po=polib.pofile(str(p.parent/'fdroid-weblate-po-upload-20270101/website-docs.sv.po'))
replacements={
653:[('Det stöddes aldrig i varken i _index-v1.json_ eller i _.yml_-metadatafiler','Det stöddes varken i _index-v1.json_ eller i _.yml_-metadatafiler')],
1161:[('anti-funktioner','antifunktioner')],
1166:[('alla funktioner som beskrivs i beskrivningen','alla funktioner som anges i beskrivningen')],
1167:[('Om appen omsluter en webbplats','Om appen visar en webbplats i ett inbyggt skal')],
1178:[('Debian-paketeringen','paketeringen för Debian')],
1188:[('inte går att bygga om','inte går att återskapa från källkod'),('oanmälda anti-funktioner','antifunktioner som inte har redovisats')],
1197:[('är föråldrad','är inaktuell')],
1205:[('problem med beroendelösningen','problem med att lösa beroendena')],
1252:[('Här är en översikt','Här är en grov översikt')],
1255:[('har en särskild licens från respektive projekt','omfattas av en särskild licens från respektive projekt')],
1260:[('alltså när de senast bidrog','genom att kontrollera när de senast bidrog'),('tar efter en tid bort dem','tar efter en tid bort de medlemmar')],
1300:[('förgreningar av huvudprojektet','forkar av huvudprojektet'),('_.gitlab-ci-yml_','_.gitlab-ci.yml_')],
1306:[('bygget för nattpublicering','nattbygget som ska publiceras')],
1316:[('bygget för nattpublicering','nattbygget som ska publiceras')],
}
changes=[]
f=polib.POFile();f.metadata={'Language':'sv','Content-Type':'text/plain; charset=UTF-8'}
for i,rs in replacements.items():
 e=po[i]; before=e.msgstr
 for a,b in rs:
  assert a in e.msgstr,(i,a)
  e.msgstr=e.msgstr.replace(a,b)
 changes.append(dict(source=e.msgid,context=e.msgctxt,before=before,after=e.msgstr))
 f.append(polib.POEntry(msgid=e.msgid,msgstr=e.msgstr,msgctxt=e.msgctxt))
f.save(str(p/'focused.po'))
(p/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
(p/'text.txt').write_text('\n'.join(c['after'] for c in changes)+'\n')
