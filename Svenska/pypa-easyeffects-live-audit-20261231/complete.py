import sys,pathlib,polib,json,time
sys.path.insert(0,str(pathlib.Path.cwd()/'local-l10n-review-20261228'))
from weblate_api import request,session,BASE
root=pathlib.Path(__file__).resolve().parent
result={}
for component,localname in [('packaging-python-org','pypa-packaging-python-org'),('warehouse','pypa-warehouse')]:
 url=f'{BASE}/api/translations/pypa/{component}/sv/file/'
 r=request('GET',url)
 live=polib.pofile(r.content.decode('utf-8-sig'))
 initial=polib.pofile(str(root/(localname+'.po')))
 initial_keys={(e.msgctxt,e.msgid,e.msgid_plural) for e in initial if not e.obsolete}
 changes=[]
 for e in live:
  key=(e.msgctxt,e.msgid,e.msgid_plural)
  if e.obsolete or e.fuzzy or e.translated() or key not in initial_keys:continue
  if e.msgid_plural:continue
  value='URL' if component=='warehouse' and e.msgid=='Url' else e.msgid
  e.msgstr=value
  changes.append(e.msgid)
 path=root/(localname+'-upload.po')
 live.save(str(path))
 result[component]={'filled':changes,'file':path.name}
 print(component,'prepared',len(changes),flush=True)
 time.sleep(3)
(root/'prepared.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
