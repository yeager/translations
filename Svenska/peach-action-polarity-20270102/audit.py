from pathlib import Path
import sys,polib,re,json,time
p=Path(__file__).resolve().parent
sys.path.insert(0,str(p.parent/'local-l10n-review-20261228'))
from weblate_api import session,BASE
r=session.get(BASE+'/api/projects/peach/components/',timeout=60);r.raise_for_status()
j=r.json();cs=j if isinstance(j,list) else j['results']
rules=[
 ('enable-disable','启用|开启|打开',r'\b(inaktivera|avaktivera|stäng av)\b','禁用|关闭|停用|免登录'),
 ('disable-enable','禁用|停用|关闭',r'\b(aktivera|slå på)\b','启用|开启|打开'),
 ('delete-restore','删除',r'\b(återställ|återskapa)\w*\b','恢复|还原|撤销'),
 ('restore-delete','恢复|还原',r'\b(radera|ta bort|avinstallera)\b','删除|卸载'),
 ('show-hide','显示',r'\b(dölj|göm)\w*\b','隐藏|不显示'),
 ('hide-show','隐藏',r'\b(visa)\w*\b','显示|隐藏输入'),
]
hits=[];counts={}
for c in cs:
 slug=c['slug']
 if slug=='glossary':continue
 r=session.get(f'{BASE}/api/translations/peach/{slug}/sv/file/',params={'format':'po'},timeout=90)
 if not r.ok:counts[slug]={'status':r.status_code};continue
 po=polib.pofile(r.text);n=0
 for e in po:
  if e.obsolete:continue
  t=e.msgstr or ' '.join(e.msgstr_plural.values());s=e.msgid
  for name,src,dst,exclude in rules:
   if re.search(src,s) and not re.search(exclude,s) and re.search(dst,t,re.I):
    hits.append({'component':slug,'rule':name,'source':s,'target':t})
  n+=1
 counts[slug]=n;time.sleep(.35)
(p/'findings.json').write_text(json.dumps(hits,ensure_ascii=False,indent=2)+'\n')
(p/'counts.json').write_text(json.dumps(counts,indent=2)+'\n')
print('Entries',sum(x for x in counts.values() if isinstance(x,int)),'hits',len(hits))
for h in hits[:18]:print(h['component'],h['rule'],h['source'][:80],'|',h['target'][:100])
