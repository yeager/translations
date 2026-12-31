import json,requests,subprocess,polib,time
from pathlib import Path
p=Path(__file__).resolve().parent
rows=json.loads((p/'manifest.json').read_text())
token=subprocess.check_output(['/home/yeager/.local/bin/secret-tool','lookup','application','hosted-weblate','server','hosted.weblate.org'],text=True).strip()
s=requests.Session();s.headers['Authorization']='Token '+token
out=[]
for c in sorted({r['component'] for r in rows}):
 r=s.get(f'https://hosted.weblate.org/api/translations/peach/{c}/sv/file/',params={'format':'po'},timeout=90,allow_redirects=False)
 r.raise_for_status()
 if r.is_redirect:raise RuntimeError('Unexpected redirect')
 units={e.msgctxt:e for e in polib.pofile(r.text) if e.msgctxt}
 for x in rows:
  if x['component']!=c:continue
  e=units.get(x['key'])
  out.append(dict(component=c,key=x['key'],source_unchanged=bool(e and e.msgid==x['source_zh']),
    expected=x['proposed_sv'],observed=e.msgstr if e else None,
    verified=bool(e and e.msgid==x['source_zh'] and e.msgstr==x['proposed_sv'])))
 time.sleep(2)
(p/'readback.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
print('Exact live matches:',sum(x['verified'] for x in out),'of',len(out))
