import base64,json,subprocess
from pathlib import Path
base=Path.home()/'.cache/jasp-native-r-20261231'
rev='1c72757ae2d475dd37705d2d30ea76514b350069'
action='7abda29a4c11af777d0ade91213ae2fc0680fd18'
def get(url):return json.loads(subprocess.check_output(['gh','api',url],text=True))
repo='repos/yeager/jaspPredictiveAnalytics'
r=get(f'{repo}/contents/R?ref={rev}')
files=[x['path'] for x in r if x['type']=='file' and x['name'].endswith('.R')]
files+=['inst/Description.qml','inst/qml/multiVarControl.qml','inst/qml/predictiveAnalytics.qml']
for path in files:
 j=get(f'{repo}/contents/{path}?ref={rev}')
 dest=base/'predictive-source'/path;dest.parent.mkdir(parents=True,exist_ok=True)
 dest.write_bytes(base64.b64decode(j['content']))
j=get(f'repos/jasp-stats/jasp-actions/contents/translations/translate.R?ref={action}')
(base/'jasp-translate.R').write_bytes(base64.b64decode(j['content']))
