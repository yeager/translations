import json,polib,collections,yaml
pairs={
'abstract-play/gameslib-results':'abstract-results-complete-local.po',
'darktable/darktable-ui':'darktable-context-418.po',
'helixscreen/helixscreen':'helixscreen-current-proposals.po',
'libreget/frontend':'libreget-weblate-live-421.po',
'meadowboard/web':'meadow-context-419.po',
'openhangar/openhangar':'openhangar-web-actual-context-draft.po',
'pokemon-studio/pokemon-studio':'pokemon-current-410.po',
'rotorflight/rotorflight-configurator':'rotorflight-format-checked-fuzzy.po',
'yumaplayer/yumaplayer':'yumaplayer-reviewed.po'}
report={}
for c,f in pairs.items():
 u=json.load(open('blocked-units-422/'+c.replace('/','--')+'.json'))['rows']
 p=polib.pofile(f)
 byctx=collections.defaultdict(list);bysrc=collections.defaultdict(list)
 for r in u:
  byctx[r['context'] or ''].append(r)
  if r['source']:bysrc[r['source'][0]].append(r)
 m={}
 if c.split('/')[0] in ('meadowboard','rotorflight','yumaplayer'):
  m={str(x['index']):x['path'][0] for x in json.load(open('blocked-draft-input/'+c+'/manifest.json'))}
 if c.startswith('helixscreen/'):
  m={str(x['index']):'translations->'+x['path'][0] for x in json.load(open('blocked-draft-input/'+c+'/manifest.json'))}
 missing=[];changed=[];extra=[];matched=0;seen=set()
 for e in p:
  if c.startswith('darktable/'):
   choices=[r for r in byctx[e.msgctxt or ''] if r['source'][0]==e.msgid]
  elif c.startswith('openhangar/'):choices=bysrc[e.msgid]
  elif c.startswith('helixscreen/'):
   choices=byctx.get(m.get(e.msgctxt,''),[]) or bysrc[e.msgid]
  else:
   k=m.get(e.msgctxt,e.msgctxt or '');choices=byctx.get(k,[])
  exact=[r for r in choices if r['source'][0]==e.msgid and (r['source'][1] if len(r['source'])>1 else '')==(e.msgid_plural or '')]
  if len(exact)==1:
   matched+=1;seen.add(exact[0]['id'])
  elif not choices:extra.append({'context':e.msgctxt,'source':e.msgid})
  else:changed.append({'context':e.msgctxt,'draft_source':e.msgid,'live':[r['source'] for r in choices][:3]})
 missing=[{'context':r['context'],'source':r['source']} for r in u if r['id'] not in seen]
 report[c]={'live':len(u),'draft':len(p),'matched':matched,'changed_or_ambiguous':changed,'extra':extra,'unmatched_live':missing}
 print(c,len(u),len(p),'match',matched,'changed',len(changed),'extra',len(extra),'unmatched',len(missing))
json.dump(report,open('blocked-alignment-422.json','w'),ensure_ascii=False,indent=2)
