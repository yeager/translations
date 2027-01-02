from pathlib import Path
import json,hashlib,time,requests,polib
root=Path(__file__).resolve().parent.parent
items=[
 ('easyeffects','main','easyeffects-full-review-20270102/main.po','easyeffects-full-review-20270102/main-candidate.po','po'),
 ('easyeffects','changelog','easyeffects-full-review-20270102/changelog.po','easyeffects-full-review-20270102/changelog-candidate.po','po'),
 ('po4a','po4a-doc','po4a-doc-remaining-checks-20270102/original.po','po4a-doc-remaining-checks-20270102/candidate.po','po'),
 ('pypa','packaging-python-org','pypa-packaging-quantities-20270102/original.po','pypa-packaging-quantities-20270102/candidate.po','po'),
 ('noark','noark5','noark-norwegian-residue-20270102/original.po','noark-norwegian-residue-20270102/candidate.po','po'),
 ('peach','navigation','peach-navigation-followup-20270102/navigation.sv.json','peach-navigation-followup-20270102/navigation.candidate.json','json'),
 ('peach','server','peach-server-data-safety-20270102/server.sv.json','peach-server-data-safety-20270102/server.candidate.json','json'),
 ('peach','cleanup','peach-cleanup-retention-20270102/cleanup.sv.json','peach-cleanup-retention-20270102/cleanup.candidate.json','json'),
]
s=requests.Session();s.headers['Authorization']='Token '+(Path.home()/'.config/weblate/hosted.token').read_text().strip()
def parse(data,fmt):
 if fmt=='json':return json.loads(data)
 p=polib.pofile(data.decode())
 return [(e.msgctxt,e.msgid,e.msgid_plural,e.msgstr,e.msgstr_plural,sorted(e.flags)) for e in p]
out=[]
for project,component,base,candidate,fmt in items:
 u=f'https://hosted.weblate.org/api/translations/{project}/{component}/sv/file/'
 try:
  for _ in range(6):
   r=s.get(u,params={'format':fmt},timeout=90)
   if r.status_code!=429:break
   time.sleep(min(180,int(r.headers.get('Retry-After','15'))))
  r.raise_for_status()
  same=parse((root/base).read_bytes(),fmt)==parse(r.content,fmt)
  file=root/candidate
  out.append(dict(project=project,component=component,url=f'https://hosted.weblate.org/projects/{project}/{component}/sv/',file=str(file),sha256=hashlib.sha256(file.read_bytes()).hexdigest(),live_matches_baseline=same))
 except Exception as e:
  out.append(dict(project=project,component=component,error=type(e).__name__))
 time.sleep(.6)
Path(__file__).with_name('manifest.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
for x in out:print(x['project'],x['component'],x.get('live_matches_baseline',x.get('error')))
