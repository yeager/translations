import json,pathlib,polib
P=pathlib.Path
def load(p):return json.loads(P(p).read_text())
def setpath(obj,path,val):
 for k in path[:-1]:obj=obj[k]
 obj[path[-1]]=val
for n,comp,export in [('meadow','meadowboard/web','meadowboard--web'),('rotorflight','rotorflight/rotorflight-configurator','rotorflight--rotorflight-configurator')]:
 m=load('blocked-draft-input/'+comp+'/manifest.json')
 data=load('blocked-current-20261229/'+export+'.export')
 p=polib.pofile(n+'-format-checked-fuzzy.po')
 by={int(e.msgctxt):e.msgstr for e in p}
 for i,r in enumerate(m):
  v=data
  for k in r['path']:v=v[k]
  assert v==r['source'],(n,i,v,r['source'])
  if i in by:setpath(data,r['path'],by[i])
 P(n+'-sv-current-draft.json').write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n')
 report={'source_entries':len(m),'replaced':len(by),'left_as_source':[r['index'] for r in m if r['index'] not in by],'all_are_drafts':True}
 P(n+'-json-draft-report.json').write_text(json.dumps(report,indent=2)+'\n')
 print(n,len(by),'/',len(m))
