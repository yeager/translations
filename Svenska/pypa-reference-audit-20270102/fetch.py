import sys,pathlib
p=pathlib.Path(__file__).resolve().parent
sys.path.insert(0,str(p.parent/'local-l10n-review-20261228'))
from weblate_api import session,BASE
r=session.get(BASE+'/api/translations/pypa/packaging-python-org/sv/file/',params={'format':'po'},timeout=120)
r.raise_for_status()
(p/'live.po').write_bytes(r.content)
print('Downloaded',len(r.content))
