from pathlib import Path
import polib,json,collections,re
r=Path(__file__).resolve().parent
base=r.parent/'fdroid-website-readiness-20261231'
edits={
 'website-docs.sv.po':{
  178:[('en app som inte fungerar eller är till nytta om du inte har Google Maps installerat','en app som inte fungerar eller inte är till någon nytta om Google Maps saknas')],
  855:[('Det är i sig knappt ett mindre besvär','I sig är det knappast ens ett mindre besvär')],
  1384:[('För en app\nsom ges ut under *GPL**v2*** är det juridiskt\ngodtagbart om','För en app\nsom ges ut under *GPL**v2*** är det bara juridiskt\ngodtagbart om')],
 },
 'website-posts.sv.po':{
  4155:[('med hänsyn till kravets allvar','med hänsyn till begärans allvar'),('och tidsfrister.','och tidsfrister')],
  4411:[('ett proprietärt bibliotek \\* som samlar in telemetri om man inte uttryckligen ställer in det så att den utesluts','ett proprietärt bibliotek \\* som samlar in telemetri om man inte uttryckligen stänger av telemetrin')],
  4746:[('Arbetet omfattar också en ny användarupplevelse som passar väl ihop med','Förändringarna går längre än en visuell uppfräschning. Användarupplevelsen gjordes om för att passa väl ihop med'),('dagens vanliga verktygslåda','dagens vanliga verktygssamling')],
  4770:[('Under lång tid gjorde Android att upplevelsen av att trycka på installera eller uppdatera blev sämre än den kunde ha varit.','Under lång tid tvingade Android fram en undermålig upplevelse när man tryckte på installera eller uppdatera.')],
 }
}
changes=[];delta=polib.POFile();delta.metadata={'Language':'sv','Content-Type':'text/plain; charset=UTF-8'}
for name in ['website-docs.sv.po','website-pages.sv.po','website-posts.sv.po']:
 po=polib.pofile(str(base/name))
 for i,pairs in edits.get(name,{}).items():
  e=po[i];before=e.msgstr
  for old,new in pairs:
   assert old in e.msgstr,(name,i,old)
   e.msgstr=e.msgstr.replace(old,new)
  assert e.msgstr!=before
  changes.append(dict(component=name,index=i,source=e.msgid,before=before,after=e.msgstr))
  delta.append(polib.POEntry(msgctxt=f'{name}:{i}',msgid=e.msgid,msgstr=e.msgstr))
 po.save(str(r/name))
delta.save(str(r/'catalog.po'))
(r/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
(r/'text.txt').write_text('\n'.join(x['after'] for x in changes)+'\n')
print('Ändringar',len(changes))
