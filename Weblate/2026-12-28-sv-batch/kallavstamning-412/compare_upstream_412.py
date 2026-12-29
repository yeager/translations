import json,subprocess,polib,pathlib
P=pathlib.Path
configs=[
 ('abstract-play/gameslib-results','/tmp/abstract-current-review-412','locales/en/apresults.json'),
 ('meadowboard/web','/tmp/meadow-current-review-412','locales/en/app.json'),
 ('rotorflight/rotorflight-configurator','/tmp/rotor-current-review-412','locales/en/messages.json')]
def flatten(x,p=''):
 if isinstance(x,dict):
  out={}
  for k,v in x.items():out.update(flatten(v,p+'.'+k if p else k))
  return out
 return {p:x} if isinstance(x,str) else {}
report={}
for comp,repo,path in configs:
 raw=json.loads(subprocess.check_output(['git','-C',repo,'show','HEAD:'+path]))
 upstream=({k:v['message'] for k,v in raw.items() if isinstance(v,dict) and isinstance(v.get('message'),str)} if comp.startswith('rotorflight/') else flatten(raw))
 source={e.msgctxt:e.msgid for e in polib.pofile(str(P('live-sources')/comp/'source.po'))}
 assert None not in source
 missing={k:upstream[k] for k in sorted(upstream.keys()-source.keys())}
 extra={k:source[k] for k in sorted(source.keys()-upstream.keys())}
 changed={k:{'weblate':source[k],'upstream':upstream[k]} for k in sorted(source.keys()&upstream.keys()) if source[k]!=upstream[k]}
 report[comp]={'commit':subprocess.check_output(['git','-C',repo,'rev-parse','HEAD'],text=True).strip(),'path':path,'weblate_count':len(source),'upstream_count':len(upstream),'upstream_only':missing,'weblate_only':extra,'changed':changed}
 print(comp,len(source),len(upstream),'nya',len(missing),'gamla',len(extra),'ändrade',len(changed))
P('upstream-differences-412.json').write_text(json.dumps(report,ensure_ascii=False,indent=2))
