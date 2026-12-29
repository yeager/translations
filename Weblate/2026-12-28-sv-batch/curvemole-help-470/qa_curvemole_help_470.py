import polib,re,collections,json,subprocess
from html.parser import HTMLParser
ui=polib.pofile('curvemole-ui-current-470.po');mp=collections.defaultdict(set)
for e in ui:
 if e.msgid and e.msgstr and e.msgid!=e.msgstr and 'fuzzy' not in e.flags:mp[e.msgid].add(e.msgstr)
website=polib.pofile('curvemole-website-current-470.po')
d=polib.POFile();d.metadata={'Language':'sv','Content-Type':'text/plain; charset=UTF-8'}
rx=re.compile(r'%\([^)]+\)[a-zA-Z]|\{[^{}]*\}|</?\w+[^>]*>')
for e in website:
 def sub(m):
  k=m[1];return '<strong>'+next(iter(mp[k]))+'</strong>' if k in mp and len(mp[k])==1 else m[0]
 t=re.sub(r'<strong>(.*?)</strong>',sub,e.msgstr)
 if t==e.msgstr:continue
 assert collections.Counter(rx.findall(e.msgstr))==collections.Counter(rx.findall(t)),e.msgid[:60]
 d.append(polib.POEntry(msgid=e.msgid,msgstr=t))
d.save('curvemole-help-delta-470.po')
for cmd,name in [(['msgfmt','--check','-o','/dev/null','curvemole-help-delta-470.po'],'msgfmt'),(['l10n-lint','--format','json','curvemole-help-delta-470.po'],'lint'),(['svlang','--json','check','--file','curvemole-help-delta-470.po'],'svlang'),(['hunspell','-d','sv_SE','-l'],'hunspell')]:
 r=subprocess.run(cmd,input='\n'.join(e.msgstr for e in d) if name=='hunspell' else None,text=True,capture_output=True)
 open('curvemole-help-470-'+name+'.txt','w').write(r.stdout+r.stderr);print(name,r.returncode)
print('units',len(d))
