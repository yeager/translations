import sys,json,polib,time
from pathlib import Path
root=Path(__file__).resolve().parent
sys.path.insert(0,str(root.parent/'local-l10n-review-20261228'))
from weblate_api import request
url='/api/translations/peach/dev/sv/file/'
delta=json.loads((root/'delta.json').read_text())
def fetch():return polib.pofile(request('GET',url,params={'format':'po'}).text)
live={e.msgctxt:e for e in fetch() if e.msgctxt}
out=polib.POFile()
for d in delta:
 e=live.get(d['key'])
 if not e or e.msgid!=d['source'] or e.msgstr!=d['before'] or e.fuzzy or e.obsolete:continue
 out.append(polib.POEntry(msgctxt=e.msgctxt,msgid=e.msgid,msgstr=d['after']))
if not out:raise SystemExit('No unchanged units to submit')
out.metadata=polib.pofile(str(root/'dev.po')).metadata
r=request('POST',url,data={'method':'translate','conflicts':'replace-translated'},files={'file':('sv.po',str(out).encode(),'text/x-gettext-translation')})
time.sleep(2)
back={e.msgctxt:e for e in fetch() if e.msgctxt}
n=sum(e.msgctxt in back and back[e.msgctxt].msgstr==e.msgstr for e in out)
report={'http':r.status_code,'submitted':len(out),'verified':n}
(root/'submission.json').write_text(json.dumps(report,indent=2)+'\n');print(report)
