import requests,xml.etree.ElementTree as ET,json,polib,time
from auth import token
s=requests.Session();s.headers['Authorization']='Token '+token()
r=s.get('https://hosted.weblate.org/api/translations/musacad/musacad/sv/file/',timeout=180);r.raise_for_status()
def entries(root):
 return {(c.findtext('name'),m.findtext('source'),m.findtext('comment')):m.findtext('translation') for c in root.findall('context') for m in c.findall('message')}
live=entries(ET.fromstring(r.content));local=entries(ET.parse('musacad-prompts-extra.ts').getroot())
norm={(a,b.strip(),c):v for (a,b,c),v in live.items()}
bad=[{'key':k,'local':v,'live':live.get(k,norm.get((k[0],k[1].strip(),k[2])))} for k,v in local.items() if live.get(k,norm.get((k[0],k[1].strip(),k[2])))!=v]
open('musacad-prompts-extra-readback.json','w').write(json.dumps({'checked':len(local),'different':bad},ensure_ascii=False,indent=2))
p=polib.POFile();p.metadata={'Language':'sv','Content-Type':'text/plain; charset=UTF-8'}
for (ctx,src,comment),v in local.items():p.append(polib.POEntry(msgctxt=str((ctx,comment)),msgid=src,msgstr=v))
p.save('musacad-prompts-extra-qa.po')
print('checked',len(local),'different',len(bad))
