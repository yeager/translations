import collections
import json
from pathlib import Path
import re
import sys
r=Path(__file__).resolve().parent
repo=Path(sys.argv[1])
def flat(d,p=''):
    for k,v in d.items():
        key=p+k
        if isinstance(v,dict):
            yield from flat(v,key+'.')
        elif isinstance(v,str):
            yield key,v
en=dict(flat(json.loads((repo/'public/locales/en/common.json').read_text())))
sv=dict(flat(json.loads((r/'common-sv.json').read_text())))
assert en.keys()==sv.keys()
pattern=re.compile(r'\{\{[^}]+\}\}')
for key in en:
    assert sv[key], key
    assert collections.Counter(pattern.findall(en[key]))==collections.Counter(pattern.findall(sv[key])),key
print(len(en),'keys verified')
