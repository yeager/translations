from pathlib import Path
from bs4 import BeautifulSoup
import json
root=Path.home()/'.cache/fdroid-news-title-20261231/site'
results=[]
for lang,news,word in [('en','News','page'),('sv','Nyheter','sida')]:
 folder=root/lang/'news'
 files=[(1,folder/'index.html')]
 files += [(int(p.parent.name),p) for p in folder.glob('*/index.html') if p.parent.name.isdigit()]
 assert len(files)>2
 for n,p in sorted(files):
  s=BeautifulSoup(p.read_text(),'html.parser')
  expected=news if n==1 else f'{news} - {word} {n}'
  assert s.html['lang']==lang
  assert s.select_one('article.page header h2').get_text(strip=True)==expected,(lang,n)
  assert s.title.get_text(strip=True).startswith(expected+' | '),(lang,n)
  results.append(dict(lang=lang,page=n,title=expected))
Path('render-check.json').write_text(json.dumps(results,ensure_ascii=False,indent=2)+'\n')
print('Verifierade nyhetssidor',len(results))
