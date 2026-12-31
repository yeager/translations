import base64,json,subprocess
from pathlib import Path
revision='30b0514c9d451343e23980ba5baef4fd4d7545e9'
root=Path.home()/'.cache/tuxemon-runtime-sv-20261231'
for path in ['tuxemon/locale/finder.py','tuxemon/locale/compiler.py','tuxemon/locale/translator.py','tuxemon/locale/locale.py','mods/tuxemon/l18n/en_US/LC_MESSAGES/base.po']:
    data=json.loads(subprocess.check_output(['gh','api',f'repos/Tuxemon/Tuxemon/contents/{path}?ref={revision}'],text=True))
    dest=root/path
    dest.parent.mkdir(parents=True,exist_ok=True)
    dest.write_bytes(base64.b64decode(data['content']))
    print(path,data['sha'])
