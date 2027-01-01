from pathlib import Path
import polib,json
p=Path(__file__).resolve().parent
w=p.parent
src=polib.pofile(str(p/'live-source-en.po'))
en=polib.pofile(str(w/'tuxemon-sv-current/base.en.po'))
sv=polib.pofile(str(w/'tuxemon-consolidated-fidelity-20270102/delivery/mods/tuxemon/l18n/sv_SE/LC_MESSAGES/base.po'))
english={e.msgid:e.msgstr for e in en if e.msgid}
swedish={e.msgid:e.msgstr for e in sv if e.msgid}
rows=[{'context':e.msgctxt,'development_english':english.get(e.msgctxt,''),'development_swedish':swedish.get(e.msgctxt,'')} for e in src if e.msgctxt and not e.msgid]
(p/'source-gaps.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
print('Source gaps',len(rows),'with development English',sum(bool(r['development_english']) for r in rows),'with Swedish',sum(bool(r['development_swedish']) for r in rows))
