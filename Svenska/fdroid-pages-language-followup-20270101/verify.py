from pathlib import Path
import sys,polib,json,re,collections
r=Path(__file__).parent
sys.path.insert(0,str(r.parent/'local-l10n-review-20261228'))
from weblate_api import session,BASE
q=session.get(BASE+'/api/translations/f-droid/website-pages/en/file/',params={'format':'po'},timeout=60);q.raise_for_status()
source=polib.pofile(q.content.decode());target=polib.pofile(str(r/'website-pages.sv.po'))
key=lambda e:(e.msgctxt,e.msgid)
assert {key(e) for e in source}=={key(e) for e in target}
assert all(e.msgstr for e in target)
def links(s):return collections.Counter(re.findall(r'\]\(([^\s)]+)(?:\s+[^)]*)?\)',s))
assert all(links(e.msgid)==links(e.msgstr) for e in target)
(r/'verification.json').write_text(json.dumps({'source_entries':len(source),'translated_local':len(target),'source_keys_match':True,'markdown_link_targets_match':True,'submitted':False},indent=2)+'\n')
print('Verified',len(target),'source keys and Markdown link targets')
