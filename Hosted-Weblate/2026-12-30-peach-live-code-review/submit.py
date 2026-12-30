import sys,json,polib,time
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'local-l10n-review-20261228'))
from weblate_api import request
root=Path(__file__).resolve().parent
url='/api/translations/peach/server/sv/file/'
delta=json.loads((root/'delta.json').read_text())
def fetch():return polib.pofile(request('GET',url,params={'format':'po'}).text)
live={e.msgctxt:e for e in fetch() if e.msgctxt}
out=polib.POFile()
for d in delta:
 e=live.get(d['key'][1:])
 if not e or e.msgid!=d['webate_source'] or e.msgstr!=d['before'] or e.fuzzy or e.obsolete:
  print('SKIP changed',d['key']);continue
 out.append(polib.POEntry(msgctxt=e.msgctxt,msgid=e.msgid,msgstr=d['after']))
if not out:raise SystemExit('No unchanged units to submit')
out.metadata=polib.pofile(str(root/'server.po')).metadata
r=request('POST',url,data={'method':'translate','conflicts':'replace-translated'},files={'file':('sv.po',str(out).encode(),'text/x-gettext-translation')})
print('Upload HTTP',r.status_code,'entries',len(out),flush=True)
time.sleep(2)
after={e.msgctxt:e for e in fetch() if e.msgctxt}
ok=sum(e.msgctxt in after and after[e.msgctxt].msgstr==e.msgstr for e in out)
print('Read-back verified',ok,'/',len(out))
(root/'submission.json').write_text(json.dumps({'submitted':len(out),'verified':ok,'http':r.status_code},indent=2)+'\n')
