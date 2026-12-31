import sys,pathlib,json,polib,time
sys.path.insert(0,str(pathlib.Path.cwd()/'local-l10n-review-20261228'))
from weblate_api import session,BASE,request
p=pathlib.Path(__file__).resolve().parent
key=lambda e:(e.msgctxt,e.msgid,e.msgid_plural)
val=lambda e:(e.msgstr,dict(e.msgstr_plural),e.fuzzy)
def entries(po):return {key(e):val(e) for e in po if not e.obsolete}
result={}
for comp in ['packaging-python-org','warehouse']:
 old=entries(polib.pofile(str(p/('pypa-'+comp+'.po'))))
 target=p/('pypa-'+comp+'-upload.po')
 current=entries(polib.pofile(request('GET',f'/api/translations/pypa/{comp}/sv/file/').content.decode('utf-8-sig')))
 if current!=old:raise RuntimeError('Live catalog changed for '+comp+'; re-review required')
 with target.open('rb') as f:
  r=session.post(BASE+f'/api/translations/pypa/{comp}/sv/file/',files={'file':('sv.po',f,'text/x-gettext-translation')},data={'method':'translate','conflicts':'replace-translated'},timeout=120)
 try:body=r.json()
 except ValueError:body={'text':r.text[:500]}
 result[comp]={'status':r.status_code,'response':body}
 (p/'resubmission.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
 print(comp,r.status_code,flush=True)
 if r.status_code not in (200,202):break
 time.sleep(5)
