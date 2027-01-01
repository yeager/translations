from pathlib import Path
import sys,json,re,html,polib,xml.etree.ElementTree as ET
p=Path(__file__).parent
sys.path.insert(0,str(p.parent/'local-l10n-review-20261228'))
from weblate_api import session,BASE
r=session.get(BASE+'/api/translations/f-droid/fdroiddata/sv/file/',timeout=90);r.raise_for_status()
raw=r.text
u=session.get(BASE+'/api/units/15821384/',timeout=30);u.raise_for_status();u=u.json()
assert u['source']==['Library assistance'] and u['target']==['Bibliotekshjälp']
key='com.gimranov.zandy.app-summary'
m=re.search(r'(<trans-unit\b[^>]*\bid="'+re.escape(key)+r'"[^>]*>)(.*?)(</trans-unit>)',raw,re.S)
assert m
unit=ET.fromstring(m.group());assert unit.findtext('source')=='Library assistance'
new='Hjälp med Zotero-biblioteket'
body,n=re.subn(r'<target\b[^>]*>.*?</target>', '<target state="translated">'+html.escape(new)+'</target>',m.group(2),flags=re.S);assert n==1
out=raw[:m.start()]+m.group(1)+body+m.group(3)+raw[m.end():]
def idx(s):return {x.get('id'):ET.tostring(x) for x in ET.fromstring(s).iter('trans-unit')}
a,b=idx(raw),idx(out)
assert a.keys()==b.keys() and [k for k in a if a[k]!=b[k]]==[key]
(p/'fdroiddata.original').write_bytes(r.content)
(p/'fdroiddata.submitted').write_text(out)
changes=[{'component':'fdroiddata','id':u['id'],'source':u['source'][0],'old':u['target'][0],'new':new}]
(p/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2))
po=polib.POFile();po.metadata={'Language':'sv','Content-Type':'text/plain; charset=UTF-8'}
po.append(polib.POEntry(msgctxt=key,msgid='Library assistance',msgstr=new));po.save(str(p/'review.po'))
(p/'text.txt').write_text(new+'\n')
print('Prepared 1 change of',len(a))
