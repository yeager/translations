import base64,json,subprocess
from pathlib import Path
root=Path.home()/'.cache/jasp-native-r-20261231/predictive-source'
sha='1c72757ae2d475dd37705d2d30ea76514b350069'
api='repos/yeager/jaspPredictiveAnalytics'
def get(path):
 return json.loads(subprocess.check_output(['gh','api',path],text=True))
files=[i['path'] for i in get(f'{api}/contents/R?ref={sha}') if i['type']=='file' and i['name'].endswith('.R')]
files.append('tests/testthat/test-regression-predictiveanalytics.R')
for path in files:
 item=get(f'{api}/contents/{path}?ref={sha}')
 dest=root/path;dest.parent.mkdir(parents=True,exist_ok=True)
 dest.write_bytes(base64.b64decode(item['content']))
 print(path,item['sha'])
