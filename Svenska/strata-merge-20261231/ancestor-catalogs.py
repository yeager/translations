from pathlib import Path
import subprocess,json,concurrent.futures,urllib.parse
w=Path(__file__).resolve().parent
r=json.loads((w/'refs.json').read_text());base=r['ancestor'];head=r['head']
def raw(repo,p,ref):
 x=subprocess.run(['gh','api','repos/'+repo+'/contents/'+urllib.parse.quote(p,safe='/')+'?ref='+ref,'-H','Accept: application/vnd.github.raw+json'],capture_output=True,check=True)
 return x.stdout
def getlist():
 return json.loads(subprocess.check_output(['gh','api','repos/Niko1221/Strata/contents/app/host/src/locales?ref='+base]))
files=getlist();d=w/'ancestor-catalogs';d.mkdir(exist_ok=True)
names=[x['name'] for x in files if x['name']=='en.json' or x['name'].endswith('-en.json')]
def get(n):
 p='app/host/src/locales/'+n
 (d/n).write_bytes(raw('Niko1221/Strata',p,base))
with concurrent.futures.ThreadPoolExecutor(max_workers=5) as pool:list(pool.map(get,names))
print(len(names),sorted(names))
