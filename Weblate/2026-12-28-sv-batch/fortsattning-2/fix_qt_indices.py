import xml.etree.ElementTree as ET,sys,requests,json
from auth import token
indices=set(map(int,sys.argv[1:]))
src=ET.parse('live-sources/curvemole/interface-qt/source.ts').findall('.//message')
wanted={src[i].findtext('source') for i in indices}
r=ET.parse('qt-manual.ts').getroot()
for c in list(r.findall('context')):
 for m in list(c.findall('message')):
  if m.findtext('source') not in wanted:c.remove(m)
 if not c.findall('message'):r.remove(c)
ET.indent(r);open('qt-targeted-fix.ts','w').write('<?xml version="1.0" encoding="utf-8"?>\n<!DOCTYPE TS>\n'+ET.tostring(r,encoding='unicode')+'\n')
s=requests.Session();s.headers['Authorization']='Token '+token()
with open('qt-targeted-fix.ts','rb') as f:a=s.post('https://hosted.weblate.org/api/translations/curvemole/interface-qt/sv/file/',files={'file':('fix.ts',f,'application/xml')},data={'method':'translate','conflicts':'replace-translated'},timeout=90)
a.raise_for_status();print(a.json());json.dump(a.json(),open('qt-targeted-fix-result.json','w'))
