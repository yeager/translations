"""Run Dawarich's pinned JavaScript translator against the patched catalogs."""
import json,pathlib,subprocess,sys,tempfile,yaml
repo=pathlib.Path(sys.argv[1])
loc=pathlib.Path(sys.argv[2])/'config/locales'
base='6473705a4a38d82a216b20874826ab489aa78990'
en=yaml.safe_load((loc/'en.yml').read_text())['en']
sv=yaml.safe_load((loc/'sv.yml').read_text())['sv']
def merge(a,b):
 if isinstance(a,dict) and isinstance(b,dict):
  return {k:merge(a[k],b[k]) if k in a and k in b else b[k] if k in b else a[k] for k in a.keys()|b.keys()}
 return b
data=merge(en.get('javascript',{}),sv.get('javascript',{}))
for k in ('transportation_modes','visit_statuses','battery_statuses','date_time_preferences'):
 data[k]=sv.get(k,{})
with tempfile.TemporaryDirectory() as temp:
 temp=pathlib.Path(temp)
 fixture=temp/'translations.json';fixture.write_text(json.dumps(data,ensure_ascii=False))
 module=temp/'i18n.mjs'
 module.write_bytes(subprocess.check_output(['git','-C',str(repo),'show',base+':app/javascript/i18n.js']))
 subprocess.run(['node',str(pathlib.Path(__file__).with_name('verify-js.mjs')),str(fixture),str(module)],check=True)
