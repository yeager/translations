from pathlib import Path
import sys,polib,re,collections,json
p=Path(__file__).parent
sys.path.insert(0,str(p.parent/'local-l10n-review-20261228'))
from weblate_api import session,BASE
r=session.get(BASE+'/api/translations/peach/dev/sv/file/',params={'format':'po'},timeout=120);r.raise_for_status()
po=polib.pofile(r.text)
span=re.compile(r'\x60([^\x60\n]+)\x60')
differences=[]
for e in po:
 a=collections.Counter(x for x in span.findall(e.msgid) if re.search(r'--|[/_.=]',x))
 b=collections.Counter(x for x in span.findall(e.msgstr) if re.search(r'--|[/_.=]',x))
 if a-b:differences.append({'key':e.msgctxt,'source_only':list((a-b).elements()),'target_only':list((b-a).elements())})
(p/'code-span-differences.json').write_text(json.dumps(differences,ensure_ascii=False,indent=2)+'\n')
print(len(po),'entries;',len(differences),'code-span candidates')
