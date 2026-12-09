import json, pathlib, urllib.request, urllib.error
D=pathlib.Path(__file__).parent
p=pathlib.Path('/home/yeager/.config/l10n/hosted-weblate.env')
token=next((x.split('=',1)[1].strip().strip('"\'') for x in p.read_text().splitlines() if x.startswith('HOSTED_WEBLATE_TOKEN=')),'')
if not token: raise SystemExit('Hosted Weblate token unavailable')
headers={'Authorization':'Token '+token,'Accept':'application/json','Content-Type':'application/json'}
translations=json.loads((D/'translations.json').read_text())
readback=[]
for uid,target in translations.items():
    url=f'https://hosted.weblate.org/api/units/{uid}/'
    data=json.dumps({'target':[target],'state':20,'fuzzy':False},ensure_ascii=False).encode()
    req=urllib.request.Request(url,data=data,method='PATCH',headers=headers)
    with urllib.request.urlopen(req,timeout=25) as r: changed=json.load(r)
    req=urllib.request.Request(url,headers={'Authorization':'Token '+token,'Accept':'application/json'})
    with urllib.request.urlopen(req,timeout=25) as r: current=json.load(r)
    ok=current.get('target')==[target] and current.get('translated') and not current.get('fuzzy') and current.get('state')==20
    readback.append({'id':int(uid),'source':current.get('source'),'target':current.get('target'),'translated':current.get('translated'),'state':current.get('state'),'fuzzy':current.get('fuzzy'),'api_readback':ok,'has_failing_check':current.get('has_failing_check',False),'url':url})
    print(uid,'OK' if ok else 'MISMATCH')
(D/'readback.json').write_text(json.dumps(readback,ensure_ascii=False,indent=2)+'\n')
if not all(x['api_readback'] for x in readback): raise SystemExit('API readback mismatch')
