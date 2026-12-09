import requests,json
from pathlib import Path
D=Path(__file__).parent
T=next(x.split('=',1)[1].strip() for x in Path.home().joinpath('.config/l10n/transifex.env').read_text().splitlines() if x.startswith('TRANSIFEX_TOKEN='));H={'Authorization':'Bearer '+T,'Accept':'application/vnd.api+json'}
RES=['o:linuxdeepin:p:deepin-album:r:70af8f024bffef46cd654ad36843d5fe','o:linuxdeepin:p:deepin-album:r:deepin-album_desktop','o:linuxdeepin:p:deepin-album:r:desktop','o:linuxdeepin:p:deepin-album:r:m23--deepin-album','o:linuxdeepin:p:deepin-album:r:m23--deepin-album_desktop']
all=[]
for rid in RES:
 params={'filter[resource]':rid,'filter[language]':'l:sv','include':'resource_string','limit':1000}
 r=requests.get('https://rest.api.transifex.com/resource_translations',params=params,headers=H,timeout=60);r.raise_for_status();j=r.json();inc={x['id']:x['attributes'] for x in j.get('included',[]) if x['type']=='resource_strings'}
 out=[]
 for t in j['data']:
  sid=t['relationships']['resource_string']['data']['id'];a=inc[sid];ta=t['attributes'];row={'id':t['id'],'resource':rid,'order':a.get('appearance_order'),'key':a.get('key'),'context':a.get('context'),'source':(a.get('strings') or {}).get('other') or a.get('key'),'translation':(ta.get('strings') or {}).get('other') if ta.get('strings') else '', 'reviewed':ta.get('reviewed',False),'proofread':ta.get('proofread',False)}
  out.append(row)
 out.sort(key=lambda x:(x['order'] if x['order'] is not None else -1,x['id']))
 all.extend(out)
 print(rid,len(out))
(D/'secondary-resources-live.json').write_text(json.dumps(all,ensure_ascii=False,indent=2)+'\n')
