from pathlib import Path
import polib,json
p=Path(__file__).parent
po=polib.pofile(str(p.parent/'fdroid-weblate-po-upload-20270101/website-posts.sv.po'))
rules={
'One of the ideas that we sketched out': [
 ('få apparna de använder genom F-Droids inlämnings- och granskningsprocess','få apparna de använder att gå igenom F-Droids inlämnings- och granskningsprocess')],
 '_fdroidserver_ is the core collection': [
 ('gör den här versionen vår tio år gamla samling verktyg och knep för Android-appar mer till en verktygslåda med ett API','utvecklar den här versionen vår tio år gamla samling verktyg och knep för Android-appar till en verktygslåda med ett API')],
 'F-Droid is 10 years old': [
 ('Programvara som utvecklats och använts i tio år samlar oundvikligen på sig kvarlevor och teknisk skuld.','Programvara som utvecklas och används i tio år samlar oundvikligen på sig kvarlevor och teknisk skuld.')],
 '_config.yml_ for a safe': [
 ('_config.yml_ för ett säkert, enkelt och standardiserat konfigurationsformat','_config.yml_ ger ett säkert, enkelt och standardiserat konfigurationsformat')],
 '`fdroid mirror` now generates': [
 ('kompletta, fungerande lokala spegelförråd','fullständiga, fungerande lokala spegelförråd')]
}
changes=[]
for prefix,subs in rules.items():
 matches=[e for e in po if e.msgid.startswith(prefix)]
 assert len(matches)==1
 e=matches[0];s=e.msgstr
 for a,b in subs:
  assert a in s,a
  s=s.replace(a,b)
 changes.append(dict(source=e.msgid,context=e.msgctxt,before=e.msgstr,after=s));e.msgstr=s
po.save(str(p/'candidate.po'))
f=polib.POFile();f.metadata={'Language':'sv','Content-Type':'text/plain; charset=UTF-8'}
for c in changes:f.append(polib.POEntry(msgid=c['source'],msgstr=c['after']))
f.save(str(p/'focused.po'))
(p/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
(p/'text.txt').write_text('\n'.join(c['after'] for c in changes)+'\n')
