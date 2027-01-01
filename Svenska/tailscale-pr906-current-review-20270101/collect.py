from pathlib import Path
import requests,json
root=Path(__file__).resolve().parent
head='6c8f7b9bc20a778a8c33b2b73f1d2f96a1a5e073'
files=['android/src/main/res/values/strings.xml','android/src/main/res/values-sv/strings.xml','android/src/main/res/values-sv/string-arrays.xml']
for file in files:
 u=f'https://raw.githubusercontent.com/yeager/tailscale-android/{head}/{file}'
 r=requests.get(u,timeout=25);r.raise_for_status()
 (root/Path(file).parent.name+'-'+Path(file).name) if False else None
 name=('en' if '/values/' in file else 'sv')+'-'+Path(file).name
 (root/name).write_bytes(r.content)
print('Downloaded',len(files),'resources at',head)
