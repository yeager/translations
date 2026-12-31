from pathlib import Path
import json,polib
r=Path(__file__).resolve().parent
src=polib.pofile(str(r/'QML-source.pot'))
missing=json.loads((r/'qml-missing.json').read_text())
texts=json.loads((r/'qml-reused.json').read_text())
for line in (r/'qml-translations.tsv').read_text().splitlines():
 i,t=line.split('|',1)
 assert missing[int(i)] not in texts
 texts[missing[int(i)]]=t
assert set(texts)=={e.msgid for e in src}
out=polib.POFile();out.metadata=polib.pofile(str(r/'R-sv.po')).metadata
out.metadata['X-Qt-Contexts']='true'
for e in src:
 t=texts[e.msgid]
 assert t
 out.append(polib.POEntry(msgctxt=e.msgctxt,msgid=e.msgid,msgstr=t,flags=e.flags[:]))
out.save(str(r/'QML-sv.po'))
print('QML',len(out),'unika texter',len(texts))
