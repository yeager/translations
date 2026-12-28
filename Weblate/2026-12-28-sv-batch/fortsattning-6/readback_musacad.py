import requests,xml.etree.ElementTree as ET,json,pathlib
from auth import token
D=pathlib.Path(__file__).parent
s=requests.Session();s.headers['Authorization']='Token '+token()
r=s.get('https://hosted.weblate.org/api/translations/musacad/musacad/sv/file/',timeout=60);r.raise_for_status()
def entries(root):
 return {(c.findtext('name'),m.findtext('source'),m.findtext('comment')):m.findtext('translation') for c in root.findall('context') for m in c.findall('message')}
live=entries(ET.fromstring(r.content));local=entries(ET.parse(D/'musacad-all-reviewed.ts').getroot())
diff=[{'key':k,'local':v,'live':live.get(k)} for k,v in local.items() if live.get(k)!=v]
(D/'musacad-readback.json').write_text(json.dumps({'checked':len(local),'different':diff},ensure_ascii=False,indent=2))
(D/'musacad-text.txt').write_text('\n'.join(v or '' for v in local.values()))
print('checked',len(local),'different',len(diff))
