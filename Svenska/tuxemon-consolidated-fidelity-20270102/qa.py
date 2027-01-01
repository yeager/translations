from pathlib import Path
import polib,collections,re,json
p=Path(__file__).parent
sv=polib.pofile(str(p/'delivery/mods/tuxemon/l18n/sv_SE/LC_MESSAGES/base.po'))
en=polib.pofile(str(p.parent/'tuxemon-sv-current/base.en.po'))
sources=collections.defaultdict(list)
for e in en:
 if e.msgid:sources[e.msgid].append(e.msgstr)
q=polib.POFile();q.metadata={'Language':'sv','Plural-Forms':'nplurals=2; plural=(n != 1);','Content-Type':'text/plain; charset=UTF-8'}
pat=r'\$?\{\{?[A-Za-z_][\w.]*\}\}?'
issues=[]
for e in sv:
 if not e.msgid:continue
 src=sources[e.msgid][0]
 if e.msgid=='tm_all_in_description':src='Technique Manual that teaches the All In technique.'
 if e.msgid=='crystal_town':src='Crystal'
 if collections.Counter(re.findall(pat,src))!=collections.Counter(re.findall(pat,e.msgstr)):issues.append(e.msgid)
 q.append(polib.POEntry(msgctxt=e.msgid,msgid=src,msgstr=e.msgstr))
q.save(str(p/'source-pairs.po'))
(p/'text.txt').write_text('\n'.join(e.msgstr for e in q)+'\n')
(p/'placeholder-issues.json').write_text(json.dumps(issues,indent=2)+'\n')
print('Source pairs',len(q),'placeholder issues',len(issues))
