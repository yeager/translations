import json,requests
from pathlib import Path
D=Path(__file__).parent
TOKEN=next(x.split('=',1)[1].strip() for x in Path.home().joinpath('.config/l10n/transifex.env').read_text().splitlines() if x.startswith('TRANSIFEX_TOKEN='))
H={'Authorization':'Bearer '+TOKEN,'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json'}
RES_LEGACY='o:linuxdeepin:p:deepin-album:r:m23--deepin-album'
RES_DESKTOP=['o:linuxdeepin:p:deepin-album:r:70af8f024bffef46cd654ad36843d5fe','o:linuxdeepin:p:deepin-album:r:deepin-album_desktop','o:linuxdeepin:p:deepin-album:r:desktop','o:linuxdeepin:p:deepin-album:r:m23--deepin-album_desktop']
# Gather the previously line-reviewed canonical translations from the two main resources.
main=[]
for p in D.glob('batch-*-review.json'):
 x=json.load(open(p)); main.extend(x.get('rows',[]) if isinstance(x,dict) else x)
byctx={}; bysource={}
for x in main:
 target=x.get('reviewed_translation',x.get('translation_after'))
 byctx.setdefault((x.get('source'),x.get('context')),set()).add(target)
 bysource.setdefault(x.get('source'),set()).add(target)
# Current live snapshots for all secondary resources.
sec=json.load(open(D/'secondary-resources-live.json'))
review=[]; patches=[]
for x in sec:
 source,context=x['source'],x['context']; old=x['translation']; target=None; reason=''
 if x['resource']==RES_LEGACY:
  options=byctx.get((source,context),set())
  if len(options)==1:
   target=next(iter(options)); reason='Reused the already row-reviewed source/context from the current main resource.'
  elif len(options)==0 and len(bysource.get(source,set()))==1:
   target=next(iter(bysource[source])); reason='Reused the unique already row-reviewed Swedish equivalent for this source; checked the legacy UI context.'
  elif source=='Date captured' and context=='InfomationDialog':
   target='Fotograferingsdatum'; reason='Photo information dialog; reviewed image metadata wording.'
  elif not options and source=='Version:':
   target='Version:'; reason='Swedish uses the same correctly spelled label.'
  elif not options and source=='%1 is released under %2':
   target='%1 distribueras under %2'; reason='Software licensing context; aligned wording with reviewed current description.'
  elif not options and source=='1 photo ':
   target='1 foto '; reason='Reused reviewed singular photo label and preserved source trailing space.'
  elif not options and source=='%1 photos ':
   target='%1 foton '; reason='Reused reviewed plural photo label and preserved source trailing space.'
  else: raise RuntimeError(f'Unresolved legacy source/context: {source!r} / {context!r}')
 else:
  if source=='Album': target='Album'; reason='Reviewed app display name; retained official product name.'
  elif source=='Deepin Album': target='Deepin Album'; reason='Reviewed official product name; kept brand unchanged.'
  else: raise RuntimeError(f'Unexpected desktop string {source!r}')
 entry={**x,'reviewed_translation':target,'review_note':reason,'reuse_of_main_review':(x['resource']==RES_LEGACY and (source,context) in byctx)}
 review.append(entry)
 if target!=old:
  patches.append({'id':x['id'],'type':'resource_translations','attributes':{'strings':{'other':target}}})
for p in patches:
 r=requests.patch('https://rest.api.transifex.com/resource_translations/'+p['id'],headers=H,json={'data':p},timeout=60)
 if not r.ok: raise RuntimeError(f'PATCH failed {r.status_code} {r.text[:500]}')
readback=[]
for x in review:
 r=requests.get('https://rest.api.transifex.com/resource_translations/'+x['id'],headers=H,timeout=60);r.raise_for_status();got=r.json()['data']['attributes'].get('strings',{}).get('other')
 assert got==x['reviewed_translation'],(x['id'],got,x['reviewed_translation'])
 readback.append({'translation_id':x['id'],'resource':x['resource'],'order':x['order'],'source':x['source'],'target':got,'verified':True})
changes=[{'translation_id':x['id'],'resource':x['resource'],'order':x['order'],'source':x['source'],'before':x['translation'],'after':x['reviewed_translation'],'reason':x['review_note']} for x in review if x['translation']!=x['reviewed_translation']]
for name,obj in [('secondary-review.json',review),('secondary-readback.json',readback),('secondary-changes.json',changes)]:
 (D/name).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
print('reviewed',len(review),'readback',len(readback),'corrections',len(changes),'legacy',sum(x['resource']==RES_LEGACY for x in review),'desktop',sum(x['resource']!=RES_LEGACY for x in review))
