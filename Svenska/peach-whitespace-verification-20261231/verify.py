import json,subprocess,time,requests,polib
from pathlib import Path
p=Path(__file__).parent
root=p.parent
manifest=json.loads((root/'peach-fragment-spacing-20261231/manifest.json').read_text())
ledger=json.loads((root/'peach-submission-ledger-20261231/ledger.json').read_text())
wanted={(r['component'],r['key']) for r in ledger if r['state']=='unverified_edge_whitespace'}
token=subprocess.check_output(['secret-tool','lookup','application','hosted-weblate','server','hosted.weblate.org'],text=True).strip()
s=requests.Session();s.headers['Authorization']='Token '+token
out=[]
for c in sorted({c for c,k in wanted}):
 r=s.get(f'https://hosted.weblate.org/api/translations/peach/{c}/sv/file/',params={'format':'po'},timeout=90,allow_redirects=False)
 if r.status_code==429:raise SystemExit('Rate limited; retry after '+str(r.headers.get('Retry-After')))
 r.raise_for_status()
 live={e.msgctxt:e for e in polib.pofile(r.text)}
 for m in manifest:
  if m['component']!=c or (c,m['key']) not in wanted:continue
  e=live.get(m['key'])
  status='missing' if not e else 'source_changed' if e.msgid!=m['source_zh'] else 'exact' if e.msgstr==m['proposed_sv'] else 'edge_whitespace' if e.msgstr.strip()==m['proposed_sv'].strip() else 'different'
  out.append(dict(component=c,key=m['key'],expected=m['proposed_sv'],actual=e.msgstr if e else None,status=status))
 time.sleep(2)
(p/'results.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
from collections import Counter
print(Counter(r['status'] for r in out))
