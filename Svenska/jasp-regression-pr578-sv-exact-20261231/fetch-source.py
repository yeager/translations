import base64,json,subprocess
from pathlib import Path
base=Path.home()/'.cache/jasp-native-r-20261231'
rev='c8222935821e01c83ac9ae1b673496eafbb0916d'
action='7abda29a4c11af777d0ade91213ae2fc0680fd18'
def get(url):
 return json.loads(subprocess.check_output(['gh','api',url],text=True))
repo='repos/yeager/jaspRegression'
files=get(f'{repo}/contents/R?ref={rev}')
for item in files:
 if item['type']=='file' and item['name'].endswith('.R'):
  obj=get(f"{repo}/contents/{item['path']}?ref={rev}")
  dest=base/'regression-source'/item['path']
  dest.parent.mkdir(parents=True,exist_ok=True)
  dest.write_bytes(base64.b64decode(obj['content']))
obj=get(f'repos/jasp-stats/jasp-actions/contents/translations/translate.R?ref={action}')
(base/'jasp-translate.R').write_bytes(base64.b64decode(obj['content']))
