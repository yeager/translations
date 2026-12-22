from pathlib import Path
import polib,re,json
BASE=Path(__file__).parent
placeholder=re.compile(r'%(?:\([^)]+\))?[#0\- +]*(?:\d+|\*)?(?:\.(?:\d+|\*))?[hlLzjt]*[diuoxXfFeEgGaAcspn%]')
url=re.compile(r'https?://[^\s<>"\']+')
tag=re.compile(r'</?[A-Za-z][^>]*?>')
accel=re.compile(r'(?<!&)&(?!&)')
results={}
for slug in ['voter','admin']:
 source=polib.pofile(str(BASE/slug/'source-en-devel.po'))
 target=polib.pofile(str(BASE/slug/('sv-reviewed-candidate.po' if slug=='voter' else 'sv-before.po')))
 src={(e.msgctxt,e.msgid):e for e in source}
 findings=[]
 for e in target:
  s=src.get((e.msgctxt,e.msgid))
  if s is None:
   findings.append({'kind':'missing-source-entry','msgid':e.msgid[:100]});continue
  sources=[s.msgid]+([s.msgid_plural] if s.msgid_plural else [])
  targets=([e.msgstr] if e.msgstr else [])+[x for x in e.msgstr_plural.values() if x]
  for i,t in enumerate(targets):
   source_text=sources[min(i,len(sources)-1)]
   for kind,rx in [('printf-placeholders',placeholder),('urls',url),('html-tags',tag),('accelerators',accel)]:
    a=rx.findall(source_text);b=rx.findall(t)
    if kind=='html-tags': a=sorted(a);b=sorted(b)
    if a!=b:findings.append({'kind':kind,'msgid':s.msgid[:120],'source':a,'target':b})
   if source_text.count('\n')!=t.count('\n'):
    findings.append({'kind':'newline-count','msgid':s.msgid[:120],'source':source_text.count('\n'),'target':t.count('\n')})
   if (source_text[:1].isspace())!=(t[:1].isspace()) or (source_text[-1:].isspace())!=(t[-1:].isspace()):
    findings.append({'kind':'boundary-whitespace','msgid':s.msgid[:120]})
  if bool(s.msgid_plural)!=bool(e.msgid_plural):findings.append({'kind':'plural-presence','msgid':s.msgid[:120]})
  if s.msgid_plural and sorted(e.msgstr_plural.keys())!=sorted(s.msgstr_plural.keys() or e.msgstr_plural.keys()):
   # English source catalog has no translated plural slots; compare target against Swedish plural header separately.
   pass
 results[slug]={'source_entries':len(source),'target_entries':len(target),'fuzzy':sum('fuzzy' in e.flags for e in target),'findings':findings}
(BASE/'validation-custom.json').write_text(json.dumps(results,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({k:{'source_entries':v['source_entries'],'target_entries':v['target_entries'],'fuzzy':v['fuzzy'],'findings':len(v['findings']),'sample':v['findings'][:5]} for k,v in results.items()},ensure_ascii=False))
