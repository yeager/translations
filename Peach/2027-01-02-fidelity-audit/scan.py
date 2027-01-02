from pathlib import Path
import requests,polib,json,re,time
p=Path(__file__).parent
s=requests.Session()
s.headers['Authorization']='Token '+(Path.home()/'.config/weblate/hosted.token').read_text().strip()
results=[];findings=[]
for c in ['navigation','catalog','cleanup','follow','manage','onboarding','server','settings','shell','cli','dev']:
 r=s.get(f'https://hosted.weblate.org/api/translations/peach/{c}/sv/file/',params={'format':'po'},timeout=40)
 results.append({'component':c,'http':r.status_code})
 if not r.ok:continue
 (p/(c+'.po')).write_bytes(r.content)
 po=polib.pofile(r.content.decode('utf-8-sig'))
 results[-1].update(total=len(po),fuzzy=len(po.fuzzy_entries()),empty=len(po.untranslated_entries()))
 for e in po:
  if not e.msgstr or e.msgid_plural:continue
  en=e.msgid;sv=e.msgstr
  if en==sv and len(en)>55 and ' ' in en:findings.append(dict(component=c,reason='identical long text',source=en,target=sv))
  elif len(en)>90 and len(sv)<len(en)*.45:findings.append(dict(component=c,reason='short translation',source=en,target=sv))
 time.sleep(.5)
(p/'inventory.json').write_text(json.dumps(results,indent=2)+'\n')
(p/'findings.json').write_text(json.dumps(findings,ensure_ascii=False,indent=2)+'\n')
print(results);print('findings',len(findings))
for x in findings[:30]:print(x['component'],x['reason'],repr(x['source'][:140]),repr(x['target'][:100]))
