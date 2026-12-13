import base64,json,re,subprocess,urllib.request
repo='yeager/hunspell-sv';api='https://api.github.com/repos/'+repo;tok=subprocess.check_output(['gh','auth','token'],text=True).strip();h={'Authorization':'Bearer '+tok,'Accept':'application/vnd.github+json','X-GitHub-Api-Version':'2022-11-28','User-Agent':'l10n-review','Content-Type':'application/json'}
def get(url):
 with urllib.request.urlopen(urllib.request.Request(url,headers=h),timeout=120) as r:return r.read()
def post(url,obj,method='POST'):
 q=urllib.request.Request(url,data=json.dumps(obj,ensure_ascii=False).encode(),headers=h,method=method)
 with urllib.request.urlopen(q,timeout=240) as r:return json.loads(r.read())
ref=json.loads(get(api+'/git/ref/heads/main'));parent=ref['object']['sha'];commit=json.loads(get(api+'/git/commits/'+parent));updates={}
for path in ('sv_SE.dic','reviewed-custom-terms.txt'):
 meta=json.loads(get(api+'/contents/'+path+'?ref=main'));req=urllib.request.Request(meta['download_url'],headers={'Authorization':'Bearer '+tok,'User-Agent':'l10n-review'})
 with urllib.request.urlopen(req,timeout=120) as r:text=r.read().decode('utf-8')
 if path=='sv_SE.dic':
  lines=text.splitlines();count=int(lines[0]);entries=lines[1:];added=[]
  for w in ('kwacha','rial'):
   if not any(x.split('/')[0]==w for x in entries):entries.append(w);added.append(w)
  text='\n'.join([str(count+len(added)),*entries])+'\n'
 else:
  if 'Swedish currency names, verified in Swedish usage on 2026-12-13' not in text:
   text=text.rstrip()+'\n\n# Swedish currency names, verified in Swedish usage on 2026-12-13\n# Sources: https://sv.wiktionary.org/wiki/rial ; https://www.svd.se/a/jlXK8n/klimatspranget-zambia-kan-visa-vagen-hoppar-over-fossila-steget\nrial\nkwacha\n'
 updates[path]=text.encode('utf-8')
# Validate the updated dictionary count and terms.
lines=updates['sv_SE.dic'].decode().splitlines();assert int(lines[0])==len(lines)-1
assert all(any(x.split('/')[0]==w for x in lines[1:]) for w in ('rial','kwacha'))
treeitems=[]
for path,data in updates.items():
 blob=post(api+'/git/blobs',{'content':base64.b64encode(data).decode(),'encoding':'base64'});treeitems.append({'path':path,'mode':'100644','type':'blob','sha':blob['sha']})
tree=post(api+'/git/trees',{'base_tree':commit['tree']['sha'],'tree':treeitems});new=post(api+'/git/commits',{'message':'Add verified Swedish currency names to Hunspell','tree':tree['sha'],'parents':[parent]});post(api+'/git/refs/heads/main',{'sha':new['sha'],'force':False},'PATCH');print(json.dumps({'repo':repo,'commit':new['sha'],'branch':'main','terms':['rial','kwacha'],'entries':int(lines[0])},ensure_ascii=False))
