import json,collections,requests,subprocess,shutil,time
from pathlib import Path
import polib
p=Path(__file__).resolve().parent;base=p.parent
history=collections.defaultdict(list)
for f in sorted(base.glob('peach-*/manifest.json'),key=lambda f:f.stat().st_mtime):
 sub=f.parent/'submission.json'
 if not sub.exists():continue
 submission=json.loads(sub.read_text())
 for r in json.loads(f.read_text()):
  if not all(k in r for k in ['component','key','source_zh','proposed_sv']):continue
  result=submission.get(r['component'],{})
  verified=bool(result.get('sent')) and result.get('verified')==result.get('sent') and not result.get('skipped')
  history[(r['component'],r['key'])].append(dict(batch=f.parent.name,source=r['source_zh'],target=r['proposed_sv'],verified=verified))
t=subprocess.check_output([shutil.which('secret-tool') or '/tmp/weblate-secret-tool/usr/bin/secret-tool','lookup','application','hosted-weblate','server','hosted.weblate.org'],text=True).strip()
s=requests.Session();s.headers['Authorization']='Token '+t
out=[]
for c in sorted({c for c,k in history}):
 r=s.get(f'https://hosted.weblate.org/api/translations/peach/{c}/sv/file/',params={'format':'po'},timeout=90,allow_redirects=False)
 r.raise_for_status()
 if r.is_redirect:raise RuntimeError('Unexpected redirect')
 live={e.msgctxt:e for e in polib.pofile(r.text) if e.msgctxt}
 for (component,key),versions in history.items():
  if component!=c:continue
  latest=versions[-1];e=live.get(key)
  state='submission_unverified' if not latest['verified'] else 'missing' if not e else 'source_changed' if e.msgid!=latest['source'] else 'current' if e.msgstr==latest['target'] else 'different'
  if not latest['verified'] and e:
   if e.msgid!=latest['source']:state='unverified_source_changed'
   elif e.msgstr==latest['target']:state='unverified_live_exact'
   elif e.msgstr.strip()==latest['target'].strip():state='unverified_edge_whitespace'
   else:state='unverified_different'
  out.append(dict(component=c,key=key,latest_batch=latest['batch'],state=state,history=[v['batch'] for v in versions]))
 time.sleep(2)
(p/'ledger.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
print(collections.Counter(r['state'] for r in out))
