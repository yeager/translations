import sys,time,json,polib
from pathlib import Path
p=Path(__file__).resolve().parent
sys.path.insert(0,str(p.parent/'local-l10n-review-20261228'))
from weblate_api import request
url='/api/translations/neoipc/neoipc-reports/sv/file/'
def fetch():return polib.pofile(request('GET',url,params={'format':'po'}).text)
live={(e.msgctxt,e.msgid):e for e in fetch() if not e.obsolete}
review=polib.pofile(str(p/'review.po'));out=polib.POFile();out.metadata=review.metadata
for e in review:
 v=live.get((e.msgctxt,e.msgid))
 if v and not v.fuzzy and v.msgstr.replace('anger den den exakta nämnaren','anges den exakta nämnaren')==e.msgstr and v.msgstr!=e.msgstr:out.append(e)
if not out:raise SystemExit('Inga oförändrade poster')
r=request('POST',url,data={'method':'translate','conflicts':'replace-translated'},files={'file':('sv.po',str(out).encode(),'text/x-gettext-translation')})
time.sleep(2);back={(e.msgctxt,e.msgid):e for e in fetch()}
report={'http':r.status_code,'submitted':len(out),'verified':sum((v:=back.get((e.msgctxt,e.msgid))) is not None and v.msgstr==e.msgstr for e in out)}
(p/'submission.json').write_text(json.dumps(report,indent=2)+'\n');print(report)
