import requests,json,pathlib
root=pathlib.Path(__file__).parent
base='https://raw.githubusercontent.com/openclaw/openclaw/'
refs=['a17cdcb734bae225733d59c95eb81e44c12207cd','80766be077bd71745382848af1fa6ddf03718da6','88c7df8d816a02f968ebe22e9a12f1b6e166e4a2']
paths=['apps/ios/Resources/Localizable.xcstrings','apps/macos/Sources/OpenClaw/Resources/Localizable.xcstrings']
changes=[]
for path in paths:
 texts=[]
 for ref in refs:
  r=requests.get(base+ref+'/'+path,timeout=60);r.raise_for_status();texts.append(r.text)
 a,b,c=[json.loads(t) for t in texts]
 def sv(d,k):return d['strings'].get(k,{}).get('localizations',{}).get('sv',{})
 keys=[k for k in a['strings'] if sv(a,k)!=sv(b,k)]
 text=texts[2]
 for k in keys:
  assert sv(c,k)==sv(a,k) and k in c['strings']
  old=sv(a,k)['stringUnit']['value'];new=sv(b,k)['stringUnit']['value']
  def unit(v):return '"sv":{"stringUnit":{"state":"translated","value":'+json.dumps(v,ensure_ascii=False)+'}}'
  assert text.count(unit(old))==1,(path,k)
  text=text.replace(unit(old),unit(new))
  c['strings'][k]['localizations']['sv']=sv(b,k)
  changes.append(dict(path=path,key=k,before=old,after=new))
 assert json.loads(text)==c
 out=root/path;out.parent.mkdir(parents=True,exist_ok=True);out.write_text(text)
(root/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2))
(root/'refs.json').write_text(json.dumps(dict(old_base=refs[0],old_head=refs[1],new_base=refs[2],changes=len(changes)),indent=2))
print('Reapplied',len(changes),'source-matched translations')
