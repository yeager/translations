from pathlib import Path
import polib,re,json,collections
p=Path(__file__).resolve().parent
def parse(path):
 s=path.read_text()
 s=re.sub(r'^#(?=[A-Za-z])','# ',s,flags=re.M)
 s=re.sub(r'^((?:msgid|msgstr(?:\[\d+\])?|msgctxt)\s+"(?:[^"\\]|\\.)*")\s+#.*$',r'\1',s,flags=re.M)
 return polib.pofile(s)
old=p.parent/'tuxemon-consolidated-fidelity-20270102'
oldsource={e.msgid:e.msgstr for e in parse(old/'live-source-en.po') if e.msgid}
oldsv={e.msgid:e.msgstr for e in parse(old/'weblate-sv.po') if e.msgid}
src=parse(p/'live-source-en.po')
current={e.msgctxt:e.msgid for e in src if e.msgctxt}
assert len(current)==len(oldsource)==2052
assert current==oldsource,'Source content changed beyond context migration'
out=polib.POFile()
out.metadata={'Project-Id-Version':'Tuxemon','Language':'sv','Content-Type':'text/plain; charset=UTF-8','Plural-Forms':'nplurals=2; plural=(n != 1);'}
issues=[];missing=[]
pat=r'\$?\{\{?[A-Za-z_][\w.]*\}\}?'
for e in src:
 if not e.msgctxt:continue
 key=e.msgctxt
 target=oldsv.get(key,'') if e.msgid else ''
 if e.msgid and not target:missing.append(key)
 if target and collections.Counter(re.findall(pat,e.msgid))!=collections.Counter(re.findall(pat,target)):
  issues.append(key)
 out.append(polib.POEntry(msgctxt=key,msgid=e.msgid,msgstr=target))
assert not issues,issues
out.save(str(p/'sv.po'))
(p/'source-diff.json').write_text(json.dumps({'keys':len(current),'added':0,'removed':0,'changed':0,'empty_source':[k for k,v in current.items() if not v],'missing_nonempty_translation':missing,'placeholder_issues':issues},ensure_ascii=False,indent=2)+'\n')
print('Context keys',len(current),'empty source',sum(not x for x in current.values()),'missing nonempty',len(missing))
