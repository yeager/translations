import json,polib,yaml,collections,pathlib,xml.etree.ElementTree as ET
P=pathlib.Path
keys=['abstract-play/gameslib-results','darktable/darktable-ui','helixscreen/helixscreen','libreget/frontend','meadowboard/web','openhangar/openhangar','pokemon-studio/pokemon-studio','rotorflight/rotorflight-configurator','yumaplayer/yumaplayer']
files={'abstract-play/gameslib-results':'abstract-results-complete-local.po','darktable/darktable-ui':'darktable-context-448.po','libreget/frontend':'libreget-weblate-443.po','openhangar/openhangar':'openhangar-context-448.po','pokemon-studio/pokemon-studio':'pokemon-context-436.po','meadowboard/web':'meadow-context-448.po','rotorflight/rotorflight-configurator':'rotorflight-format-checked-fuzzy.po'}
root=P('aligned-candidates-453');root.mkdir(exist_ok=True)
report={}
for key in keys:
 rows=json.load(open('blocked-units-422/'+key.replace('/','--')+'.json'))['rows']
 # Fresh source comparison in source-refresh-451/report.json confirms identical keys and source forms.
 values={};ambiguous=set()
 if key=='helixscreen/helixscreen':
  y=yaml.safe_load(P('helixscreen-sv-context-455.yml').read_text())['translations']
  for r in rows:
   src=r['source'][0];values[r['context']]='sv' if r['context']=='locale' else y.get(src)
 elif key=='yumaplayer/yumaplayer':
  xml=ET.parse('yumaplayer-sv-435.xml').getroot()
  for e in xml:
   values[e.get('name')]=({q.get('quantity'):q.text or '' for q in e} if len(e) else e.text or '')
 else:
  p=polib.pofile(files[key])
  if key in ['meadowboard/web','rotorflight/rotorflight-configurator']:
   m=json.load(open('blocked-draft-input/'+key+'/manifest.json'))
   for e in p:
    path=m[int(e.msgctxt)]['path'];k=path[0]
    if k in values:ambiguous.add(k)
    values[k]=e.msgstr or e.msgstr_plural
  else:
   by=collections.defaultdict(list)
   for e in p:by[(e.msgctxt or '',e.msgid,e.msgid_plural or '')].append(e)
   for r in rows:
    src=r['source'];k=(r.get('context') or '',src[0],src[1] if len(src)>1 else '')
    if key=='openhangar/openhangar':
     choices=[e for e in p if e.msgid==src[0] and (e.msgid_plural or '')==(src[1] if len(src)>1 else '')] if False else None
     break
    choices=by.get(k,[])
    if len(choices)==1:values[(r.get('context') or '',src[0],src[1] if len(src)>1 else '')]=choices[0].msgstr or choices[0].msgstr_plural
    elif len(choices)>1:ambiguous.add(r['context'])
   if key=='openhangar/openhangar':
    bysrc=collections.defaultdict(list)
    for e in p:bysrc[(e.msgid,e.msgid_plural or '')].append(e)
    for r in rows:
     src=r['source'];choices=bysrc[(src[0],src[1] if len(src)>1 else '')]
     if len(choices)==1:values[(r.get('context') or '',src[0],src[1] if len(src)>1 else '')]=choices[0].msgstr or choices[0].msgstr_plural
     elif len(choices)>1:ambiguous.add(r['context'])
 out=[];missing=[]
 for r in rows:
  k=r['context'];src=r['source'];lookup=(k or '',src[0],src[1] if len(src)>1 else '') if key in ['darktable/darktable-ui','openhangar/openhangar','abstract-play/gameslib-results','libreget/frontend','pokemon-studio/pokemon-studio'] else k;v=values.get(lookup)
  if not any(r['source']):v=None
  if not v:missing.append(k)
  out.append({'context':k,'source':r['source'],'candidate':v,'status':'needs_review' if v else 'no_source_or_missing'})
 with (root/(key.replace('/','--')+'.jsonl')).open('w') as f:
  for x in out:f.write(json.dumps(x,ensure_ascii=False)+'\n')
 report[key]={'source_rows':len(rows),'candidate_rows':len(rows)-len(missing),'missing':missing,'ambiguous':sorted(ambiguous)}
 print(key,report[key]['candidate_rows'],'/',len(rows),'missing',len(missing),'ambiguous',len(ambiguous))
(root/'report.json').write_text(json.dumps(report,ensure_ascii=False,indent=2))
