"""Check reviewed Weblate source strings against pinned Cacti plugin code."""
import pathlib,json,sys,hashlib
root=pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0,str(root/'cacti-live-followup'))
from corrections import FIX
snapshot=json.loads((root/'cacti-live-followup/live-checks.json').read_text())
revisions=json.loads((root/'cacti-sv/qa/source-revisions.json').read_text())
trees=pathlib.Path('/tmp/cacti-followup-source')
results=[]
for component,data in snapshot.items():
 units=[u for u in data['units'] if u['id'] in FIX]
 if not units:continue
 files=[]
 for p in (trees/component).rglob('*'):
  if p.is_file() and p.suffix in ('.php','.js','.inc'):
   files.append((p,p.read_text(errors='replace')))
 for unit in units:
  source=unit['source'][0]
  matches=[]
  for p,body in files:
   normalized=body.replace("\\'","'")
   pos=normalized.find(source)
   if pos<0:continue
   line=normalized.count('\n',0,pos)+1
   matches.append({'file':str(p.relative_to(trees/component)),'line':line,
      'file_sha256':hashlib.sha256(p.read_bytes()).hexdigest()})
  results.append({'id':unit['id'],'component':component,'revision':revisions[component],
   'source':source,'proposal':FIX[unit['id']],'matches':matches[:5]})
out=pathlib.Path(__file__).with_name('source-matches.json')
out.write_text(json.dumps(results,ensure_ascii=False,indent=2)+'\n')
print('Exact source matches:',sum(bool(r['matches']) for r in results),'/',len(results))
