import sys,json,time,requests,polib
from pathlib import Path
root=Path(__file__).resolve().parent
sys.path.insert(0,str(root.parent/'cacti-sv'))
from credential import get_token
s=requests.Session();s.headers['Authorization']='Token '+get_token()
rows=json.loads((root/'delta.json').read_text());report={}
for c in dict.fromkeys(r['component'] for r in rows):
 url=f'https://translate.cacti.net/api/translations/cacti/{c}/sv/file/'
 try:
  r=s.get(url,params={'format':'po'},timeout=40);report[c]={'preflight_http':r.status_code}
  if not r.ok:break
  live=polib.pofile(r.text);out=polib.POFile();out.metadata=live.metadata
  for d in (x for x in rows if x['component']==c):
   matches=[e for e in live if e.msgid==d['source'] and not e.obsolete]
   if len(matches)!=1 or matches[0].fuzzy:continue
   e=matches[0]
   if e.msgstr==d['after']:continue
   if e.msgstr!=d['before']:continue
   out.append(polib.POEntry(msgctxt=e.msgctxt,msgid=e.msgid,msgstr=d['after']))
  if not out:report[c]['result']='nothing-safe-to-submit';continue
  r=s.post(url,data={'method':'translate','conflicts':'replace-translated'},files={'file':('sv.po',str(out).encode(),'text/x-gettext-translation')},timeout=40)
  report[c]['upload_http']=r.status_code
  if not r.ok:break
  time.sleep(2);r=s.get(url,params={'format':'po'},timeout=40)
  report[c]['readback_http']=r.status_code
  if r.ok:
   back=polib.pofile(r.text)
   report[c]['verified']=sum(bool((v:=back.find(e.msgid,msgctxt=e.msgctxt)) and v.msgstr==e.msgstr) for e in out)
  report[c]['submitted']=len(out)
 except requests.RequestException as e:
  report.setdefault(c,{})['error_type']=type(e).__name__;break
(root/'submission.json').write_text(json.dumps(report,indent=2)+'\n')
print(report)
