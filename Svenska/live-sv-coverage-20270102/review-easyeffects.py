from pathlib import Path
import sys,time,json,polib
p=Path(__file__).parent
sys.path.insert(0,str(p.parent/'local-l10n-review-20261228'))
from weblate_api import session,BASE
out=polib.POFile();out.metadata={'Language':'sv','Content-Type':'text/plain; charset=UTF-8'}
rows=[]
for c in ['main','changelog']:
 r=session.get(BASE+f'/api/translations/easyeffects/{c}/sv/units/',params={'q':'has:check','page_size':200},timeout=60)
 r.raise_for_status();j=r.json()
 assert not j.get('next')
 for u in j['results']:
  s=u['source'][0];t=u['target'][0]
  rows.append({'component':c,'source':s,'target':t})
  out.append(polib.POEntry(msgctxt=str(u['id']),msgid=s,msgstr=t))
 time.sleep(1)
(p/'easyeffects-checks.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
out.save(str(p/'focused.po'))
(p/'text.txt').write_text('\n'.join(r['target'] for r in rows)+'\n')
print('Checked candidates',len(rows))
