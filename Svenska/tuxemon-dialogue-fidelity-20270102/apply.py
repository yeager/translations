import json,polib,sys
from pathlib import Path
p=polib.pofile(sys.argv[1])
for row in json.loads((Path(__file__).parent/'changes.json').read_text()):
    e=p.find(row['key'])
    assert e and e.msgstr==row['before'],row['key']
    e.msgstr=row['after']
p.save(sys.argv[2])
