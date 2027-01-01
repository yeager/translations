from pathlib import Path
import sys,polib,re,collections,json,time
p=Path(__file__).resolve().parent
sys.path.insert(0,str(p.parent/'local-l10n-review-20261228'))
from weblate_api import session,BASE
r=session.get(BASE+'/api/projects/peach/components/',timeout=60);r.raise_for_status()
j=r.json();cs=j if isinstance(j,list) else j['results']
pat=re.compile(r'(?<![\w.])\d+(?:[.,]\d+)?(?![\w.])')
def nums(s):return collections.Counter(x.replace(',','.') for x in pat.findall(s))
hits=[];counts={}
for c in cs:
 slug=c['slug']
 if slug=='glossary':continue
 r=session.get(f'{BASE}/api/translations/peach/{slug}/sv/file/',params={'format':'po'},timeout=90)
 if not r.ok:counts[slug]=r.status_code;continue
 po=polib.pofile(r.text);n=0
 for e in po:
  if e.obsolete:continue
  t=e.msgstr or ' '.join(e.msgstr_plural.values())
  if not t:continue
  a,b=nums(e.msgid),nums(t)
  if a-b:hits.append({'component':slug,'source':e.msgid,'target':t,'missing':list((a-b).elements()),'extra':list((b-a).elements())})
  n+=1
 counts[slug]=n;time.sleep(.35)
(p/'findings.json').write_text(json.dumps(hits,ensure_ascii=False,indent=2)+'\n')
(p/'counts.json').write_text(json.dumps(counts,indent=2)+'\n')
print('Entries',sum(x for x in counts.values() if isinstance(x,int)),'hits',len(hits))
for h in hits[:18]:print(h['component'],h['missing'][:4],h['extra'][:4],h['source'][:80])
