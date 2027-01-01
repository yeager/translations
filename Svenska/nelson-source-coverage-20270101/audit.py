from pathlib import Path
import json,requests,collections
p=Path(__file__).parent
repo='https://raw.githubusercontent.com/Nelson-lang/nelson/master/locale/'
draft=json.loads((p.parent/'nelson-sv-web-20261231/source.json').read_text())
ref=p.parent/'nelson-sv-web-20261231/reference'
report={}
for name in ['nelson-errors-en_US.json','nelson-ui-en_US.json']:
 r=requests.get(repo+name,timeout=45);r.raise_for_status()
 live=r.json();old=json.loads((ref/name).read_text())
 def english(j):
  return {k:(v if v else k) for k,v in j.items() if v or not k.startswith('Nelson:')}
 a=english(live);b=english(old)
 covered={k:v for k,v in a.items() if v in draft}
 missing={k:v for k,v in a.items() if v not in draft}
 report[name]={'live_keys':len(a),'covered_by_webate_source':len(covered),'not_in_weblate_source':len(missing),'added_since_reference':sorted(set(a)-set(b)),'removed_since_reference':sorted(set(b)-set(a)),'changed_since_reference':{k:[b[k],a[k]] for k in a.keys()&b.keys() if a[k]!=b[k]},'missing':missing}
 (p/name).write_bytes(r.content)
(p/'coverage.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
print({k:{x:len(v[x]) if isinstance(v[x],(list,dict)) else v[x] for x in ['live_keys','covered_by_webate_source','not_in_weblate_source','added_since_reference','changed_since_reference']} for k,v in report.items()})
