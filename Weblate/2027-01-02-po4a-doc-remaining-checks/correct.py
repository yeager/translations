import polib,json
from pathlib import Path
p=polib.pofile('original.po')
source=json.loads(Path('flags.json').read_text())[74]['source'][0]
e=next(e for e in p if e.msgid==source)
old=e.msgstr
assert '&amp;&amp;' in old and '&&' in source
e.msgstr=old.replace('&amp;&amp;','&&').replace('Nu när dokumentet är format, översätt det:','När dokumentet nu har byggts, översätt det:')
p.save('candidate.po')
Path('changes.json').write_text(json.dumps([{'source':source,'old':old,'new':e.msgstr}],ensure_ascii=False,indent=2))
Path('all.txt').write_text('\n'.join(e.msgstr or '\n'.join(e.msgstr_plural.values()) for e in p))
