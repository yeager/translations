import pathlib,requests,time,polib,json
from auth import token
D=pathlib.Path(__file__).parent
s=requests.Session();s.headers['Authorization']='Token '+token()
out={}
for f in sorted((D/'language-sports-reviewed').glob('*/*/sv.po')):
 key=f.parent.parent.name+'/'+f.parent.name
 r=s.get('https://hosted.weblate.org/api/translations/'+key+'/sv/file/',timeout=90)
 if r.status_code==429:break
 r.raise_for_status()
 r.encoding="utf-8"
 (D/(key.replace("/","-")+"-live-readback.po")).write_text(r.text)
 try:live=polib.pofile(r.text)
 except OSError:
  import re
  lines=r.text.splitlines(); print("PO parse error, inspect local export",key,flush=True);continue
 vals={(e.msgctxt,e.msgid):e.msgstr for e in live if not e.obsolete}
 local=polib.pofile(str(f))
 diff=[{'context':e.msgctxt,'source':e.msgid,'local':e.msgstr,'live':vals.get((e.msgctxt,e.msgid))} for e in local if vals.get((e.msgctxt,e.msgid))!=e.msgstr]
 out[key]={'local':len(local),'different':diff}
 (D/'language-sports-readback.json').write_text(json.dumps(out,ensure_ascii=False,indent=2))
 print(key,len(local),len(diff),flush=True);time.sleep(2)
