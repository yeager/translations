import pathlib,json,collections,re
b=pathlib.Path(__file__).parent;o=b/'peach-catalog-545'
j=json.loads((o/'sv.json').read_text());pending=json.loads((o/'pending.json').read_text());neutral=json.loads((o/'neutral.json').read_text())
assert set(neutral)=={r['key'] for r in pending}
for key,t in neutral.items():
 d=j;parts=key.split('.')
 for p in parts[:-1]:d=d.setdefault(p,{})
 d[parts[-1]]=t
# Weblate trims edge whitespace. Leave those strings for project-side handling.
def clean(d,p=()):
 for k,v in list(d.items()):
  if isinstance(v,dict):clean(v,p+(k,))
  elif v!=v.strip() or not v.strip():
   del d[k];print('edge whitespace skipped','.'.join(p+(k,)))
del j["avatarPicker"]["castDetail"]
clean(j)
(o/'upload.json').write_text(json.dumps(j,ensure_ascii=False,indent=2)+'\n')
