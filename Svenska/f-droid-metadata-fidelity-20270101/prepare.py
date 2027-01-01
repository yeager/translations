from pathlib import Path
import sys,json,re,html,polib,xml.etree.ElementTree as ET
p=Path(__file__).parent
sys.path.insert(0,str(p.parent/'local-l10n-review-20261228'))
from weblate_api import session,BASE
r=session.get(BASE+'/api/translations/f-droid/fdroiddata/sv/file/',timeout=90);r.raise_for_status()
raw=r.text;out=raw
spec=[
 (15192584,'de.c3nav.droid-summary','Inomhusnavigering för Chaos Communication Congress'),
 (15192873,'ru.meefik.busybox-summary','Installera en kompakt, komplett uppsättning grundläggande Linux-kommandon')]
changes=[]
po=polib.POFile();po.metadata={'Language':'sv','Content-Type':'text/plain; charset=UTF-8'}
for id,key,new in spec:
 u=session.get(BASE+f'/api/units/{id}/',timeout=30);u.raise_for_status();u=u.json()
 assert u['context'].endswith('/'+key)
 m=re.search(r'(<trans-unit\b[^>]*\bid="'+re.escape(key)+r'"[^>]*>)(.*?)(</trans-unit>)',out,re.S);assert m
 unit=ET.fromstring(m.group());assert unit.findtext('source')==u['source'][0] and unit.findtext('target')==u['target'][0]
 body,n=re.subn(r'<target\b[^>]*>.*?</target>', '<target state="translated">'+html.escape(new)+'</target>',m.group(2),flags=re.S);assert n==1
 out=out[:m.start()]+m.group(1)+body+m.group(3)+out[m.end():]
 changes.append({'component':'fdroiddata','id':id,'source':u['source'][0],'old':u['target'][0],'new':new})
 po.append(polib.POEntry(msgctxt=key,msgid=u['source'][0],msgstr=new))
def idx(s):return {x.get('id'):ET.tostring(x) for x in ET.fromstring(s).iter('trans-unit')}
a,b=idx(raw),idx(out)
assert a.keys()==b.keys() and {k for k in a if a[k]!=b[k]}=={k for _,k,_ in spec}
(p/'fdroiddata.original').write_bytes(r.content)
(p/'fdroiddata.submitted').write_text(out)
(p/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2))
po.save(str(p/'review.po'))
(p/'text.txt').write_text('\n'.join(x['new'] for x in changes)+'\n')
print('Prepared',len(changes),'of',len(a))
