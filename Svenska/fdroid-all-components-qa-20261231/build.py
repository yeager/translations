import zipfile,xml.etree.ElementTree as ET,json,polib,collections,yaml
from pathlib import Path
p=Path(__file__).parent
z=zipfile.ZipFile('/tmp/fdroid-sv-all.zip'); names=set(z.namelist())
po=polib.POFile();po.metadata={'Content-Type':'text/plain; charset=UTF-8','Language':'sv'}
counts=collections.Counter(); skipped=[]
def read(n):return z.read(n).decode('utf-8-sig')
def flatten(d,prefix=''):
 if isinstance(d,dict):
  for k,v in d.items():yield from flatten(v,prefix+'.'+str(k) if prefix else str(k))
 elif isinstance(d,list):
  for i,v in enumerate(d):yield from flatten(v,prefix+'.'+str(i))
 elif isinstance(d,str):yield prefix,d
def android(n):
 root=ET.fromstring(read(n))
 return dict((x.get('name'),''.join(x.itertext())) for x in root if x.get('name'))
def add(n,k,src,sv):
 if k=='notification_privileged_extension_migration_text':sv=__import__('json').loads(Path('/home/yeager/Dokument/ChatGPT/Ubuntu/fdroid-android-full-review-20261231/manifest.json').read_text())['new']
 if n.endswith('/sv.xliff') and k=='com.dfzlv.gjjlt.caramelos-summary':sv='Casualspel utvecklat med libGDX'
 if not sv or not src:return
 po.append(polib.POEntry(msgctxt=n+'|'+k,msgid=src,msgstr=sv));counts[n.split('/')[1]]+=1
for n in sorted(names):
 if n.endswith('/') or not ('/sv/' in n or 'values-sv/' in n or n.endswith('/sv.xliff')):continue
 if n.endswith('.po'):
  for e in polib.pofile(read(n)):
   if e.obsolete:continue
   if e.msgstr_plural:
    for i,v in e.msgstr_plural.items():add(n,(e.msgctxt or e.msgid)+'#'+str(i),e.msgid if int(i)==0 else e.msgid_plural,v)
   else:add(n,e.msgctxt or e.msgid,e.msgid,e.msgstr)
 elif n.endswith('.xliff'):
  for x in ET.fromstring(read(n)).iter():
   if x.tag.split('}')[-1]!='trans-unit':continue
   children={c.tag.split('}')[-1]:''.join(c.itertext()) for c in x}
   add(n,x.get('id',''),children.get('source',''),children.get('target',''))
 elif 'values-sv/' in n and n.endswith('.xml'):
  src=n.replace('values-sv/','values/')
  if src not in names:skipped.append(n);continue
  a=android(src)
  for k,v in android(n).items():add(n,k,a.get(k,''),v)
 elif n.endswith(('.json','.yml','.yaml')):
  candidates=[n.replace('/sv/','/'),n.replace('/sv/','/en/'),n.replace('/sv/','/en-US/')]
  src=next((x for x in candidates if x in names),None)
  if not src:skipped.append(n);continue
  parse=json.loads if n.endswith('.json') else yaml.safe_load
  a=dict(flatten(parse(read(src))))
  for k,v in flatten(parse(read(n))):add(n,k,a.get(k,''),v)
 elif n.endswith('.txt'):
  candidates=[n.replace('/sv/','/en-US/'),n.replace('/sv/','/en/')]
  src=next((x for x in candidates if x in names),None)
  if src:add(n,'text',read(src),read(n))
  else:skipped.append(n)
 else:skipped.append(n)
po.save(str(p/'catalog.po'))
(p/'coverage.json').write_text(json.dumps({'counts':counts,'skipped_files':skipped,'entries':len(po)},indent=2)+'\n')
print('Entries',len(po),'components',counts,'skipped',len(skipped))
