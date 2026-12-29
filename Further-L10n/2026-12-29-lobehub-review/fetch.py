from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import urllib.request,time
root=Path(__file__).resolve().parent
sha='c836ad70da627cd7f918ee29e5673952f0d9c2ce'
files=[l.split('\t')[0] for l in Path('/tmp/lobehub-pr-files.tsv').read_text().splitlines() if l.startswith('locales/sv-SE/') and l.split('\t')[0].endswith('.json')]
def fetch(pair):
 path,lang=pair
 name=path.rsplit('/',1)[1]
 out=root/lang/name;out.parent.mkdir(parents=True,exist_ok=True)
 url=f'https://raw.githubusercontent.com/yeager/lobehub/{sha}/locales/{lang}/{name}'
 for attempt in range(3):
  try:
   with urllib.request.urlopen(url,timeout=20) as r:out.write_bytes(r.read())
   return
  except Exception:
   if attempt==2:raise
   time.sleep(attempt+1)
with ThreadPoolExecutor(max_workers=12) as pool:list(pool.map(fetch,[(p,l) for p in files for l in ['en-US','sv-SE']]))
print(len(files),'catalog pairs')
