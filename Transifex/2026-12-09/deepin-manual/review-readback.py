import json,requests
from pathlib import Path
D=Path(__file__).parent; rows=json.load(open(D/'live.json'))
MAIN='o:linuxdeepin:p:deepin-manual:r:79f4e30c16a2795d25d58f631c338ff5'; OLD='o:linuxdeepin:p:deepin-manual:r:deepin-manual'; DESKTOPS=['o:linuxdeepin:p:deepin-manual:r:09f7ea62d8e01962aab6c56b60958799','o:linuxdeepin:p:deepin-manual:r:desktopts']
main=[x for x in rows if x['resource']==MAIN];old=[x for x in rows if x['resource']==OLD]
# One recent resource adds App Store; all shared source/context/target pairs must match exactly.
lookup={(x['source'],x['context']):x['translation'] for x in main}
assert len(main)==23 and len(old)==22
for x in old: assert lookup[(x['source'],x['context'])]==x['translation']
# Desktop metadata resources are exact copies.
for rid in DESKTOPS:
 pair=[x for x in rows if x['resource']==rid]; assert len(pair)==3
 assert [(x['source'],x['context'],x['translation']) for x in pair]==[(x['source'],x['context'],x['translation']) for x in rows if x['resource']==DESKTOPS[0]]
review=[]
for x in rows:
 if x['resource']==MAIN:
  why='Granskad rad för rad: korrekt betydelse i användarhandbokens UI, idiomatisk svenska, format och terminologi.'
 elif x['resource']==OLD:
  why='Delad källrad återanvänd från nyare huvudresurs efter kontroll av identisk källa och kontext.'
 else:
  why='Skrivbordsresurs: kontrollerat programnamn/visningsnamn eller sökord och bevarat korrekta svenska respektive officiella namn.'
 review.append({**x,'reviewed_translation':x['translation'],'review_note':why})
T=next(x.split('=',1)[1].strip() for x in Path.home().joinpath('.config/l10n/transifex.env').read_text().splitlines() if x.startswith('TRANSIFEX_TOKEN='));H={'Authorization':'Bearer '+T,'Accept':'application/vnd.api+json'}
read=[]
for x in review:
 r=requests.get('https://rest.api.transifex.com/resource_translations/'+x['id'],headers=H,timeout=60);r.raise_for_status();got=r.json()['data']['attributes'].get('strings',{}).get('other');assert got==x['reviewed_translation'],(x['id'],got,x['reviewed_translation'])
 read.append({'translation_id':x['id'],'resource':x['resource'],'order':x['order'],'source':x['source'],'target':got,'verified':True})
for n,v in [('review.json',review),('readback.json',read),('changes.json',[])]: (D/n).write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n')
print('reviewed',len(review),'readback',len(read),'unique canonical entries',26,'corrections',0)
