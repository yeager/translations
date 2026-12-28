import json,re,collections,pathlib
from catalogs import catalog,D
from curated import LABELS
raw=json.loads((D/'translation-cache.json').read_text())
raw.update(LABELS)
pat=re.compile(r'(\{\{[^{}\n]+\}\}|\$\{[^{}\n]+\}|\{[^{}\n]*\}|<[^<>\n]+>|%(?:\d+\$)?[-+#0 ]*\d*(?:\.\d+)?[a-zA-Z]|%\d+|\\[nrt]|https?://[^\s<>]+)')
names=['GitHub','Spotify','Ghostscript','YouTube','Linux','Windows','macOS','Android','Qt','OpenGL','WebGL','JavaScript','Python']
clean={};reject={}
for a,b in raw.items():
 reason=''
 if collections.Counter(pat.findall(a))!=collections.Counter(pat.findall(b)):reason='format'
 elif any(n in a and n not in b for n in names):reason='proper_name'
 elif not b.strip():reason='empty'
 elif a==b and re.search(r'[a-zA-Z]{4}',a) and a not in LABELS:reason='unchanged'
 if reason:reject[a]=reason
 else:clean[a]=b
(D/'clean-cache.json').write_text(json.dumps(clean,ensure_ascii=False))
(D/'rejected-cache.json').write_text(json.dumps(reject,ensure_ascii=False,indent=2))
summary={}
for f in sorted((D/'live-sources').glob('*/*/source.*')):
 key=str(f.parent.relative_to(D/'live-sources'));vals,render=catalog(f,clean)
 d=D/'drafts'/key;d.mkdir(parents=True,exist_ok=True)
 ext='.po' if f.suffix=='.pot' else f.suffix
 (d/('sv'+ext)).write_text(render())
 summary[key]={'entries':len(vals),'draft_or_memory':sum(s in clean for s in vals.values()),'remaining':sum(s not in clean for s in vals.values()),'status':'local draft; semantic review incomplete'}
 (d/'stats.json').write_text(json.dumps(summary[key],ensure_ascii=False,indent=2))
(D/'draft-summary.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2))
print('Draft components',len(summary),'entries',sum(x['entries'] for x in summary.values()),'remaining',sum(x['remaining'] for x in summary.values()),'rejected',len(reject))
