from pathlib import Path
import polib,json
p=Path(__file__).parent
po=polib.pofile(str(p.parent/'fdroid-weblate-po-upload-20270101/website-posts.sv.po'))
rules={
'We started out with a custom domain': [('Som väntat liknar vårt språk det populära språket YAML.','Vårt eget språk liknar, föga förvånande, det populära språket YAML.')],
'To keep things easy, we will continue': [('till `.yml`.','till `.yml`:')],
'In the long run, removing': [('och blir enklare att skapa verktyg','och det blir enklare att skapa verktyg')],
'Testing helps get updates out': [('Testmiljön hjälper oss att få ut uppdateringar','Testning hjälper oss att få ut uppdateringar')],
'Anyone can follow the CI tests': [('felrapporter för att rapportera och följa problemet','ärenden för att rapportera och följa problemet')]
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
