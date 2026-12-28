import json,pathlib,polib
from curated import LABELS
D=pathlib.Path(__file__).parent
manifest={}
for f in sorted((D/'live-sources').glob('*/*/source.po')):
 p,c=f.parent.parent.name,f.parent.name
 # Only Weblate exports with original contexts are eligible for import.
 if p in ('gameplane','darktable','openhangar'):continue
 src=polib.pofile(str(f));out=polib.POFile()
 out.metadata={'Language':'sv','Content-Type':'text/plain; charset=UTF-8','Plural-Forms':'nplurals=2; plural=(n != 1);'}
 for e in src:
  if e.obsolete or e.msgid_plural or e.msgid not in LABELS:continue
  # A context can contain a protocol identifier; leave it for specialist review.
  if any(x in (e.msgctxt or '').lower() for x in ('format','protocol','locale','direction','strftime','placeholder','code','enum')):continue
  out.append(polib.POEntry(msgid=e.msgid,msgctxt=e.msgctxt,msgstr=LABELS[e.msgid]))
 d=D/'reviewed-imports'/p;d.mkdir(parents=True,exist_ok=True)
 out.save(str(d/(c+'.po')))
 manifest[p+'/'+c]=len(out)
(D/'reviewed-import-counts.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2))
print('Curated labels',sum(manifest.values()),'components',len(manifest))
