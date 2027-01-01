from pathlib import Path
import sys,polib,re,collections,json,time
p=Path(__file__).resolve().parent
sys.path.insert(0,str(p.parent/'local-l10n-review-20261228'))
from weblate_api import session,BASE
r=session.get(BASE+'/api/projects/peach/components/',timeout=60);r.raise_for_status()
j=r.json();cs=j if isinstance(j,list) else j['results']
url=re.compile(r"""https?://[^\s<>"')\]\x60。），：；、！？]+""")
attr=re.compile(r"""\b(?:href|src)\s*=\s*(["'])(.*?)\1""",re.I|re.S)
issues=[];counts={}
for c in cs:
 slug=c['slug']
 if slug=='glossary':continue
 r=session.get(f'{BASE}/api/translations/peach/{slug}/sv/file/',params={'format':'po'},timeout=90)
 if not r.ok:counts[slug]={'http':r.status_code};continue
 po=polib.pofile(r.text);n=0
 for e in po:
  if e.obsolete:continue
  targets=list(e.msgstr_plural.items()) if e.msgid_plural else [(0,e.msgstr)]
  for i,t in targets:
   if not t:continue
   src=e.msgid if i==0 else e.msgid_plural
   for kind,extract in [('url',lambda s:collections.Counter(u.rstrip('.,;:!?') for u in url.findall(s))),('attribute',lambda s:collections.Counter(v for _,v in attr.findall(s)))]:
    a,b=extract(src),extract(t)
    if a!=b:issues.append({'component':slug,'kind':kind,'source':src,'target':t,'missing':list((a-b).elements()),'extra':list((b-a).elements())})
   n+=1
 counts[slug]={'forms':n}
 time.sleep(.35)
(p/'findings.json').write_text(json.dumps(issues,ensure_ascii=False,indent=2)+'\n')
(p/'counts.json').write_text(json.dumps(counts,indent=2)+'\n')
print('Components',len(counts),'findings',len(issues))
for x in issues[:8]:print(x['component'],x['kind'],str(x['missing'])[:90],str(x['extra'])[:90],x['source'][:75])
