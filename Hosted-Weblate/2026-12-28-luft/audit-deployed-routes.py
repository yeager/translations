"""Check rendered Swedish pages against the proposed Fluent catalog."""
from pathlib import Path
from fluent.syntax import FluentParser,ast
from bs4 import BeautifulSoup
from urllib.request import Request,urlopen
import csv,json,subprocess,re
root=Path(__file__).resolve().parent
repo=Path('/tmp/luft-source')
ref='refs/remotes/origin/luft-sv-review-23'
p=FluentParser()
def norm(s):return ' '.join(s.split()).casefold()
def request(path):
    req=Request('https://luft.computer'+path,headers={'User-Agent':'Luft-localization-review/1.0'})
    with urlopen(req,timeout=30) as r:
        soup=BeautifulSoup(r.read(),'html.parser')
        status=r.status
    lang=soup.html.get('lang') if soup.html else None
    for el in soup(['script','style','svg']):el.decompose()
    attrs=[str(el.get(a,'')) for el in soup.find_all(True) for a in ('alt','title','aria-label','content','placeholder')]
    return status,lang,norm(soup.get_text(' ',strip=True)+' '+' '.join(attrs))
def catalog(path):
    raw=subprocess.check_output(['git','-C',str(repo),'show',ref+':'+path],text=True)
    return {n.id.name:n for n in p.parse(raw).body if isinstance(n,ast.Message)}
def literal(n):
    if n and n.value and all(isinstance(e,ast.TextElement) for e in n.value.elements):
        return ''.join(e.value for e in n.value.elements)
    return None
routes={'home':['/sv'],'download':['/sv/download'],'brand':['/sv/brand'],'privacy':['/sv/privacy'],
        'site':['/sv','/sv/download','/sv/brand','/sv/privacy']}
pages={route:request(route) for route in sorted(set(r for rs in routes.values() for r in rs))}
rows=[]
for file,rs in routes.items():
    en=catalog(f'web/site/locales/en/{file}.ftl')
    sv=catalog(f'web/site/locales/sv/{file}.ftl')
    for key,n in en.items():
        a,b=literal(n),literal(sv.get(key))
        for route in rs:
            status,lang,rendered=pages[route]
            if not a or not b or norm(a)==norm(b):result='not-comparable'
            else:
                english=norm(a) in rendered;swedish=norm(b) in rendered
                result='both' if english and swedish else 'swedish' if swedish else 'english' if english else 'neither'
            rows.append([file,key,route,result,a or '',b or ''])
out=root/'qa/deployed-routes.tsv'
with out.open('w',newline='') as f:
    w=csv.writer(f,delimiter='\t',lineterminator='\n',quoting=csv.QUOTE_ALL);w.writerow(['catalog','key','route','literal_match','english','proposed_swedish']);w.writerows(rows)
from collections import Counter
summary={'ref':subprocess.check_output(['git','-C',str(repo),'rev-parse',ref],text=True).strip(),
         'routes':{r:{'http':v[0],'lang':v[1]} for r,v in pages.items()},
         'literal_matches':dict(Counter(r[3] for r in rows)),
         'note':'Shared strings are checked on each route. Dynamic Fluent expressions, markup and conditionally rendered text are excluded or may not match literally.'}
(root/'qa/deployed-routes.json').write_text(json.dumps(summary,indent=2)+'\n')
print(json.dumps(summary,indent=2))
