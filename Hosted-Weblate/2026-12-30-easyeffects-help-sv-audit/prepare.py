import sys,json,polib
from pathlib import Path
p=Path(__file__).resolve().parent
sys.path.insert(0,str(p.parent/'local-l10n-review-20261228'))
from weblate_api import request
live=polib.pofile(request('GET','/api/translations/easyeffects/main/sv/file/',params={'format':'po'}).text)
(p/'live.po').write_text(str(live))
changes={'When enabled, a delay is applied before linking the audio filters.':'När alternativet är aktiverat kopplas ljudfiltren ihop först efter en fördröjning.','Mic monitor plays to output effects pipeline':'Mikrofonens medhörning spelas upp via utgångens effektkedja.'}
out=polib.POFile();out.metadata=live.metadata;delta=[]
for e in live:
 if e.msgid in changes and not e.obsolete and not e.fuzzy and e.msgstr!=changes[e.msgid]:
  delta.append({'source':e.msgid,'context':e.msgctxt,'before':e.msgstr,'after':changes[e.msgid]})
  e.msgstr=changes[e.msgid];out.append(e)
assert len(out)==2,delta
out.save(str(p/'review.po'));(p/'delta.json').write_text(json.dumps(delta,ensure_ascii=False,indent=2))
(p/'review-text.txt').write_text('\n'.join(e.msgstr for e in out))
