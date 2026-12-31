import json,re,polib,collections
from pathlib import Path
def read_rows(path):
 rows={}
 for line in Path(path).read_text().splitlines():
  i,t=line.split('\t',1);i=int(i);assert i not in rows
  rows[i]=t.replace(r'\n','\n')
 return rows
def metadata(qt=False):
 m={'Project-Id-Version':'jaspPredictiveAnalytics PR 130','Language':'sv',
    'PO-Revision-Date':'2026-12-31 00:00+0000','Last-Translator':'Swedish review draft',
    'Language-Team':'Swedish','MIME-Version':'1.0','Content-Type':'text/plain; charset=UTF-8',
    'Content-Transfer-Encoding':'8bit','Plural-Forms':'nplurals=2; plural=(n != 1);'}
 if qt:m['X-Qt-Contexts']='true'
 return m
r=polib.pofile('R-source.pot');base=polib.pofile('R-baseline.po')
live=json.loads(Path('R-live.json').read_text())
old={e['source'][0]:polib.POEntry(msgid=e['source'][0],msgstr=e['target'][0]) for e in live}
extra=read_rows('R-translations.tsv')
assert set(extra)=={i for i,e in enumerate(r) if e.msgid not in old}
corrections=json.loads(Path('R-reviewed-corrections.json').read_text())
changes={c['source']:c['after'] for c in corrections}
out=polib.POFile();out.metadata=metadata()
for i,e in enumerate(r):
 t=changes.get(e.msgid,old[e.msgid].msgstr if e.msgid in old else extra[i])
 assert t
 out.append(polib.POEntry(msgid=e.msgid,msgstr=t,flags=old[e.msgid].flags[:] if e.msgid in old else []))
out.save('R-sv.po')
q=polib.pofile('QML-source.pot');qt=read_rows('QML-translations.tsv')
assert set(qt)==set(range(len(q)))
out=polib.POFile();out.metadata=metadata(True)
for i,e in enumerate(q):
 out.append(polib.POEntry(msgctxt=e.msgctxt,msgid=e.msgid,msgstr=qt[i],flags=e.flags[:]))
out.save('QML-sv.po')
for name in ['R','QML']:
 p=polib.pofile(name+'-sv.po')
 Path(name+'-text.txt').write_text('\n'.join(e.msgstr for e in p)+'\n')
print('R',len(r),'QML',len(q),'new R vs tracked',len(extra))
