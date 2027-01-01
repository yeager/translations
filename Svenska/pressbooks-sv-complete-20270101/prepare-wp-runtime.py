import base64,hashlib,json,subprocess
from pathlib import Path
manifest=json.loads(Path('wordpress-runtime.json').read_text())
root=Path.home()/'.cache/pressbooks-wp-runtime';root.mkdir(parents=True,exist_ok=True)
for path,entry in manifest['files'].items():
 target=root/entry['name']
 if target.exists() and hashlib.sha256(target.read_bytes()).hexdigest()==entry['sha256']:continue
 result=subprocess.check_output(['gh','api',f"repos/{manifest['repository']}/contents/{path}?ref={manifest['commit']}",'--jq','.content'])
 data=base64.b64decode(result)
 if hashlib.sha256(data).hexdigest()!=entry['sha256']:raise ValueError('Hash mismatch: '+path)
 target.write_bytes(data)
print('WordPress runtime verified')
