import sys,json,time,xml.etree.ElementTree as ET
from pathlib import Path
p=Path(__file__).resolve().parent
sys.path.insert(0,str(p.parent/'local-l10n-review-20261228'))
from weblate_api import session,BASE
url=BASE+'/api/translations/pypa/glossary/sv/file/'
ns='{http://www.w3.org/XML/1998/namespace}'
def terms(data):
 root=ET.fromstring(data)
 out={}
 for e in root.findall('.//termEntry'):
  en=e.find(f"./langSet[@{ns}lang='en']/tig/term")
  sv=e.find(f"./langSet[@{ns}lang='sv']/tig/term")
  if en is not None:out[(en.text,e.attrib.get('id',''))]=sv.text if sv is not None else None
 return out
r=session.get(url,timeout=60);r.raise_for_status()
old=terms(r.content);new=terms((p/'review.tbx').read_bytes())
if any(k not in old or old[k] for k,v in new.items() if v):raise SystemExit('Ordlistan har ändrats. Ny granskning krävs.')
r=session.post(url,data={'method':'translate','conflicts':'ignore'},files={'file':('sv.tbx',(p/'review.tbx').read_bytes(),'application/x-tbx')},timeout=90)
report={'http':r.status_code}
if not r.ok:report['error']=r.text[:600]
else:
 time.sleep(2);b=session.get(url,timeout=60);b.raise_for_status();back=terms(b.content)
 report['requested']=sum(bool(v) for v in new.values())
 report['verified']=sum(bool(v) and back.get(k)==v for k,v in new.items())
(p/'submission.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n');print(report)
